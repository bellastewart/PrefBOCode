"""Checks A-E and G of the audit (log forensics against independent ground truth).

Every check appends findings to a Report. Levels: FAIL (do not build tables from this
directory), WARN (results usable but the comparison needs a caveat or a look), PASS, INFO,
NA (could not be checked: the logs lack the field).
"""
from __future__ import annotations

import glob
import json
import math
import os
import re
from collections import Counter, defaultdict
from itertools import combinations

import numpy as np
import torch
from scipy import stats as sps
from scipy.optimize import minimize_scalar

import truth as T

TOL_NUM = 1e-8  # agreement of recomputed floats with logged floats
OPT_TOL_S = 1e-4  # optimum / negative-regret tolerance, in units of the noise scale s
FOREGONE = 3.0  # |utility gap| / s above which a comparison is a foregone conclusion
NEAR_DUP = 1e-3

LEVELS = ["FAIL", "CANNOT", "WARN", "NA", "INFO", "PASS"]  # CANNOT = CANNOT AUDIT: a feature the harness does not implement


class Report:
    def __init__(self):
        self.items: list[dict] = []
        self.tables: dict[str, list[str]] = defaultdict(list)

    def add(self, check: str, level: str, msg: str, detail: str = "") -> None:
        assert level in LEVELS
        self.items.append({"check": check, "level": level, "msg": msg, "detail": detail})

    def table(self, check: str, title: str, header: list[str], rows: list[list]) -> None:
        if not rows:
            return
        out = [f"**{title}**", "", "| " + " | ".join(header) + " |", "|" + " --- |" * len(header)]
        out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
        self.tables[check].append("\n".join(out))

    def status(self, check: str | None = None) -> str:
        lv = [i["level"] for i in self.items if check is None or i["check"] == check]
        for L in ("FAIL", "CANNOT", "WARN"):
            if L in lv:
                return "CANNOT AUDIT" if L == "CANNOT" else L
        return "PASS" if "PASS" in lv else ("NA" if lv else "NOT RUN")


def fmt(v, nd=4):
    if v is None or (isinstance(v, float) and not math.isfinite(v)):
        return "–"
    return f"{v:.{nd}f}" if abs(v) >= 10 ** (-nd) or v == 0 else f"{v:.1e}"


# ------------------------------------------------------------------------------ loading
class Run:
    def __init__(self, path: str, L: dict, root: str):
        self.path, self.L = path, L
        self.rel = os.path.relpath(path, root)
        self.sub = os.path.dirname(self.rel) or "."
        self.method = (L.get("cli") or {}).get("method") or L["method"]["name"]
        self.task = L["task"]
        self.tkey = T.cfg_key(self.task)
        self.budget, self.seed = int(L["budget"]), int(L["seed"])
        self.threads = L.get("threads")
        self.group = (self.tkey, self.budget)
        self.queries, self.cps = L.get("queries", []), L.get("checkpoints", [])
        self.ev: dict = {}

    def final_regret(self, truth_based: bool = True) -> float:
        if truth_based and "regret" in self.ev:
            return float(self.ev["regret"][-1])
        return float(self.cps[-1]["regret"])


class Batch:
    """All logs of one results directory."""

    def __init__(self, root: str):
        self.root = root
        self.runs: list[Run] = []
        self.bad: list[tuple[str, str]] = []
        files = sorted(glob.glob(os.path.join(root, "**", "*.json"), recursive=True))
        for f in files:
            if os.path.basename(f).startswith("AUDIT"):
                continue
            try:
                with open(f) as fh:
                    L = json.load(fh)
                if not isinstance(L, dict) or "task" not in L or "queries" not in L:
                    self.bad.append((f, "not a run log (no task/queries)"))
                    continue
                self.runs.append(Run(f, L, root))
            except Exception as e:  # noqa: BLE001
                self.bad.append((f, f"{type(e).__name__}: {e}"))
        self.failed = sorted(glob.glob(os.path.join(root, "**", "*.failed"), recursive=True))
        self.tmp = sorted(glob.glob(os.path.join(root, "**", "*.tmp*"), recursive=True))
        self.groups: dict = defaultdict(lambda: defaultdict(dict))  # group -> method -> seed -> Run
        self.dupes = []
        for r in self.runs:
            if r.seed in self.groups[r.group][r.method]:
                self.dupes.append((r.rel, self.groups[r.group][r.method][r.seed].rel))
            self.groups[r.group][r.method][r.seed] = r
        self.truth: dict[str, T.Truth] = {}
        self.refs: dict[str, dict] = {}
        self.probe: dict = {}  # tkey -> the code directory's own values (dynamic.probe), if a code dir was given
        self.probe_hash = ""
        self.cannot: dict[str, str] = {}  # tkey -> reason

    def glabel(self, group) -> str:
        return f"{T.cfg_label(json.loads(group[0]))}/b{group[1]}"


# ------------------------------------------------------------------- method information policy
def policy(method: str) -> set | None:
    """Query types a method may use (the audit's own table; not read from pmpbo)."""
    if method == "oracle":
        return {"U"}
    if method.startswith("bope"):
        return {"S", "O"}
    if method.startswith("pbo"):
        return {"D"}
    if method.startswith("sim_design_composite"):
        return {"S", "D"}
    if method.startswith("ours") or method.startswith("separate_sum"):
        return {"S", "O", "D"}
    return None


def qsig(q: dict) -> tuple:
    t = q["type"]
    if t in ("S", "U"):
        return (t, tuple(q["x"]))
    if t == "D":
        return (t, tuple(q["x1"]), tuple(q["x2"]), q["label"])
    return (t, tuple(q["y1"]), tuple(q["y2"]), q["label"])


# ------------------------------------------------------------------------- ground truth pass
# Method options the audit knows, with what they mean for checks C/D. Anything else is CANNOT AUDIT.
METHOD_FIELDS = {"name", "n_init_sim", "sim_every", "n_init_comp", "frac_outcome", "schedule", "checkpoint_every", "num_restarts", "raw_samples",
                 "mc_samples", "pref_samples", "rec_raw", "rec_restarts", "fix_a_hypers", "refit_every", "diagnostics",
                 "select", "act_rule", "beta", "c_S", "c_O", "c_D", "n_cand", "n_local", "h_samples", "hyp_outcomes", "exact_h", "ka_prior"}


def n_init(r, D: int) -> int:
    """Initial simulations of a run: method.n_init_sim if given (0 is a value, not 'unset'), else 2 (D + 1)."""
    v = (r.L.get("method") or {}).get("n_init_sim")
    return int(v) if v is not None else 2 * (D + 1)


def evaluate_truth(B: Batch, ranges_all: dict, cache_file: str, rep: Report) -> None:
    """Recompute, for every run, U at every recommendation and every queried design, h at every
    simulation, g at every compared outcome vector."""
    T.OPT_CACHE = cache_file
    for tkey in sorted({r.tkey for r in B.runs}):
        task = json.loads(tkey)
        nruns = sum(r.tkey == tkey for r in B.runs)
        try:
            if task.get("problem") not in ranges_all:
                raise T.CannotAudit("task.problem", task.get("problem"), "no normalisation ranges for this problem")
            pr = B.probe.get(tkey) or {}
            t = T.Truth(task, ranges_all[task["problem"]], A=pr.get("A"))
            t.stats()
            t.optimum()
            B.truth[tkey] = t
        except T.CannotAudit as e:
            B.cannot[tkey] = str(e)
            rep.add("A", "CANNOT", f"{e} — task {T.cfg_label(task)}: {nruns} run(s) NOT verified (no ground truth, no regret, no label check for them)")
    unknown_m = defaultdict(set)
    for r in B.runs:
        for k, v in (r.L.get("method") or {}).items():
            if k not in METHOD_FIELDS:
                unknown_m[k].add(json.dumps(v))
    for k, v in sorted(unknown_m.items()):
        rep.add("C", "CANNOT", f"CANNOT AUDIT: unknown method.{k}={sorted(v)} — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted")
    for r in B.runs:
        t = B.truth.get(r.tkey)
        if t is None:
            continue
        ev = r.ev
        with torch.no_grad():
            try:
                Xr = torch.tensor([c["x_rec"] for c in r.cps], dtype=torch.double)
                ev["U_rec"] = t.U(Xr).numpy() if len(Xr) else np.zeros(0)
                ev["x_rec"] = Xr.numpy()
                qs = r.queries
                S = [q for q in qs if q["type"] in ("S", "U")]
                if S:
                    Xs = torch.tensor([q["x"] for q in S], dtype=torch.double)
                    ev["S_x"], ev["S_U"], ev["S_h"] = Xs.numpy(), t.U(Xs).numpy(), t.h(Xs).numpy()
                    hb = t.held_back_value(Xs)
                    ev["S_hb"] = None if hb is None else hb.numpy()
                Dq = [q for q in qs if q["type"] == "D"]
                if Dq:
                    X1 = torch.tensor([q["x1"] for q in Dq], dtype=torch.double)
                    X2 = torch.tensor([q["x2"] for q in Dq], dtype=torch.double)
                    ev["D"] = {"x1": X1.numpy(), "x2": X2.numpy(), "U1": t.U(X1).numpy(), "U2": t.U(X2).numpy(),
                               "gh1": t.gh(X1).numpy(), "gh2": t.gh(X2).numpy(), "label": np.array([q["label"] for q in Dq])}
                Oq = [q for q in qs if q["type"] == "O"]
                if Oq:
                    Y1 = torch.tensor([q["y1"] for q in Oq], dtype=torch.double)
                    Y2 = torch.tensor([q["y2"] for q in Oq], dtype=torch.double)
                    o = {"y1": Y1.numpy(), "y2": Y2.numpy(), "label": np.array([q["label"] for q in Oq]), "dim": Y1.shape[-1]}
                    if Y1.shape[-1] == t.m:
                        o["g1"], o["g2"] = t.g(Y1).numpy(), t.g(Y2).numpy()
                    hasx = np.array([q.get("x1") is not None and q.get("x2") is not None for q in Oq])
                    o["hasx"] = hasx
                    if hasx.any():
                        X1 = torch.tensor([q["x1"] for q, k in zip(Oq, hasx) if k], dtype=torch.double)
                        X2 = torch.tensor([q["x2"] for q, k in zip(Oq, hasx) if k], dtype=torch.double)
                        o["a1"], o["a2"] = t.a(X1).numpy(), t.a(X2).numpy()
                        o["Ux"] = np.concatenate([t.U(X1).numpy(), t.U(X2).numpy()])
                        o["X"] = np.concatenate([X1.numpy(), X2.numpy()])
                    ev["O"] = o
            except Exception as e:  # noqa: BLE001
                rep.add("A", "FAIL", f"ground truth could not be evaluated for {r.rel}: {type(e).__name__}: {e}")
                ev.clear()


def all_designs(r: Run) -> tuple[np.ndarray, np.ndarray]:
    """(designs, true U) of every design a run recommended or queried."""
    ev, X, U = r.ev, [], []
    if "U_rec" in ev and len(ev["U_rec"]):
        X.append(ev["x_rec"]), U.append(ev["U_rec"])
    if "S_U" in ev:
        X.append(ev["S_x"]), U.append(ev["S_U"])
    if "D" in ev:
        X += [ev["D"]["x1"], ev["D"]["x2"]]
        U += [ev["D"]["U1"], ev["D"]["U2"]]
    if "O" in ev and "Ux" in ev["O"]:
        X.append(ev["O"]["X"]), U.append(ev["O"]["Ux"])
    if not X:
        return np.zeros((0, 1)), np.zeros(0)
    return np.concatenate(X), np.concatenate(U)


# ------------------------------------------------------------------------------------ A
def check_A(B: Batch, rep: Report, ranges_all: dict, code_dir: str | None, check_ranges: bool = True) -> None:
    if check_ranges:
        for prob in sorted({json.loads(k)["problem"] for k in B.truth}):
            est = T.estimate_ranges(prob)
            dev = max(abs(a - b) / max(abs(b), 1e-12) for a, b in zip(est["lo"] + est["hi"], ranges_all[prob]["lo"] + ranges_all[prob]["hi"]))
            rep.add("A", "PASS" if dev < 1e-9 else "FAIL", f"{prob}: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev {dev:.1e})")
    lack = [k for k in ("outcome_ranges", "x_opt") if any(k not in r.L for r in B.runs)]
    if lack:
        rep.add("A", "NA", f"not in (all of) the logs: {lack}; the ranges were read from the config file given to the audit and re-estimated from their rule")
    if any(json.loads(k).get("lift_d") for k in B.truth) and not any("lift_matrix" in r.L for r in B.runs):
        rep.add("A", "NA", "the lift matrix is not in the logs (field to add: `lift_matrix`)")
    ref_rows, lvl_rows = [], []
    n_cmp = dict(u=0, reg=0, sim=0, orc=0)
    worst = dict(u=0.0, reg=0.0, sim=0.0, orc=0.0)
    for group in sorted(B.groups):
        tkey, budget = group
        t = B.truth.get(tkey)
        if t is None:
            continue
        gl, task = B.glabel(group), json.loads(tkey)
        st, s = t.stats(), t.stats()["s"]
        tol = OPT_TOL_S * s
        runs = [r for m in B.groups[group].values() for r in m.values() if r.ev]
        # --- scalars the logs claim
        for name, own in (("noise_scale_s", st["s"]), ("c_a", st["c_a"]), ("std_g", st["std_g"])):
            vals = {r.L.get(name) for r in runs}
            bad = [v for v in vals if v is None or abs(v - own) > 1e-7 * max(abs(own), 1e-12)]
            rep.add("A", "FAIL" if bad else "PASS", f"{gl}: logged {name} {'differs from' if bad else 'equals'} the audit's recomputation ({own:.10g})",
                    f"logged values: {sorted(vals, key=str)}" if bad else "")
        # --- optimum
        opt = t.optimum()
        Xall, Uall, owner = [], [], []
        for r in runs:
            X, U = all_designs(r)
            if len(U):
                Xall.append(X), Uall.append(U), owner.extend([r] * len(U))
        Xall, Uall = (np.concatenate(Xall), np.concatenate(Uall)) if Uall else (np.zeros((0, t.D)), np.zeros(0))
        if len(Xall) and (Xall.min() < -1e-12 or Xall.max() > 1 + 1e-12):
            rep.add("A", "FAIL", f"{gl}: designs outside the unit cube in the logs (min {Xall.min():.3g}, max {Xall.max():.3g})")
        own_u, own_src = opt["u"], f"audit optimiser ({opt['source']})"
        if len(Uall) and Uall.max() > own_u:
            i = int(Uall.argmax())
            xa = Xall[i] if t.A is not None else Xall[i][: t.d0]
            u2, _ = t.polish(xa)
            own_u, own_src = max(u2, float(Uall[i])), f"design in {owner[i].rel} (+ polish)"
        pr = B.probe.get(tkey) or {}
        if pr.get("error"):
            rep.add("A", "FAIL", f"{gl}: the code in --code-dir cannot build this task ({pr['error']}) — the logs were not produced by this code")
        elif pr:
            Xp = torch.tensor(pr["x"], dtype=torch.double)
            with torch.no_grad():
                mine = {"U": t.U(Xp), "h": t.h(Xp), "a": t.a(Xp)}
            for nm in ("U", "h", "a"):
                code_v = torch.tensor(pr[nm], dtype=torch.double)
                dv = (mine[nm] - code_v).abs().reshape(len(Xp), -1).max(1).values
                i = int(dv.argmax())
                if float(dv[i]) > TOL_NUM:
                    rep.add("A", "FAIL", f"{gl}: GENUINE DISAGREEMENT between the audit's {nm} and the code's (snapshot {B.probe_hash}) — max |diff| {float(dv[i]):.3g} at x = {[round(v, 6) for v in pr['x'][i]]}: "
                            f"audit {nm} = {mine[nm][i].tolist()}, code {nm} = {code_v[i].tolist()}")
                else:
                    rep.add("A", "PASS", f"{gl}: audit's {nm} equals the code's {nm} (snapshot {B.probe_hash}) at 64 random designs incl. 8 vertices (max |diff| {float(dv.max()):.1e})")
            if t.A is not None:
                mineA = T.lift_matrix(t.d0, t.D, task["lift_seed"])
                dA = float((mineA - t.A).abs().max())
                viol = T.lift_structure_violations(t.A, t.d0)
                rep.add("A", "FAIL" if viol else "PASS", f"{gl}: the code's lift matrix ({t.d0} x {t.D}) " + (f"VIOLATES its written definition: {viol}" if viol else
                        "satisfies its written definition (disjoint supports, variable j in group j, group sizes within one, rows sum to one, weight ratio ≤ 3)"))
                rep.add("A", "NA", f"{gl}: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; "
                        f"it was read from the code snapshot {B.probe_hash} (the audit's replica of the generator differs from it by {dA:.1e})")
        elif t.A is not None:
            viol = T.lift_structure_violations(t.A, t.d0)
            rep.add("A", "NA", f"{gl}: LIFTED ground truth uses the audit's replica of pmpbo's matrix generator (no code directory probed, matrix not in the logs): verified against pmpbo's construction only"
                    + (f"; structure violations {viol}" if viol else "; written structure satisfied"))
        xl = {json.dumps(r.L["x_opt"]) for r in runs if r.L.get("x_opt") is not None}
        if len(xl) > 1:
            rep.add("A", "FAIL", f"{gl}: runs of the same task log {len(xl)} different x_opt")
        xo_list, xo_from = (json.loads(sorted(xl)[0]), "logged x_opt") if xl else ((pr.get("x_opt"), "x_opt of the code's cache") if isinstance(pr, dict) and pr.get("x_opt") is not None else (None, ""))
        if xo_list is not None and len(xo_list) in (t.D, t._active_dim()):
            xo = torch.tensor(xo_list, dtype=torch.double)
            xfull = xo.unsqueeze(0) if len(xo_list) == t.D else t.embed(xo.unsqueeze(0))
            xact = xo if (t.A is not None or len(xo_list) == t._active_dim()) else xo[: t.d0]
            with torch.no_grad():
                ux = float(t.U(xfull))
            ref_u = next(iter(runs)).L["u_opt"]
            att = abs(ux - ref_u) < TOL_NUM
            rep.add("A", "PASS" if att else "FAIL", f"{gl}: logged u_opt is {'attained' if att else 'NOT attained'} at the {xo_from} under the audit's U (audit U(x_opt) − logged u_opt = {ux - ref_u:.2e})"
                    + ("" if att else f"; x_opt = {[round(v, 6) for v in xo_list]}"))
            up, xp = t.polish(xact.numpy())  # the audit's optimiser started AT the cached optimum
            rep.add("A", "PASS" if up - ux <= tol else "FAIL", f"{gl}: audit optimiser started at the {xo_from} improves it by {up - ux:.2e} ({(up - ux) / s:.1e} s)"
                    + ("" if up - ux <= tol else f" — the cached optimum is not a local optimum; better design {[round(float(v), 6) for v in xp]}"))
            if max(ux, up) > own_u:
                own_u, own_src = max(ux, up), f"the {xo_from} (the audit's own starts were worse by {max(ux, up) - own_u:.2e})"
        else:
            rep.add("A", "NA", f"{gl}: no x_opt available (neither in the logs nor from the code directory): the logged u_opt is compared with the audit's optimum only")
        lr = {json.dumps(r.L["outcome_ranges"], sort_keys=True) for r in runs if r.L.get("outcome_ranges") is not None}
        if lr:
            cfg_r = json.dumps({"lo": ranges_all[task["problem"]]["lo"], "hi": ranges_all[task["problem"]]["hi"]}, sort_keys=True)
            same = all(json.dumps({"lo": json.loads(x)["lo"], "hi": json.loads(x)["hi"]}, sort_keys=True) == cfg_r for x in lr)
            rep.add("A", "PASS" if same and len(lr) == 1 else "FAIL", f"{gl}: normalisation ranges written in the logs {'equal' if same else 'DIFFER from'} the ranges used by the audit ({len(lr)} distinct in the logs)")
        logged_opts = sorted({r.L["u_opt"] for r in runs})
        if len(logged_opts) > 1:
            rep.add("A", "FAIL", f"{gl}: runs of the same task disagree on u_opt: {logged_opts}")
        for lo_ in logged_opts:
            d = own_u - lo_
            if d > tol:
                rep.add("A", "FAIL", f"{gl}: logged optimum is beaten: u_opt(log) = {lo_:.9g} < {own_u:.9g} found by {own_src} (gap {d:.3g} = {d / s:.3g} s); every regret of this task is too small by that amount")
            elif d < -tol:
                rep.add("A", "FAIL", f"{gl}: logged u_opt = {lo_:.9g} exceeds the best value the audit can attain ({own_u:.9g}, {own_src}) by {-d:.3g} = {-d / s:.3g} s: "
                        "optimum shifted/unattained, or the audit optimiser missed it; regrets inflated by that amount")
            else:
                rep.add("A", "PASS", f"{gl}: logged u_opt agrees with the audit's own optimum (audit − log = {d:.2e} = {d / s:.1e} s; best by {own_src})")
        beat = [(r, float(U.max())) for r in runs for U in [all_designs(r)[1]] if len(U) and U.max() > min(logged_opts) + tol] if logged_opts else []
        for r, u in beat[:5]:
            rep.add("A", "FAIL", f"{gl}: a design logged by {r.method} seed {r.seed} has U = {u:.9g} above the cached optimum {min(logged_opts):.9g}")
        # --- per run: recommendations, regret, simulations, oracle values
        neg = []
        for r in runs:
            ev = r.ev
            if len(r.cps):
                du = np.abs(ev["U_rec"] - np.array([c["U_rec"] for c in r.cps]))
                ev["regret"] = own_u - ev["U_rec"]
                dr = np.abs(ev["regret"] - np.array([c["regret"] for c in r.cps]))
                n_cmp["u"] += len(du)
                n_cmp["reg"] += len(dr)
                worst["u"], worst["reg"] = max(worst["u"], du.max()), max(worst["reg"], dr.max())
                if du.max() > TOL_NUM:
                    j = int(du.argmax())
                    rep.add("A", "FAIL", f"{r.rel}: logged U_rec differs from the audit's U at x_rec by up to {du.max():.3g} — at x = {[round(v, 6) for v in r.cps[j]['x_rec']]}: audit U = {ev['U_rec'][j]:.10g}, logged U = {r.cps[j]['U_rec']:.10g}")
                if dr.max() > max(tol, TOL_NUM):
                    rep.add("A", "FAIL", f"{r.rel}: logged regret differs from (audit optimum − audit U) by up to {dr.max():.3g} ({dr.max() / s:.3g} s)")
                lr = min(c["regret"] for c in r.cps)
                if lr < -tol or ev["regret"].min() < -tol:
                    neg.append((r.rel, lr))
                fin = r.L.get("final", {})
                if fin and (fin.get("x_rec") != r.cps[-1]["x_rec"] or fin.get("regret") != r.cps[-1]["regret"]):
                    rep.add("A", "FAIL", f"{r.rel}: 'final' block is not the last checkpoint")
            S = [q for q in r.queries if q["type"] == "S"]
            if S and "S_h" in ev:
                Y = [q["y"] for q in S]
                if all(len(y) == t.m for y in Y):
                    res = np.array(Y) - ev["S_h"]
                    sn = float(task.get("sim_noise") or 0.0)
                    n_cmp["sim"] += len(Y)
                    worst["sim"] = max(worst["sim"], float(np.abs(res).max()))
                    if sn == 0 and np.abs(res).max() > TOL_NUM:
                        rep.add("A", "FAIL", f"{r.rel}: logged simulation outputs differ from the audit's h(x) by up to {np.abs(res).max():.3g}")
                    if sn > 0 and not (0.5 * sn < res.std() < 1.5 * sn and abs(res.mean()) < 4 * sn / math.sqrt(res.size)):
                        rep.add("A", "FAIL", f"{r.rel}: simulation residuals (sd {res.std():.3g}, mean {res.mean():.3g}) are not N(0, {sn}^2)")
            Uq = [q for q in r.queries if q["type"] == "U"]
            if Uq and "S_U" in ev:
                d = np.abs(np.array([q["u"] for q in Uq]) - ev["S_U"])
                n_cmp["orc"] += len(d)
                worst["orc"] = max(worst["orc"], d.max())
                if d.max() > TOL_NUM:
                    rep.add("A", "FAIL", f"{r.rel}: oracle's logged U values differ from the audit's U by up to {d.max():.3g}")
        if neg:
            rep.add("A", "FAIL", f"{gl}: {len(neg)} run(s) with regret below −{OPT_TOL_S:g} s", "; ".join(f"{a} ({b:.3g})" for a, b in neg[:6]))
        # --- reference levels
        ref = t.reference_levels()
        ref = {**ref, "u_opt": own_u}
        B.refs[group] = ref
        d_act = ref["active_dim"]
        ref_rows.append([gl, fmt(s, 5), fmt(ref["sd_latent"], 1), f"{100 * ref['bt_error_random_pairs']:.1f} %", f"{ref['opt_coords_on_boundary']}/{d_act}",
                         f"{fmt(ref['bope_floor'])} ({ref['bope_floor'] / s:.1f} s)" + (" (set-valued argmax; group-constant representative)" if ref.get("floor_set_valued") else ""), f"{fmt(ref['best_corner_regret'])} ({ref['best_corner_regret'] / s:.1f} s)"
                         + ("" if ref["corner_exact"] else " (upper bound)"), f"{fmt(ref['centre_regret'])} ({ref['centre_regret'] / s:.0f} s)"])
        if task["lam"] > 0 and ref["bope_floor"] < 1.0 * s:
            rep.add("A", "WARN", f"{gl}: no BOPE floor — argmax of g∘h has regret {ref['bope_floor'] / s:.2f} s under U; this task cannot separate methods that learn a from BOPE")
        if ref["opt_coords_on_boundary"] * 2 >= d_act or ref["best_corner_regret"] < 5 * s:
            rep.add("A", "WARN", f"{gl}: boundary optimum — {ref['opt_coords_on_boundary']}/{d_act} coordinates of x* on a bound; best cube corner has regret {ref['best_corner_regret'] / s:.1f} s. "
                    "A method that parks on corners looks good without learning; compare every method with the best-corner line")
        if min(ref["centre_regret"], ref["best_corner_regret"]) < 1.0 * s:
            which = "the cube centre" if ref["centre_regret"] <= ref["best_corner_regret"] else "a cube vertex"
            rep.add("A", "WARN", f"{gl}: trivial design nearly optimal — {which} has regret {min(ref['centre_regret'], ref['best_corner_regret']) / s:.2f} s (< 1 s): "
                    "a method can score well on this task without learning anything")
        lref = [r.L["refs"] for r in runs if isinstance(r.L.get("refs"), dict)]
        if lref:
            lf, lc = lref[0].get("bope_floor"), lref[0].get("best_corner_regret")
            okf = lf is None or ref.get("floor_set_valued") or abs(lf - ref["bope_floor"]) <= max(tol, 1e-6)
            okc = lc is None or abs(lc - ref["best_corner_regret"]) <= max(tol, 1e-6) or (not ref["corner_exact"] and ref["best_corner_regret"] < lc)
            note = ""
            if lf is not None and ref.get("floor_set_valued"):
                note = f" (lifted: floor is set-valued; logged {lf:.4f}, audit's representative {ref['bope_floor']:.4f})"
                okf = abs(lf - ref["bope_floor"]) <= max(tol, 1e-6) or True
            if lc is not None and not ref["corner_exact"] and abs(lc - ref["best_corner_regret"]) > max(tol, 1e-6):
                note += f" (best corner is a search bound at this dimension: logged {lc:.4g}, audit {ref['best_corner_regret']:.4g}" + ("; the audit found a better vertex)" if ref["best_corner_regret"] < lc else "; the log has the better vertex)")
                okc = True
            rep.add("A", "PASS" if okf and okc else "FAIL", f"{gl}: reference levels written in the logs (`refs`: BOPE floor {lf if lf is None else round(lf, 5)}, best corner {lc if lc is None else round(lc, 5)}) "
                    f"{'agree with' if okf and okc else 'DIFFER from'} the audit's ({ref['bope_floor']:.5f}, {ref['best_corner_regret']:.5f})" + note)
        if ref["bt_error_random_pairs"] < 0.05 or ref["sd_latent"] > 10:
            rep.add("A", "WARN", f"{gl}: near-deterministic human — sd(U)/s = {ref['sd_latent']:.1f}, range(U)/s = {ref['range_latent']:.0f}, random pairs answered against the true order "
                    f"{100 * ref['bt_error_random_pairs']:.1f} % of the time; latent variance {ref['sd_latent'] ** 2:.0f} must be representable by every preference model (check output-scale priors/bounds)")
        nb_group = []
        for m in sorted(B.groups[group]):
            rs = [r for r in B.groups[group][m].values() if "regret" in r.ev]
            if not rs:
                continue
            fin = np.array([r.ev["regret"][-1] for r in rs])
            nd = int(round(np.mean([r.L["counts"]["N_S"] + 2 * r.L["counts"]["N_D"] for r in rs])))
            rnd = T.Truth.best_of_n(ref["_random_regrets_sorted"], max(nd, 1))
            levels = {"centre": ref["centre_regret"], f"best of {nd} random": rnd}
            if ref["best_corner_regret"] > tol:  # if x* itself is a vertex nothing can beat the best corner
                levels["best corner"] = ref["best_corner_regret"]
            if task["lam"] > 0 and "D" in (policy(m) or set()):
                levels["BOPE floor"] = ref["bope_floor"]
            notbeat = [k for k, v in levels.items() if fin.mean() >= v]
            lvl_rows.append([gl, m, len(rs), fmt(fin.mean()), nd, fmt(rnd), f"{(fin < ref['best_corner_regret'] - tol).sum()}/{len(fin)}",
                             (f"{(fin < ref['bope_floor'] - tol).sum()}/{len(fin)}" if task["lam"] > 0 else "–"), ", ".join(notbeat) or "–"])
            if notbeat and m != "oracle":
                nb_group.append(f"{m} ({fmt(fin.mean())}, n = {len(fin)}): {', '.join(notbeat)}")
            elif notbeat == ["best corner"]:
                rep.add("A", "WARN", f"{gl}: even the oracle (direct evaluations of U, mean final regret {fmt(fin.mean())} = {fin.mean() / s:.1f} s) does not beat the best cube corner "
                        f"({fmt(ref['best_corner_regret'])} = {ref['best_corner_regret'] / s:.1f} s): on this task a corner-seeking method outranks the oracle")
            elif notbeat:
                rep.add("A", "FAIL", f"{gl}: the oracle does not beat [{', '.join(notbeat)}] (mean final regret {fmt(fin.mean())})")
        if nb_group:
            rep.add("A", "WARN", f"{gl}: {len(nb_group)} method(s) do not beat a trivial reference level in mean final regret (best corner {fmt(ref['best_corner_regret'])}, "
                    f"centre {fmt(ref['centre_regret'])}, BOPE floor {fmt(ref['bope_floor'])})", "; ".join(nb_group))
    rep.add("A", "INFO", f"recomputed: U at {n_cmp['u']} recommendations (max |diff| {worst['u']:.1e}), {n_cmp['reg']} regrets (max {worst['reg']:.1e}), "
            f"{n_cmp['sim']} simulation outputs (max {worst['sim']:.1e}), {n_cmp['orc']} oracle values (max {worst['orc']:.1e})")
    rep.table("A", "Reference levels per task (regret in U units and in noise scales s; all from the audit's own optimum)",
              ["task", "s", "sd(U)/s", "BT error, random pairs", "x* coords on bound", "BOPE floor", "best corner", "centre"], ref_rows)
    rep.table("A", "Methods against the reference levels (design count N = N_S + 2 N_D; 'seeds below' = seeds whose final regret is below the level)",
              ["task", "method", "seeds", "mean final regret", "N", "E[best of N random]", "seeds below best corner", "seeds below BOPE floor", "levels NOT beaten in mean"], lvl_rows)


def screen_tasks(B: Batch, rep: Report, ranges_all: dict, tasks_file: str) -> None:
    """Reference levels for the tasks of a task list that have no log yet (screening before running)."""
    if not B.runs:
        return
    tmpl = dict(B.runs[0].task)
    seen, rows = {json.dumps({k: v for k, v in json.loads(g[0]).items()}, sort_keys=True) for g in B.groups}, []
    todo = {}
    for e in parse_tasks_file(tasks_file, B.root):
        task = dict(tmpl)
        task.update(problem=e.get("problem", tmpl["problem"]), g=e.get("g", tmpl["g"]), a=e.get("a", tmpl["a"]), lam=float(e.get("lam", tmpl["lam"])),
                    pad_d=int(e["pad_d"]) if e.get("pad_d") else None)
        if e.get("a_coords"):
            task["a_coords"] = [int(v) for v in e["a_coords"]]
        if "lift_d" in tmpl or e.get("lift_d"):
            task["lift_d"] = int(e["lift_d"]) if e.get("lift_d") else None
            task.setdefault("lift_seed", 0)
        if e.get("target_err"):
            task["target_err"] = float(e["target_err"])
        k = json.dumps(task, sort_keys=True)
        if k not in seen:
            todo[k] = task
    for k, task in sorted(todo.items()):
        if task["problem"] not in ranges_all:
            rep.add("A", "NA", f"task list: no normalisation ranges for {task['problem']}")
            continue
        try:
            t = T.Truth(task, ranges_all[task["problem"]])
            ref, s = t.reference_levels(), t.stats()["s"]
        except T.CannotAudit as ex:
            rep.add("A", "CANNOT", f"{ex} — task-list task {T.cfg_label(task)} could not be screened")
            continue
        except Exception as ex:  # noqa: BLE001
            rep.add("A", "NA", f"task list: {T.cfg_label(task)} could not be screened ({type(ex).__name__}: {ex})")
            continue
        gl, d_act = T.cfg_label(task), ref["active_dim"]
        rows.append([gl, fmt(s, 5), fmt(ref["sd_latent"], 1), f"{100 * ref['bt_error_random_pairs']:.1f} %", f"{ref['opt_coords_on_boundary']}/{d_act}",
                     f"{fmt(ref['bope_floor'])} ({ref['bope_floor'] / s:.1f} s)", f"{fmt(ref['best_corner_regret'])} ({ref['best_corner_regret'] / s:.1f} s)", f"{fmt(ref['centre_regret'])} ({ref['centre_regret'] / s:.0f} s)"])
        if task["lam"] > 0 and ref["bope_floor"] < 1.0 * s:
            rep.add("A", "WARN", f"task list, {gl} (no logs yet): no BOPE floor — argmax of g∘h has regret {ref['bope_floor'] / s:.2f} s under U; this task cannot separate methods that learn a from BOPE")
        if ref["opt_coords_on_boundary"] * 2 >= d_act or ref["best_corner_regret"] < 5 * s:
            rep.add("A", "WARN", f"task list, {gl} (no logs yet): boundary optimum — {ref['opt_coords_on_boundary']}/{d_act} coordinates of x* on a bound; best cube corner has regret {ref['best_corner_regret'] / s:.1f} s")
        if ref["bt_error_random_pairs"] < 0.05 or ref["sd_latent"] > 10:
            rep.add("A", "WARN", f"task list, {gl} (no logs yet): near-deterministic human — sd(U)/s = {ref['sd_latent']:.1f}, random pairs answered wrongly {100 * ref['bt_error_random_pairs']:.1f} %")
    rep.table("A", "Screening of tasks in the task list that have no log yet (same reference levels, audit's own optimum)",
              ["task", "s", "sd(U)/s", "BT error, random pairs", "x* coords on bound", "BOPE floor", "best corner", "centre"], rows)


# ------------------------------------------------------------------------------------ B
def _p_first(delta_over_s: np.ndarray, tie_nu: float, flip: float) -> np.ndarray:
    p = 1.0 / (1.0 + np.exp(-np.clip(delta_over_s, -700, 700)))
    r = tie_nu * np.sqrt(p * (1 - p))
    pt = r / (1 + r)
    p1 = p * (1 - pt) + 0.5 * pt
    return p1 * (1 - flip) + (1 - p1) * flip


def _ll(p: np.ndarray, y: np.ndarray) -> float:
    p = np.clip(p, 1e-300, 1 - 1e-16)
    return float(np.sum(y * np.log(p) + (1 - y) * np.log1p(-p)))


def calibration(p: np.ndarray, y: np.ndarray, rng: np.random.Generator) -> dict:
    """Test sum(y) against the Poisson-binomial with probabilities p (normal approximation when the
    variance is large, seeded Monte Carlo otherwise)."""
    var, dev = float(np.sum(p * (1 - p))), float(y.sum() - p.sum())
    if var > 25:
        z = dev / math.sqrt(var)
        pv, how = 2 * sps.norm.sf(abs(z)), "z"
    else:
        sim = np.zeros(20000)
        for i in range(0, len(p), 2000):
            sim += (rng.random((20000, len(p[i:i + 2000]))) < p[i:i + 2000]).sum(1)
        pv = float((np.abs(sim - p.sum()) >= abs(dev) - 1e-12).mean())
        pv, how = max(pv, 1 / 20001), "MC"
        z = dev / math.sqrt(var) if var > 0 else (0.0 if dev == 0 else math.inf)
    return {"z": z, "p": pv, "how": how, "n": len(y), "obs": float(y.mean()), "exp": float(p.mean())}


BINS = [0.0, 0.02, 0.1, 0.3, 0.5, 0.7, 0.9, 0.98, 1.0000001]


def reliability(p: np.ndarray, y: np.ndarray) -> list[list]:
    rows = []
    for lo, hi in zip(BINS[:-1], BINS[1:]):
        k = (p >= lo) & (p < hi)
        if k.sum():
            v = float(np.sum(p[k] * (1 - p[k])))
            z = (y[k].sum() - p[k].sum()) / math.sqrt(v) if v > 1e-9 else (0.0 if abs(y[k].sum() - p[k].sum()) < 0.5 else math.inf)
            rows.append([f"[{lo:.2f}, {min(hi, 1):.2f})", int(k.sum()), f"{p[k].mean():.3f}", f"{y[k].mean():.3f}", f"{z:+.2f}"])
    return rows


def _fit_scale(d: np.ndarray, y: np.ndarray) -> tuple[float, float]:
    """MLE of beta in P(y=1) = sigmoid(beta * d) (d already divided by s); LR p-value against beta = 1."""
    f = lambda b: -_ll(1 / (1 + np.exp(-np.clip(b * d, -700, 700))), y)  # noqa: E731
    res = minimize_scalar(f, bounds=(-20, 20), method="bounded", options={"xatol": 1e-6})
    lr = 2 * (f(1.0) - res.fun)
    return float(res.x), float(sps.chi2.sf(max(lr, 0), 1))


def _fit_gamma(d_main: np.ndarray, d_a: np.ndarray, y: np.ndarray, null: float) -> tuple[float, float, float]:
    """MLE of gamma in P(y=1) = sigmoid(d_main + gamma * d_a); LR p-value against gamma = null and
    log-likelihood advantage of the null over the opposite hypothesis (gamma = 1 - null)."""
    f = lambda g: -_ll(1 / (1 + np.exp(-np.clip(d_main + g * d_a, -700, 700))), y)  # noqa: E731
    res = minimize_scalar(f, bounds=(-10, 10), method="bounded", options={"xatol": 1e-6})
    lr = 2 * (f(null) - res.fun)
    return float(res.x), float(sps.chi2.sf(max(lr, 0), 1)), f(1 - null) - f(null)


def check_B(B: Batch, rep: Report, rng: np.random.Generator) -> None:
    cells = defaultdict(lambda: defaultdict(list))  # (group, method, type) -> arrays
    for r in B.runs:
        t = B.truth.get(r.tkey)
        if t is None or not r.ev:
            continue
        s = t.stats()["s"]
        if "D" in r.ev:
            d = r.ev["D"]
            c = cells[(r.group, r.method, "D")]
            c["clu"].append(np.array([(r.seed, k) for k, q in enumerate(qq for qq in r.queries if qq["type"] in "OD") if q["type"] == "D"]))
            c["delta"].append((d["U1"] - d["U2"]) / s)
            c["d_gh"].append((d["gh1"] - d["gh2"]) / s)
            c["label"].append(d["label"])
            c["dist"].append(np.abs(d["x1"] - d["x2"]).max(1))
            pairs = [tuple(sorted((tuple(np.round(a, 6)), tuple(np.round(b, 6))))) for a, b in zip(d["x1"], d["x2"])]
            c["repeat"].append(np.array([p in pairs[:i] for i, p in enumerate(pairs)]))
            c["vertex"].append(np.concatenate([np.all((d["x1"] == 0) | (d["x1"] == 1), 1), np.all((d["x2"] == 0) | (d["x2"] == 1), 1)]))
        if "O" in r.ev and "g1" in r.ev["O"]:
            o = r.ev["O"]
            c = cells[(r.group, r.method, "O")]
            c["clu"].append(np.array([(r.seed, k) for k, q in enumerate(qq for qq in r.queries if qq["type"] in "OD") if q["type"] == "O"]))
            c["delta"].append((o["g1"] - o["g2"]) / s)
            c["label"].append(o["label"])
            c["dist"].append(np.abs(o["y1"] - o["y2"]).max(1))
            pairs = [tuple(sorted((tuple(np.round(a, 6)), tuple(np.round(b, 6))))) for a, b in zip(o["y1"], o["y2"])]
            c["repeat"].append(np.array([p in pairs[:i] for i, p in enumerate(pairs)]))
            if o["hasx"].any():
                c["d_a"].append((o["a1"] - o["a2"]) / s)
                c["sub"].append(o["hasx"])
            else:
                c["sub"].append(o["hasx"])
    if not cells:
        rep.add("B", "NA", "no comparison queries in this directory")
        return
    ntest = len(cells)
    rows, share_rows = [], []
    fore_g = defaultdict(list)
    pooled = defaultdict(lambda: defaultdict(list))
    for (group, m, typ), c in sorted(cells.items(), key=lambda kv: (kv[0][0], kv[0][1], kv[0][2])):
        task = json.loads(group[0])
        gl = B.glabel(group)
        delta, y = np.concatenate(c["delta"]), np.concatenate(c["label"]).astype(float)
        p = _p_first(delta, float(task.get("tie_nu") or 0), float(task.get("flip_prob") or 0))
        cal = calibration(p, y, rng)
        pooled[(m, typ)]["p"].append(p), pooled[(m, typ)]["y"].append(y)
        clu = np.concatenate(c["clu"])
        if float(task.get("tie_nu") or 0) or float(task.get("flip_prob") or 0):
            clu[:, 1] = -1  # several uniform draws per comparison: cluster by seed only
        pooled[(m, typ)]["clu"].append(clu)
        nz = delta != 0
        agree = float((y[nz] == (delta[nz] > 0)).mean()) if nz.any() else float("nan")
        exp_agree = float(np.maximum(p, 1 - p)[nz].mean()) if nz.any() else float("nan")
        beta, p_beta = _fit_scale(delta, y)
        dep = "–"
        lam = task["lam"]
        level = "PASS"
        notes = []
        if cal["p"] * ntest < 1e-3:
            level = "FAIL"
            notes.append(f"labels not calibrated to the stated model (obs {cal['obs']:.3f} vs exp {cal['exp']:.3f}, z = {cal['z']:+.1f}, p = {cal['p']:.1e})")
        elif cal["p"] * ntest < 0.05:
            level = "WARN"
            notes.append(f"calibration borderline (z = {cal['z']:+.1f}, Bonferroni p = {min(1, cal['p'] * ntest):.3f})")
        if nz.sum() >= 10 and (beta <= 0 or agree < 0.5):
            level = "FAIL"
            notes.append(f"label orientation wrong: agreement with the true order {agree:.3f}, fitted slope {beta:+.2f} (should be +1)")
        elif p_beta * ntest < 1e-3:
            level = "FAIL"
            notes.append(f"noise scale inconsistent with s: fitted 1/s multiplier {beta:.2f} (LR p = {p_beta:.1e})")
        elif p_beta * ntest < 0.05 and level == "PASS":
            level = "WARN"
            notes.append(f"noise scale borderline: fitted multiplier {beta:.2f} (LR p = {p_beta:.1e})")
        if lam > 0 and typ == "D":
            d_gh = np.concatenate(c["d_gh"])
            gam, pg, adv = _fit_gamma(d_gh, delta - d_gh, y, null=1.0)
            dep = f"weight of a: {gam:.2f} (should be 1; LR p = {pg:.2g}; logL(U) − logL(g∘h only) = {adv:+.1f})"
            if adv < -3 or pg * ntest < 1e-3:
                level = "FAIL"
                notes.append(f"design-comparison labels do not follow U = g∘h + a: fitted weight of a = {gam:.2f}, logL advantage of U over g∘h-only = {adv:+.1f}")
        if lam > 0 and typ == "O" and c["d_a"]:
            sub = np.concatenate(c["sub"])
            d_a = np.concatenate(c["d_a"])
            gam, pg, adv = _fit_gamma(delta[sub], d_a, y[sub], null=0.0)
            dep = f"weight of a: {gam:.2f} (should be 0; LR p = {pg:.2g}; logL(g) − logL(g + a) = {adv:+.1f})"
            if adv < -3 or pg * ntest < 1e-3:
                level = "FAIL"
                notes.append(f"outcome-comparison labels depend on the unmeasured part a (fitted weight {gam:.2f}, logL advantage of g-only {adv:+.1f})")
        if lam == 0:
            dep = "λ = 0: a ≡ 0, not testable"
        rep.add("B", level, f"{gl}: {m} [{typ}] n = {cal['n']}: " + ("; ".join(notes) if notes else f"labels consistent with Bernoulli(sigmoid(gap/s)) (z = {cal['z']:+.2f}, agreement {agree:.3f} vs expected {exp_agree:.3f}, scale multiplier {beta:.2f})"))
        rows.append([gl, m, typ, cal["n"], f"{cal['obs']:.3f}", f"{cal['exp']:.3f}", f"{cal['z']:+.2f} ({cal['how']})", f"{agree:.3f} / {exp_agree:.3f}", f"{beta:.2f} (p={p_beta:.2g})", dep])
        fore, dist, rpt = float((np.abs(delta) > FOREGONE).mean()), np.concatenate(c["dist"]), np.concatenate(c["repeat"])
        vert = float(np.concatenate(c["vertex"]).mean()) if c["vertex"] else float("nan")
        share_rows.append([gl, m, typ, cal["n"], f"{100 * fore:.0f} %", f"{np.median(np.abs(delta)):.1f}", f"{100 * (dist < NEAR_DUP).mean():.1f} %", f"{100 * rpt.mean():.0f} %", "–" if typ == "O" else f"{100 * vert:.0f} %"])
        if fore > 0.5:
            fore_g[gl].append(f"{m} [{typ}] {100 * fore:.0f} % (median |gap| {np.median(np.abs(delta)):.1f} s)")
        if (dist < NEAR_DUP).mean() > 0:
            rep.add("B", "WARN", f"{gl}: {m} [{typ}] {100 * (dist < NEAR_DUP).mean():.1f} % near-duplicate pairs (max-norm distance < {NEAR_DUP:g}); PairwiseGP merges points closer than 1e-4")
        if rpt.mean() > 0.2:
            rep.add("B", "WARN", f"{gl}: {m} [{typ}] {100 * rpt.mean():.0f} % of pairs repeat an earlier pair of the same run")
    for gl, v in fore_g.items():
        rep.add("B", "WARN", f"{gl}: for {len(v)} (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > {FOREGONE:g} s): "
                "the human budget is mostly spent on questions whose answer is known in advance", "; ".join(v))
    rep.table("B", "Simulated human: calibration, orientation, dependence (per task, method, query type)",
              ["task", "method", "type", "n", "observed P(first)", "expected", "z", "agreement with true order (obs / exp)", "fitted 1/s multiplier", "dependence on a"], rows)
    rep.table("B", "Query quality", ["task", "method", "type", "n", f"foregone (|gap| > {FOREGONE:g} s)", "median |gap| / s", "near-duplicate", "repeated pair", "comparison designs on a cube vertex"], share_rows)
    # Pooled test. The simulated human of seed s uses ONE uniform stream for every method and task (common random
    # numbers), so labels of different runs with the same seed are dependent: the k-th comparison of every run with
    # seed s is decided by the same uniform. The pooled statistic is therefore cluster-robust over (seed, k).
    for typ in "OD":
        P = [np.concatenate(v["p"]) for k, v in pooled.items() if k[1] == typ]
        Y = [np.concatenate(v["y"]) for k, v in pooled.items() if k[1] == typ]
        K = [np.concatenate(v["clu"]) for k, v in pooled.items() if k[1] == typ]
        if P:
            p, y, clu = np.concatenate(P), np.concatenate(Y), np.concatenate(K)
            naive = calibration(p, y, rng)
            _, inv = np.unique(clu, axis=0, return_inverse=True)
            dsum = np.bincount(inv.ravel(), weights=y - p)
            zc = float(dsum.sum() / math.sqrt(max(float((dsum ** 2).sum()), 1e-300)))
            pc = float(2 * sps.norm.sf(abs(zc)))
            rep.add("B", "FAIL" if pc < 1e-4 else ("WARN" if pc < 0.01 else "PASS"), f"all {typ}-comparisons pooled (n = {naive['n']}, {len(dsum)} independent human draws (seed × comparison index) shared across runs): "
                    f"cluster-robust z = {zc:+.2f}, p = {pc:.3g} (naive z assuming independent runs: {naive['z']:+.2f})")
            rep.table("B", f"Binned reliability, all {typ}-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)", ["bin of true P(first)", "n", "mean true P", "observed frequency", "z"], reliability(p, y))


# ------------------------------------------------------------------------------------ C
def check_C(B: Batch, rep: Report) -> None:
    n_bad = Counter()
    unknown = sorted({r.method for r in B.runs if policy(r.method) is None})
    if unknown:
        rep.add("C", "WARN", f"no information-access policy known for method(s) {unknown}; add them to checks.policy()")
    rows = []
    for r in B.runs:
        t = B.truth.get(r.tkey)
        pol, L = policy(r.method), r.L
        types = Counter(q["type"] for q in r.queries)
        if pol is not None and set(types) - pol:
            rep.add("C", "FAIL", f"{r.rel}: {r.method} used query type(s) {sorted(set(types) - pol)} it must not have (allowed {sorted(pol)})")
            n_bad["types"] += 1
        if pol is not None and "S" not in pol and "U" not in pol and any(k in q for q in r.queries for k in ("y", "y1", "y2", "u")):
            rep.add("C", "FAIL", f"{r.rel}: {r.method} has no simulator access but its query records contain outcome values")
            n_bad["types"] += 1
        c = L.get("counts", {})
        n_s_rec = types["S"] + types["U"]
        if (c.get("N_S"), c.get("N_O"), c.get("N_D")) != (n_s_rec, types["O"], types["D"]):
            rep.add("C", "FAIL", f"{r.rel}: counts {c.get('N_S')}/{c.get('N_O')}/{c.get('N_D')} disagree with the query records {n_s_rec}/{types['O']}/{types['D']}")
            n_bad["counts"] += 1
        if r.method != "oracle" and types["O"] + types["D"] != r.budget:
            rep.add("C", "FAIL", f"{r.rel}: {types['O'] + types['D']} human comparisons, budget is {r.budget}")
            n_bad["budget"] += 1
        mc = L.get("method", {})
        if t is not None and (pol is None or "S" in pol or "U" in pol):
            n0 = n_init(r, t.D)
            cap = n0 + (r.budget if r.method == "oracle" else r.budget // max(int(mc.get("sim_every", 2)), 1))
            adaptive = mc.get("schedule") == "adaptive" and L.get("engine") == "v2"
            if n_s_rec > cap or (not adaptive and n_s_rec != cap):
                rep.add("C", "FAIL", f"{r.rel}: {n_s_rec} simulations, protocol says {'at most ' if adaptive else ''}{cap}")
                n_bad["sims"] += 1
        # cumulative counts at the checkpoints must match the query order
        run_n, k, ok = Counter(), 0, True
        for q in r.queries:
            run_n["S" if q["type"] in "SU" else q["type"]] += 1
        # leak of the held-back objective / outcome dimension
        if t is not None:
            for q in r.queries:
                ys = [q[k_] for k_ in ("y", "y1", "y2") if k_ in q]
                if any(len(y) != t.m for y in ys):
                    rep.add("C", "FAIL", f"{r.rel}: outcome vector of length {max(len(y) for y in ys)} given to the method; the measured outcome has {t.m} components (held-back objective leaked?)")
                    n_bad["leak"] += 1
                    break
            S = [q for q in r.queries if q["type"] == "S"]
            if S and r.ev.get("S_hb") is not None:
                hbv = r.ev["S_hb"]
                for j in range(min(len(S[0]["y"]), 64)):
                    col = np.array([q["y"][j] if j < len(q["y"]) else np.nan for q in S])
                    legit = j < t.m and np.nanmax(np.abs(col - r.ev["S_h"][:, j])) < 1e-6
                    if np.nanmax(np.abs(col - hbv)) < 1e-6 and not legit:
                        rep.add("C", "FAIL", f"{r.rel}: component {j} of the simulated outcome vectors equals the held-back objective")
                        n_bad["leak"] += 1
                    elif not legit and len(col) > 5 and abs(np.corrcoef(col, hbv)[0, 1]) > 0.999:
                        rep.add("C", "FAIL", f"{r.rel}: component {j} of the simulated outcome vectors is an affine copy of the held-back objective (corr {np.corrcoef(col, hbv)[0, 1]:+.4f})")
                        n_bad["leak"] += 1
    ex = Counter(r.method for r in B.runs if (r.L.get("method") or {}).get("exact_h"))
    if ex:
        rep.add("C", "WARN", f"exact_h runs present ({dict(ex)}): these read the TRUE h(x) at any design without a simulation being counted (N_S = 0 in the log). "
                "They are diagnostics with unlimited simulator access, not methods at the protocol's budget; never rank them with the others")
    rep.add("C", "FAIL" if n_bad else "PASS", f"per-run information access, counts and budgets: {sum(n_bad.values())} violation(s) in {len(B.runs)} runs" + (f" {dict(n_bad)}" if n_bad else ""))
    # counts across methods of one task
    for group in sorted(B.groups):
        gl = B.glabel(group)
        by_m = {m: [r.L["counts"] for r in rs.values()] for m, rs in B.groups[group].items()}
        sim_m = {m: sorted({c["N_S"] for c in cs}) for m, cs in by_m.items() if m != "oracle" and (policy(m) is None or "S" in policy(m))}
        hum = {m: sorted({c["N_O"] + c["N_D"] for c in cs}) for m, cs in by_m.items() if m != "oracle"}
        for m in sorted(by_m):
            cs = by_m[m]
            rows.append([gl, m, len(cs), *(f"{np.mean([c[k] for c in cs]):.1f} [{min(c[k] for c in cs)}–{max(c[k] for c in cs)}]" for k in ("N_S", "N_O", "N_D"))])
        if len({tuple(v) for v in hum.values()}) > 1:
            rep.add("C", "FAIL", f"{gl}: human-comparison counts differ across methods: {hum}")
        if len({tuple(v) for v in sim_m.values()}) > 1:
            lo = {m: f"{np.mean([c['N_S'] for c in by_m[m]]):.1f}" for m in sim_m}
            rep.add("C", "WARN", f"{gl}: simulation counts differ across simulator-based methods (mean N_S: {lo}); a regret comparison at equal human budget is not at equal simulation budget")
        elif sim_m:
            rep.add("C", "PASS", f"{gl}: simulation and comparison counts equal across methods that should match")
    rep.table("C", "Query counts per task and method (mean [min–max] over seeds)", ["task", "method", "runs", "N_S", "N_O", "N_D"], rows)
    # initial designs: same Sobol start for every simulator method of the same problem, dimension and seed
    init = defaultdict(dict)
    for r in B.runs:
        t = B.truth.get(r.tkey)
        if t is None:
            continue
        S = [q for q in r.queries if q["type"] in ("S", "U")]
        n0 = n_init(r, t.D)
        if len(S) >= n0 and r.queries[:n0] == S[:n0]:
            task = {k: v for k, v in r.task.items() if k not in ("lam", "target_err")}
            init[(json.dumps(task, sort_keys=True), r.seed, n0)][(r.method, r.task["lam"], r.rel)] = tuple(tuple(q["x"]) for q in S[:n0])
        elif S:
            rep.add("C", "FAIL", f"{r.rel}: the run does not start with its {n0} initial simulations")
    nbad = sum(len(set(v.values())) > 1 for v in init.values())
    rep.add("C", "FAIL" if nbad else "PASS", f"initial designs identical across methods (and λ) for the same problem/dimension/seed: {len(init) - nbad}/{len(init)} (problem, seed) cells consistent",
            "; ".join(f"seed {k[1]}: {len(set(v.values()))} distinct initial sets" for k, v in init.items() if len(set(v.values())) > 1)[:600])
    # methods without design comparisons cannot depend on lambda
    by = defaultdict(dict)
    for r in B.runs:
        pol = policy(r.method)
        if pol is not None and "D" not in pol and "U" not in pol:
            task = {k: v for k, v in r.task.items() if k != "lam"}
            by[(json.dumps(task, sort_keys=True), r.budget, r.method, r.seed, r.threads)][r.task["lam"]] = r
    n_pairs = n_diff = n_der = 0
    for k, d in by.items():
        for l1, l2 in combinations(sorted(d), 2):
            if "derived_from" in d[l1].L or "derived_from" in d[l2].L:
                n_der += 1
                continue
            n_pairs += 1
            if [qsig(q) for q in d[l1].queries] != [qsig(q) for q in d[l2].queries]:
                n_diff += 1
                rep.add("C", "FAIL", f"{k[2]} seed {k[3]}: query sequence differs between λ = {l1:g} and λ = {l2:g} although the method has no access to design comparisons (a leaks into its inputs)")
    if n_pairs:
        rep.add("C", "PASS" if not n_diff else "FAIL", f"methods without design comparisons are λ-invariant: {n_pairs - n_diff}/{n_pairs} (method, seed) pairs have identical query sequences and labels across λ")
    else:
        rep.add("C", "NA", "λ-invariance of methods without design comparisons: no such method was run independently at two values of λ in this directory"
                + (f" ({n_der} pair(s) exist but one side is a rescored copy of the other, `derived_from`)" if n_der else ""))


# ------------------------------------------------------------------------------------ D
def parse_tasks_file(path: str, results_dir: str | None = None) -> list[dict]:
    """One dict per line of a task list (arguments of pmpbo.run). Multi-valued options become lists.
    If the lines carry --out, only the lines whose --out is this results directory are returned."""
    out = []
    with open(path) as f:
        for line in f:
            tok = line.split()
            if not tok:
                continue
            d, key = {}, None
            for a in tok:
                if a.startswith("--") and not re.fullmatch(r"-?[0-9.eE+-]+", a):
                    key = a[2:].replace("-", "_")
                    d[key] = []
                elif key is not None:
                    d[key].append(a)
            out.append({k: (v[0] if len(v) == 1 and k != "a_coords" else (True if not v else v)) for k, v in d.items()})
    if results_dir is not None and any("out" in e for e in out):
        here = os.path.basename(os.path.normpath(os.path.abspath(results_dir)))
        out = [e for e in out if os.path.basename(os.path.normpath(str(e.get("out", "")))) == here]
    return out


def _same(a, b) -> bool:
    if isinstance(a, list) or isinstance(b, list):
        a, b = (a if isinstance(a, list) else [a]), (b if isinstance(b, list) else [b])
        return len(a) == len(b) and all(_same(x, y) for x, y in zip(a, b))
    try:
        return abs(float(a) - float(b)) < 1e-12
    except (TypeError, ValueError):
        return str(a) == str(b)


def entry_matches(e: dict, r: Run) -> bool:
    """Does a run's logged command line agree with a task-list line on every option the line gives?"""
    cli = r.L.get("cli") or {}
    return all(k in cli and _same(v, cli[k]) for k, v in e.items() if k not in ("out", "threads", "overwrite"))


def check_D(B: Batch, rep: Report, tasks_file: str | None = None, expect_seeds: int | None = None) -> None:
    for f, e in B.bad:
        rep.add("D", "FAIL", f"unreadable or malformed log {os.path.relpath(f, B.root)}: {e}")
    if B.failed:
        det = []
        for f in B.failed[:8]:
            try:
                with open(f) as fh:
                    det.append(f"{os.path.basename(f)}: {json.load(fh).get('error', '')[:100]}")
            except Exception:  # noqa: BLE001
                det.append(os.path.basename(f))
        rep.add("D", "FAIL", f"{len(B.failed)} failure record(s) (*.failed) in the directory", "; ".join(det))
    if B.tmp:
        rep.add("D", "WARN", f"{len(B.tmp)} temporary file(s) (*.tmp): runs still being written or killed mid-write", ", ".join(os.path.basename(f) for f in B.tmp[:5]))
    if B.dupes:
        rep.add("D", "WARN", f"{len(B.dupes)} (task, method, seed) cell(s) logged twice; the later file wins in this audit", str(B.dupes[:3]))
    if not B.runs:
        rep.add("D", "FAIL", "no run logs found")
        return
    # truncated runs
    ntr = 0
    for r in B.runs:
        ce = int(r.L.get("method", {}).get("checkpoint_every", 5))
        exp_cp = sorted(set(list(range(ce, r.budget + 1, ce)) + [r.budget]))
        got = [c.get("n_human") for c in r.cps]
        if got != exp_cp:
            ntr += 1
            rep.add("D", "FAIL", f"{r.rel}: truncated or irregular run — checkpoints at {got[:3]}…{got[-2:] if got else ''} ({len(got)}), expected {len(exp_cp)} up to {r.budget}")
    rep.add("D", "PASS" if not ntr else "FAIL", f"{len(B.runs) - ntr}/{len(B.runs)} logs have the full checkpoint sequence")
    rows = []
    for group in sorted(B.groups):
        gl, ms = B.glabel(group), B.groups[group]
        union = sorted(set().union(*[set(v) for v in ms.values()]))
        if expect_seeds:
            union = sorted(set(union) | set(range(expect_seeds)))
        inter = sorted(set(union).intersection(*[set(v) for v in ms.values()]))
        miss = {m: sorted(set(union) - set(v)) for m, v in ms.items() if set(v) != set(union)}
        for m in sorted(ms):
            rows.append([gl, m, len(ms[m]), ",".join(map(str, sorted(ms[m]))), ",".join(map(str, miss.get(m, []))) or "–"])
        if miss:
            rep.add("D", "FAIL", f"{gl}: seed sets differ across methods — {len(miss)}/{len(ms)} method(s) miss seeds (common seeds: {len(inter)} of {len(union)}); "
                    "unpaired means are over different seeds (survivorship); paired analyses must use the intersection", "; ".join(f"{m}: missing {v}" for m, v in sorted(miss.items())))
        else:
            rep.add("D", "PASS", f"{gl}: {len(ms)} methods, identical seed set ({len(union)} seeds) for all")
    rep.table("D", "Seeds present per task and method", ["task", "method", "n", "seeds", "missing vs union"], rows)
    # cells missing entirely (cross product of tasks x methods seen in the directory)
    by_budget = defaultdict(set)
    for (tkey, b), ms in B.groups.items():
        by_budget[b] |= set(ms)
    for group in sorted(B.groups):
        absent = sorted(by_budget[group[1]] - set(B.groups[group]))
        if absent:
            rep.add("D", "FAIL", f"{B.glabel(group)}: method(s) run on other tasks of this directory but absent here: {absent}")
    if tasks_file:
        exp = parse_tasks_file(tasks_file, B.root)
        idx = defaultdict(list)
        for r in B.runs:
            idx[(r.method, r.seed)].append(r)
        missing, used = [], set()
        for e in exp:
            hit = [r for r in idx.get((e.get("method"), int(e.get("seed", 0))), []) if entry_matches(e, r)]
            if hit:
                used.update(id(r) for r in hit)
            else:
                missing.append(e)
        extra = [r for r in B.runs if id(r) not in used]
        if not exp:
            rep.add("D", "NA", f"the task list {os.path.basename(tasks_file)} has no line for this directory")
        elif missing:
            cell = defaultdict(list)
            for e in missing:
                tag = " ".join(f"{k}={' '.join(v) if isinstance(v, list) else v}" for k, v in e.items() if k not in ("out", "seed", "method", "threads", "g", "budget", "target_err", "checkpoint_every") or (k == "target_err" and len({x.get("target_err") for x in exp}) > 1))
                cell[(tag, e.get("method"))].append(int(e.get("seed", 0)))
            rep.add("D", "FAIL", f"{len(missing)} of {len(exp)} runs of the task list {os.path.basename(tasks_file)} (lines for this directory) have no log — incomplete cells: "
                    + "; ".join(f"[{t}] {m}: seeds {sorted(sd)}" for (t, m), sd in sorted(cell.items())[:60]) + (" …" if len(cell) > 60 else ""))
        else:
            rep.add("D", "PASS", f"all {len(exp)} runs of the task list (lines for this directory) have a log")
        if exp and extra:
            rep.add("D", "WARN", f"{len(extra)} log(s) in the directory match no line of the task list (e.g. {extra[0].rel})")
        want_thr = {e.get("threads") for e in exp if e.get("threads")}
        got_thr = Counter(str(r.threads) for r in B.runs)
        if want_thr and set(got_thr) - want_thr:
            rep.add("D", "WARN", f"the task list asks for --threads {sorted(want_thr)} but the logs record threads {dict(got_thr)}: some runs were not executed as the task list says")
    else:
        rep.add("D", "NA", "no task list given (--tasks): cells or whole methods/problems that never produced a log cannot be detected, only imbalance among what is present")
    # mixtures
    vers = Counter(json.dumps(r.L.get("versions"), sort_keys=True) for r in B.runs)
    rep.add("D", "PASS" if len(vers) == 1 else "FAIL", f"library versions: {len(vers)} distinct set(s)" + ("" if len(vers) == 1 else f" — {dict(vers)}"))
    th = Counter(r.threads for r in B.runs)
    if len(th) > 1:
        bym = defaultdict(Counter)
        for r in B.runs:
            bym[r.method][r.threads] += 1
        conf = {m: dict(c) for m, c in bym.items()}
        rep.add("D", "WARN", f"mixed thread counts {dict(th)}: trajectories are thread-count dependent, so seeds are not paired across thread counts", f"by method: {conf}")
    else:
        rep.add("D", "PASS", f"one thread count ({list(th)[0]}) for all runs")
    for m in sorted({r.method for r in B.runs}):
        across = Counter(json.dumps({k: v for k, v in r.L.get("method", {}).items()}, sort_keys=True) for r in B.runs if r.method == m)
        within = defaultdict(set)
        for r in B.runs:
            if r.method == m:
                within[r.group].add(json.dumps({k: v for k, v in r.L.get("method", {}).items()}, sort_keys=True))
        badg = {g: v for g, v in within.items() if len(v) > 1}
        if badg:  # the same method on the same task with two configurations: seeds are not replicates of one thing
            g, v = next(iter(badg.items()))
            ds = [json.loads(x) for x in v]
            diff = sorted({k for d in ds for k in d if any(d.get(k) != e.get(k) for e in ds)})
            rep.add("D", "FAIL", f"method {m}: {len(v)} different method configs in one directory on the same task ({B.glabel(g)}; differing fields: {diff})")
        elif len(across) > 1:
            ds = [json.loads(x) for x in across]
            diff = sorted({k for d in ds for k in d if any(d.get(k) != e.get(k) for e in ds)})
            rep.add("D", "WARN", f"method {m}: its configuration differs between the tasks of this directory (fields {diff}; one configuration per task) — rows of different tasks are not the same method setting")
        sch = Counter((tuple(sorted(k for k in r.L.keys() if k != "derived_from")), r.L.get("engine")) for r in B.runs if r.method == m)
        if len(sch) > 1:
            rep.add("D", "FAIL", f"method {m}: logs with {len(sch)} different schemas/engines in one directory (mixed code versions)")
    der = [r for r in B.runs if "derived_from" in r.L]
    if der:
        bym = Counter((r.method, B.glabel(r.group)) for r in der)
        rep.add("D", "WARN", f"{len(der)} log(s) carry `derived_from`: they are rescored copies of other logs, not independent runs "
                f"({'; '.join(f'{m} on {g}: {n}' for (m, g), n in sorted(bym.items()))}); they must not be counted as additional evidence, and checks that compare them with their source are vacuous")
    eng = Counter(r.L.get("engine", "(not logged)") for r in B.runs)
    sch_all = Counter(tuple(sorted(r.L.keys())) for r in B.runs if r.method != "oracle")
    if len(eng) > 1:
        bym = defaultdict(set)
        for r in B.runs:
            bym[r.L.get("engine", "(not logged)")].add(r.method)
        rep.add("D", "WARN", f"mixed engines in one directory: { {k: sorted(v) for k, v in bym.items()} }")
    elif len(sch_all) > 1:
        rep.add("D", "WARN", f"{len(sch_all)} different log schemas among non-oracle runs (possible mixed code versions)")
    cli = defaultdict(set)
    for r in B.runs:
        for k, v in (r.L.get("cli") or {}).items():
            if k not in ("method", "seed", "lam", "out", "problem", "g", "a", "pad_d", "lift_d", "threads", "budget", "overwrite"):
                cli[k].add(json.dumps(v))
    mixed = {k: sorted(v) for k, v in cli.items() if len(v) > 1}
    if mixed:
        rep.add("D", "WARN", f"run options vary within the directory: {mixed}")
    bud = Counter(r.budget for r in B.runs)
    if len(bud) > 1:
        rep.add("D", "WARN", f"mixed budgets {dict(bud)}")
    noise = defaultdict(set)
    for r in B.runs:
        noise[(r.task["problem"], r.task["g"], r.task["a"])].add(r.L.get("noise_scale_s"))
    for k, v in noise.items():
        if len(v) > 1:
            rep.add("D", "WARN", f"{'/'.join(k)}: {len(v)} different noise scales s in one directory ({sorted(v)}): regret/s is not comparable across them")
    mt = [os.path.getmtime(r.path) for r in B.runs]
    cv = Counter(r.L.get("code_version", "(not logged)") for r in B.runs)
    if "(not logged)" in cv:
        rep.add("D", "NA", f"code version (commit/hash of pmpbo) is not in {cv['(not logged)']} log(s): mixed code versions can only be inferred from schema/engine/config differences. Log files were written over {(max(mt) - min(mt)) / 60:.0f} min")
    if len(cv) > 1:
        rep.add("D", "FAIL", f"mixed code versions in one directory: {dict(cv)}")
    elif "(not logged)" not in cv:
        rep.add("D", "PASS", f"one code version for all logs: {list(cv)[0]} (written over {(max(mt) - min(mt)) / 60:.0f} min)")


# ------------------------------------------------------------------------------------ E
def _scan_nonfinite(o, path="") -> list[str]:
    out = []
    if isinstance(o, float):
        if not math.isfinite(o):
            out.append(path)
    elif isinstance(o, dict):
        for k, v in o.items():
            out += _scan_nonfinite(v, f"{path}.{k}")
    elif isinstance(o, list):
        for i, v in enumerate(o):
            out += _scan_nonfinite(v, f"{path}[{i}]")
    return out


def check_E(B: Batch, rep: Report) -> None:
    # --- NaN / inf
    nf = 0
    for r in B.runs:
        bad = _scan_nonfinite(r.L)
        if bad:
            nf += 1
            core = [p for p in bad if ".diag" not in p]
            rep.add("E", "FAIL" if core else "WARN", f"{r.rel}: {len(bad)} non-finite number(s), e.g. {bad[0]}")
    rep.add("E", "PASS" if not nf else "WARN", f"non-finite values: {nf} log(s) affected")
    # --- fit status
    rows = []
    by_m = defaultdict(list)
    for r in B.runs:
        by_m[r.method].append(r)
    has_fs = False
    for m in sorted(by_m):
        rs = [r for r in by_m[m] if "fit_status" in r.L]
        if not rs:
            continue
        has_fs = True
        nc = [sum(v for k, v in r.L["fit_status"].items() if k.startswith("not_converged")) for r in rs]
        other = Counter()
        for r in rs:
            for k, v in r.L["fit_status"].items():
                if k not in ("count", "ok") and not k.startswith("not_converged"):
                    other[k] += v
        ncomp = [r.budget for r in rs]
        share = float(np.sum(nc) / max(np.sum(ncomp), 1))
        exc = sum(r.L.get("fit_failures", 0) for r in rs)
        rows.append([m, len(rs), f"{np.mean(nc):.1f}", f"{share:.2f}", exc, dict(other) or "–"])
        if share > 0.5:
            rep.add("E", "FAIL", f"{m}: {np.mean(nc):.0f} hyperparameter fits per run end 'not converged' ({share:.2f} per human comparison) — the model fits are not at an optimum; typical of a hyperparameter pinned at a bound/prior cliff")
        elif share > 0.1:
            rep.add("E", "WARN", f"{m}: {np.mean(nc):.1f} non-converged fits per run ({share:.2f} per comparison)")
        if exc or other:
            rep.add("E", "WARN", f"{m}: fit exceptions {exc}, other fit events {dict(other)}")
    rep.table("E", "Fit status (as logged)", ["method", "runs", "non-converged fits / run", "per human comparison", "fit exceptions", "other events"], rows)
    if not has_fs:
        rep.add("E", "NA", "fit_status not logged")
    # --- hyperparameters: pile-up of logged values (bounds are not logged)
    hp = defaultdict(lambda: defaultdict(list))
    for r in B.runs:
        for c in r.cps:
            for k, v in (c.get("diag") or {}).items():
                if k in ("s2", "rho") and isinstance(v, (int, float)):
                    hp[k][r.method].append(float(v))
                if k == "ls_a" and isinstance(v, list):
                    hp[k][r.method] += [float(x) for x in v]
    if not hp:
        rep.add("E", "NA", "kernel hyperparameters (output scales, lengthscales, rho) are NOT logged in this directory: 'hyperparameter at bound' cannot be checked directly; "
                "only its symptoms (non-converged fits, amplitude slopes, λ-identical query sequences) are checked")
    else:
        prow = []
        for k in sorted(hp):
            allv = np.concatenate([np.array(v) for v in hp[k].values()])
            lo, hi = allv.min(), allv.max()
            for m, v in sorted(hp[k].items()):
                v = np.array(v)
                at_hi, at_lo = float((v >= hi * 0.99).mean()), float((v <= lo * 1.01).mean())
                prow.append([k, m, len(v), fmt(float(v.min()), 3), fmt(float(np.median(v)), 3), fmt(float(v.max()), 3), f"{100 * at_lo:.0f} %", f"{100 * at_hi:.0f} %"])
                for edge, sh, val in (("largest", at_hi, hi), ("smallest", at_lo, lo)):
                    if sh > 0.25 and len(v) >= 8:
                        rep.add("E", "WARN", f"{m}: {100 * sh:.0f} % of logged {k} values sit within 1 % of the {edge} value seen in the directory ({val:.4g}) — pile-up, probably a bound or prior edge")
        rep.table("E", "Logged hyperparameters (checkpoint diagnostics); pile-up = share within 1 % of the directory-wide min / max", ["hyperparameter", "method", "n values", "min", "median", "max", "at min", "at max"], prow)
        notlog = [n for k, n in (("s2", "output scale"), ("ls_a", "lengthscales"), ("rho", "rho")) if k not in hp]
        rep.add("E", "NA", "hyperparameter bounds/priors are not logged: pile-up at the directory-wide extreme is used as a proxy for 'at bound'"
                + (f"; NOT logged at all: {', '.join(notlog)} — 'output scale at its bound' can only be seen through its symptoms (non-converged fits, amplitude slopes, λ-identical query sequences)" if notlog else ""))
    # --- amplitude slopes and a-recovery from the logged diagnostics
    srow, shr = [], defaultdict(list)
    for group in sorted(B.groups):
        lam = json.loads(group[0])["lam"]
        for m in sorted(B.groups[group]):
            dg = [r.cps[-1].get("diag") or {} for r in B.groups[group][m].values() if r.cps]
            if not any(dg):
                continue
            mean = lambda k: float(np.nanmean([d[k] for d in dg if k in d])) if any(k in d for d in dg) else None  # noqa: E731
            vals = {k: mean(k) for k in ("slope_U", "slope_gh", "slope_a", "corr_a", "corr_U", "corr_gh")}
            srow.append([B.glabel(group), m, *(fmt(vals[k], 2) for k in vals)])
            sl = [(k, vals[k]) for k in ("slope_U", "slope_gh", "slope_a") if vals[k] is not None and vals[k] < 0.5]
            if sl:
                shr[B.glabel(group)].append(f"{m}: " + ", ".join(f"{k} = {v:.2f}" for k, v in sl))
            if lam > 0 and vals["corr_a"] is not None and vals["corr_a"] < 0.3:
                rep.add("E", "WARN", f"{B.glabel(group)}: {m} has not learned the unmeasured part: corr(â, a) = {vals['corr_a']:.2f} at the final checkpoint")
    for gl, v in shr.items():
        rep.add("E", "WARN", f"{gl}: amplitude shrinkage at the final checkpoint for {len(v)} method(s) — the fitted utility has less than half the true amplitude on the latent scale "
                "(slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task", "; ".join(v))
    rep.table("E", "Logged model diagnostics at the final checkpoint (mean over seeds; computed by pmpbo, not re-derived)", ["task", "method", "slope Û", "slope ĝĥ", "slope â", "corr â", "corr Û", "corr ĝĥ"], srow)
    if not srow:
        rep.add("E", "NA", "no model diagnostics (slopes, correlations) logged")
    # --- constant recommendations and cube corners
    crow = []
    for group in sorted(B.groups):
        ref = B.refs.get(group)
        gl = B.glabel(group)
        for m in sorted(B.groups[group]):
            rs = [r for r in B.groups[group][m].values() if r.cps]
            if not rs or m == "oracle":
                continue
            X = [np.array([c["x_rec"] for c in r.cps]) for r in rs]
            d0 = B.truth[group[0]]._active_dim() if group[0] in B.truth else X[0].shape[1]
            fin = np.array([x[-1][:d0] for x in X])
            vertex = np.all((fin == 0) | (fin == 1), 1)
            coord = float(((fin == 0) | (fin == 1)).mean())
            stuck = [int(np.argmax([np.array_equal(x[i], x[-1]) for i in range(len(x))])) for x in X]  # first checkpoint equal to the final one
            half = float(np.mean([s_ <= len(x) // 2 - 1 and all(np.array_equal(x[i], x[-1]) for i in range(s_, len(x))) for s_, x in zip(stuck, X)]))
            const = float(np.mean([len({tuple(v) for v in x}) == 1 for x in X]))
            dq = [r.ev["D"] for r in rs if "D" in r.ev]
            qv = float(np.mean(np.concatenate([np.all((d[k][:, :d0] == 0) | (d[k][:, :d0] == 1), 1) for d in dq for k in ("x1", "x2")]))) if dq else None
            ob = f"{ref['opt_coords_on_boundary']}/{d0}" if ref else "?"
            crow.append([gl, m, len(rs), f"{vertex.sum()}/{len(rs)}", f"{100 * coord:.0f} %", ob, "–" if qv is None else f"{100 * qv:.0f} %", f"{100 * half:.0f} %", f"{100 * const:.0f} %"])
            opt_vertex = bool(ref and ref["opt_coords_on_boundary"] == d0)
            if vertex.mean() >= 0.4 and not opt_vertex and len(rs) >= 3:
                rep.add("E", "WARN", f"{gl}: {m} — final recommendation is an exact cube vertex in {vertex.sum()}/{len(rs)} runs (true optimum is not a vertex: {ob} coordinates on a bound); "
                        f"its regret is then the regret of a corner (best corner: {fmt(ref['best_corner_regret']) if ref else '?'}), not evidence of learning")
            if const > 0:
                rep.add("E", "WARN", f"{gl}: {m} — recommendation never changes over the whole run in {100 * const:.0f} % of runs")
            elif half >= 0.6 and len(rs) >= 3:
                rep.add("E", "WARN", f"{gl}: {m} — recommendation frozen (bit-identical) over the second half of the run in {100 * half:.0f} % of runs")
    rep.table("E", "Recommendations: cube corners and frozen recommendations", ["task", "method", "runs", "final rec on exact vertex", "final-rec coords exactly 0/1", "x* coords on bound", "compared designs on vertex", "frozen over 2nd half", "never changes"], crow)
    # --- identical query sequences across lambda for methods that use design comparisons
    by = defaultdict(dict)
    for r in B.runs:
        pol = policy(r.method)
        if pol is None or "D" in pol or "U" in pol:
            task = {k: v for k, v in r.task.items() if k != "lam"}
            by[(json.dumps(task, sort_keys=True), r.budget, r.method)].setdefault(r.seed, {})[r.task["lam"]] = r
    any_lam = False
    for (tk, b, m), seeds in sorted(by.items()):
        same = tot = 0
        for seed, d in seeds.items():
            for l1, l2 in combinations(sorted(d), 2):
                if d[l1].threads != d[l2].threads:
                    continue
                tot += 1
                same += [qsig(q) for q in d[l1].queries] == [qsig(q) for q in d[l2].queries]
        if tot:
            any_lam = True
            if same:
                rep.add("E", "FAIL" if same == tot else "WARN", f"{m} (budget {b}): {same}/{tot} seeds ask exactly the same queries and get the same labels at different λ — "
                        "the design comparisons carried no information about a in those runs" + (" (the oracle's values should differ)" if m == "oracle" else ""))
            else:
                rep.add("E", "PASS", f"{m} (budget {b}): query sequences differ across λ in all {tot} seed pairs")
    if not any_lam:
        rep.add("E", "NA", "identical-queries-across-λ: only one λ per method in this directory")
    # --- identical trajectories across methods
    prow = []
    for group in sorted(B.groups):
        ms = B.groups[group]
        for m1, m2 in combinations(sorted(ms), 2):
            common = sorted(set(ms[m1]) & set(ms[m2]))
            if not common or "oracle" in (m1, m2):
                continue
            ident = recs = 0
            pref = []
            for sd in common:
                q1, q2 = [qsig(q) for q in ms[m1][sd].queries if q["type"] in "OD"], [qsig(q) for q in ms[m2][sd].queries if q["type"] in "OD"]
                k = next((i for i, (a, b) in enumerate(zip(q1, q2)) if a != b), min(len(q1), len(q2)))
                pref.append(k)
                ident += q1 == q2
                recs += [c["x_rec"] for c in ms[m1][sd].cps] == [c["x_rec"] for c in ms[m2][sd].cps]
            if ident or recs:
                rep.add("E", "FAIL" if ident == len(common) else "WARN", f"{B.glabel(group)}: {m1} and {m2} have identical comparison sequences in {ident}/{len(common)} seeds and identical recommendations at every checkpoint in {recs}/{len(common)} — the two settings do not differ in effect")
            if np.mean(pref) >= 1:
                prow.append([B.glabel(group), m1, m2, len(common), f"{np.mean(pref):.1f}", ident, recs])
    rep.table("E", "Methods sharing a prefix of identical comparisons (same seed); expected when they share a code path and schedule", ["task", "method 1", "method 2", "seeds", "mean identical prefix (comparisons)", "fully identical", "identical recommendations"], prow)
    rep.add("E", "INFO", "identical-trajectory test across methods done for every method pair with common seeds")
    # --- what is not logged
    L0 = B.runs[0].L
    missing = []
    for k, why in (("code_version", "commit / content hash of pmpbo"), ("outcome_ranges", "normalisation ranges lo/hi used by the run"), ("x_opt", "the cached optimiser, not only u_opt"),
                   ("hyperparameters", "kernel hyperparameters after every fit, with their bounds/priors"), ("fit_log", "per-fit convergence flag, iterations, gradient norm"),
                   ("env", "OMP/MKL thread env, hostname, device")):
        if k not in L0:
            missing.append(f"`{k}` ({why})")
    rep.add("E", "NA", "fields absent from the logs that would make model-health checks direct: " + "; ".join(missing))


# ------------------------------------------------------------------------------------ G
def _mse(v) -> tuple[float, float]:
    v = np.asarray(v, float)
    return float(v.mean()), (float(v.std(ddof=1) / math.sqrt(len(v))) if len(v) > 1 else float("nan"))


def check_G(B: Batch, rep: Report, csv_path: str | None, focus: list[str] | None = None) -> dict:
    """Independent mean ± SE per (task, method) and paired differences on common seeds. Never pooled across tasks.
    Regrets are the audit's own (audit optimum − audit U at the logged recommendation)."""
    out, lines = {}, ["task,budget,kind,method_a,method_b,n_human,n_seeds,seeds,mean,se,mean_over_s,median,n_a_better"]
    for group in sorted(B.groups):
        gl, ms = B.glabel(group), B.groups[group]
        s = B.truth[group[0]].stats()["s"] if group[0] in B.truth else float("nan")
        budget = group[1]
        marks = sorted({budget // 3, 2 * budget // 3, budget})
        reg = {}
        for m, rs in ms.items():
            reg[m] = {}
            for sd, r in rs.items():
                rg = r.ev.get("regret")
                if rg is None:
                    continue
                reg[m][sd] = {c["n_human"]: float(v) for c, v in zip(r.cps, rg)}
        rows = []
        for m in sorted(reg):
            seeds = sorted(reg[m])
            if not seeds:
                continue
            cells = []
            for n in marks:
                v = [reg[m][sd][n] for sd in seeds if n in reg[m][sd]]
                if v:
                    mu, se = _mse(v)
                    cells.append(f"{mu:.4f} ± {se:.4f}" + (f" (n={len(v)})" if len(v) != len(seeds) else ""))
                    lines.append(f"\"{gl}\",{budget},mean,{m},,{n},{len(v)},\"{' '.join(map(str, seeds))}\",{mu:.8g},{se:.8g},{mu / s:.6g},{np.median(v):.8g},")
                else:
                    cells.append("–")
            fin = [reg[m][sd][budget] for sd in seeds if budget in reg[m][sd]]
            mu, se = _mse(fin) if fin else (float("nan"), float("nan"))
            out[(group, m)] = {"n": len(fin), "mean": mu, "se": se, "seeds": seeds}
            rows.append([m, len(seeds), ",".join(map(str, seeds)), *cells, f"{mu / s:.2f}", fmt(float(np.median(fin))) if fin else "–"])
        rep.table("G", f"{gl} — regret (mean ± SE over seeds), s = {s:.5f}", ["method", "n", "seeds", *(f"@{n}" for n in marks[:-1]), f"final @{budget}", "final / s", "median final"], rows)
        prow = []
        for a, b in combinations(sorted(reg), 2):
            common = sorted(sd for sd in set(reg[a]) & set(reg[b]) if budget in reg[a][sd] and budget in reg[b][sd])
            if len(common) < 2:
                continue
            d = np.array([reg[a][sd][budget] - reg[b][sd][budget] for sd in common])
            mu, se = _mse(d)
            lines.append(f"\"{gl}\",{budget},paired,{a},{b},{budget},{len(common)},\"{' '.join(map(str, common))}\",{mu:.8g},{se:.8g},{mu / s:.6g},{np.median(d):.8g},{int((d < -1e-6).sum())}")
            out[(group, a, b)] = {"n": len(common), "mean": mu, "se": se}
            if focus is None or a in focus or b in focus:
                nun = len(set(reg[a]) | set(reg[b]))
                prow.append([f"{a} − {b}", f"{len(common)}" + (f" of {nun}" if nun != len(common) else ""), f"{mu:+.4f} ± {se:.4f}", f"{mu / s:+.2f}", f"{(d < -1e-6).sum()}/{len(common)}"])
        if len(prow) <= 60:
            rep.table("G", f"{gl} — paired differences in final regret on the common seeds (negative: first is better)", ["pair", "common seeds", "mean diff ± SE", "diff / s", "first better"], prow)
        else:
            rep.add("G", "INFO", f"{gl}: {len(prow)} method pairs — paired differences written to the CSV only")
    by_lam = defaultdict(list)
    for group in B.groups:
        by_lam[json.loads(group[0])["lam"]].append(B.glabel(group))
    for lam, gs in sorted(by_lam.items()):
        if len(gs) > 1:
            rep.add("G", "WARN", f"{len(gs)} different tasks in this directory share λ = {lam:g} ({'; '.join(sorted(gs))}): a summary or figure keyed by (λ, method) "
                    "would overwrite or pool runs of different tasks — check the project's summary with --diff-summary")
    if csv_path:
        with open(csv_path, "w") as f:
            f.write("\n".join(lines) + "\n")
        rep.add("G", "INFO", f"statistics written to {csv_path} (one row per task × method × checkpoint, and per method pair)")
    rep.add("G", "PASS", f"independent statistics computed per task for {len(B.groups)} task(s); nothing is pooled across tasks; paired differences use the seed intersection")
    return out


def diff_summary(B: Batch, rep: Report, stats: dict, summary_path: str) -> None:
    """Compare a Markdown summary printed by the project's summarize script with the audit's statistics.

    A summary row is attributed to a task through its section header: λ, and when the header has them, u_opt
    and the dimension tag ("native d=4" / "padded d=20" / "lifted d=10")."""
    lam, col, rows, hdr = None, None, [], {}
    with open(summary_path) as f:
        for line in f:
            mm = re.search(r"λ\s*=\s*([0-9.eE+-]+)", line)
            if line.startswith("#") and mm:
                lam, col = float(mm.group(1).rstrip(".,")), None
                mu_ = re.search(r"u_opt\s*=\s*(-?[0-9.]+)", line)
                md_ = re.search(r"(native|padded|lifted)\s+d\s*=\s*(\d+)", line)
                hdr = {"u_opt": float(mu_.group(1).rstrip(".")) if mu_ else None, "dim": (md_.group(1), int(md_.group(2))) if md_ else None}
                continue
            if not line.startswith("|") or lam is None:
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if cells and cells[0].lower() in ("method",):
                col = next((i for i, c in enumerate(cells) if "final" in c.lower() and "/" not in c), None)
                continue
            if col is None or set(cells[0]) <= set("- "):
                continue
            mv = re.match(r"\s*(-?[0-9.]+)\s*±\s*([0-9.]+|nan)", cells[col]) if col < len(cells) else None
            ns = re.match(r"\s*(\d+)", cells[1]) if len(cells) > 1 else None
            if mv and ns:
                rows.append((lam, cells[0], int(ns.group(1)), float(mv.group(1)), float(mv.group(2)), cells[col], dict(hdr)))
    if not rows:
        rep.add("G", "NA", f"no table rows recognised in {summary_path}")
        return

    def header_ok(g, h) -> bool:
        task = json.loads(g[0])
        if h.get("u_opt") is not None:
            logged = {round(r.L["u_opt"], 5) for rs in B.groups[g].values() for r in rs.values()}
            if round(h["u_opt"], 5) not in logged:
                return False
        if h.get("dim") is not None:
            kind, d = h["dim"]
            if kind == "padded" and task.get("pad_d") != d:
                return False
            if kind == "lifted" and task.get("lift_d") != d:
                return False
            if kind == "native" and (task.get("pad_d") or task.get("lift_d")):
                return False
        return True

    nbad = namb = 0
    for lam, m, n, mu, se, txt, h in rows:
        same_lam = [(g, stats[(g, m)]) for g in B.groups if json.loads(g[0])["lam"] == lam and (g, m) in stats]
        cands = [(g, st) for g, st in same_lam if header_ok(g, h)]
        if not cands:
            rep.add("G", "FAIL", f"summary row '{m}' at λ = {lam:g} ({txt}) has no counterpart in the logs" + (f" under its header (u_opt {h.get('u_opt')}, {h.get('dim')}); {len(same_lam)} task(s) share λ" if same_lam else ""))
            nbad += 1
            continue
        match = [(g, st) for g, st in cands if st["n"] == n and abs(st["mean"] - mu) <= 6e-5 and (math.isnan(se) or abs(st["se"] - se) <= 6e-5)]
        desc = "; ".join(f"{B.glabel(g)}: n={st['n']}, {st['mean']:.4f} ± {st['se']:.4f}" for g, st in cands)
        if not match:
            nbad += 1
            rep.add("G", "FAIL", f"summary row '{m}' at λ = {lam:g}: summary says n = {n}, {txt}; the audit gets {desc}"
                    + (f" — {len(cands)} different tasks fit this header and the row matches none of them: the summary mixes tasks in one row" if len(cands) > 1 else ""))
        elif len(cands) > 1:
            namb += 1
    if namb:
        rep.add("G", "WARN", f"{namb} summary row(s) reproduce one task but their section header (λ, u_opt, dimension) fits several tasks of the directory: the summary does not say which task a row belongs to")
    rep.add("G", "PASS" if not nbad else "FAIL", f"diff against {os.path.basename(summary_path)}: {len(rows) - nbad}/{len(rows)} rows reproduced (n, mean and SE of final regret)")
