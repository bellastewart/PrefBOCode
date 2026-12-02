"""Checks F (determinism reruns) and H (metamorphic tests): they execute the experiment code.

The code directory is never executed in place: it is copied to a snapshot first (the code may be
under active modification, and running it can write caches). The snapshot's content hash is reported.
"""
from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
from collections import defaultdict

import numpy as np
import torch
from scipy import stats as sps

import truth as T
from checks import Report, fmt, qsig

HERE = os.path.dirname(os.path.abspath(__file__))
MAX_PROCS = 4  # runner processes at a time (one thread each); set by audit.py --max-procs
RUNNER = os.path.join(HERE, "_meta_runner.py")


def snapshot(code_dir: str, work: str) -> tuple[str, str]:
    """Copy <code_dir>/pmpbo to <work>/snap_<hash>/pmpbo; returns (snapshot dir, content hash)."""
    src = os.path.join(code_dir, "pmpbo")
    h = hashlib.sha1()
    files = []
    for root, dirs, fs in os.walk(src):
        dirs[:] = sorted(d for d in dirs if d not in ("__pycache__", "tests"))
        for f in sorted(fs):
            if f.endswith((".py", ".json")):
                files.append(os.path.join(root, f))
    tmp = os.path.join(work, f"snap_tmp_{os.getpid()}")
    shutil.rmtree(tmp, ignore_errors=True)
    for f in files:
        dst = os.path.join(tmp, "pmpbo", os.path.relpath(f, src))
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copyfile(f, dst)
    for root, _, fs in os.walk(tmp):
        for f in sorted(fs):
            if f.endswith(".py"):
                h.update(os.path.relpath(os.path.join(root, f), tmp).encode())
                with open(os.path.join(root, f), "rb") as fh:
                    h.update(fh.read())
    hx = h.hexdigest()[:12]
    final = os.path.join(work, f"snap_{hx}")
    if os.path.exists(final):
        shutil.rmtree(tmp)
    else:
        os.replace(tmp, final)
    return final, hx


def _launch(snap: str, spec: dict, work: str, tag: str) -> tuple[subprocess.Popen, str]:
    spec = dict(spec)
    spec["result"] = os.path.join(work, f"{tag}.result.json")
    if os.path.exists(spec["result"]):  # never read a stale result of an earlier invocation
        os.remove(spec["result"])
    sp = os.path.join(work, f"{tag}.spec.json")
    with open(sp, "w") as f:
        json.dump(spec, f)
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", OMP_NUM_THREADS=str(spec.get("threads", 1)), MKL_NUM_THREADS=str(spec.get("threads", 1)))
    env.pop("PYTHONPATH", None)
    log = open(os.path.join(work, f"{tag}.log"), "w")
    return subprocess.Popen([sys.executable, RUNNER, sp], cwd=snap, env=env, stdout=log, stderr=subprocess.STDOUT), spec["result"]


def _run_pool(snap: str, specs: list[tuple[str, dict]], work: str, max_threads: int | None = None) -> dict:
    """Run runner processes with at most max_threads threads in total. Returns tag -> result (or error)."""
    max_threads = max_threads or MAX_PROCS
    pending, running, out = list(specs), [], {}
    while pending or running:
        used = sum(r[3] for r in running)
        while pending and used + pending[0][1].get("threads", 1) <= max_threads:
            tag, spec = pending.pop(0)
            p, res = _launch(snap, spec, work, tag)
            running.append((tag, p, res, spec.get("threads", 1)))
            used += spec.get("threads", 1)
        time.sleep(0.5)
        for r in list(running):
            if r[1].poll() is not None:
                running.remove(r)
                try:
                    with open(r[2]) as f:
                        out[r[0]] = json.load(f)
                except Exception:  # noqa: BLE001
                    with open(os.path.join(work, f"{r[0]}.log")) as f:
                        out[r[0]] = {"error": f"runner exited with code {r[1].returncode}", "log": f.read()[-1500:]}
    return out


def probe(code_dir: str, tasks: dict, work: str, seed: int) -> tuple[dict, str]:
    """Ask a snapshot of the code for its own U, h, a, s, c_a, lift matrix and cached optimum of every task."""
    snap, hx = snapshot(code_dir, work)
    tag = f"probe_{hx}_{os.getpid()}"
    res = _run_pool(snap, [(tag, {"mode": "probe", "threads": 1, "seed": seed, "tasks": tasks})], work, max_threads=MAX_PROCS)[tag]
    return res, hx


# ------------------------------------------------------------------------------------ F
def check_F(B, rep: Report, code_dir: str, k: int, rng: np.random.Generator, work: str, max_seconds: float = 240.0, fastest: bool = False) -> None:
    snap, hx = snapshot(code_dir, work)
    elig = [r for r in B.runs if "cli" in r.L and "derived_from" not in r.L and (r.threads or 1) <= MAX_PROCS and r.L.get("timing", {}).get("total", 1e9) <= max_seconds]
    if not elig and not fastest:
        rep.add("F", "NA", f"no log is eligible for a rerun (needs the 'cli' block, threads ≤ 4, logged wall time ≤ {max_seconds:g} s)")
        return
    if fastest:  # not a random sample: the k shortest runs of the directory (for directories where every run is long)
        elig = [r for r in B.runs if "cli" in r.L and "derived_from" not in r.L and (r.threads or 1) <= MAX_PROCS]
        pick = sorted(elig, key=lambda r: r.L.get("timing", {}).get("total", 1e9))[:k]
        rep.add("F", "INFO", f"rerun sample = the {len(pick)} shortest runs of the directory (--rerun-fastest), not a random sample: " + ", ".join(sorted({r.method for r in pick})))
    else:
        pick = [elig[i] for i in rng.choice(len(elig), size=min(k, len(elig)), replace=False)]
    out = os.path.join(work, f"rerun_{hx}_{os.getpid()}")
    os.makedirs(out, exist_ok=True)
    specs = [(f"rerun{i}_{os.getpid()}", {"mode": "rerun", "threads": int(r.threads or 1), "out": os.path.join(out, str(i)), "jobs": [{"id": r.rel, "cli": r.L["cli"]}]}) for i, r in enumerate(pick)]
    res = _run_pool(snap, specs, work)
    nok, drift = 0, set()
    for i, r in enumerate(pick):
        rr = res.get(f"rerun{i}_{os.getpid()}")
        item = rr[0] if isinstance(rr, list) and rr else rr
        if not item or "error" in item:
            rep.add("F", "FAIL", f"rerun of {r.rel} with code {hx} crashed: {(item or {}).get('error', 'no result')}", (item or {}).get("traceback", (item or {}).get("log", ""))[-600:])
            continue
        with open(item["path"]) as f:
            N = json.load(f)
        note = ""
        if N.get("task") != r.L.get("task") or N.get("method") != r.L.get("method"):
            lt, lm = r.task, r.L.get("method", {})
            dk = sorted(k_ for k_ in set(N.get("task", {})) | set(lt) if N.get("task", {}).get(k_) != lt.get(k_))
            dm = sorted(k_ for k_ in set(N.get("method", {})) | set(lm) if N.get("method", {}).get(k_) != lm.get(k_))
            added_only = all(k_ not in lt for k_ in dk) and all(k_ not in lm for k_ in dm)
            if not added_only:
                rep.add("F", "FAIL", f"rerun of {r.rel}: the code in --code-dir ({hx}) builds a different configuration from the logged command line (task fields {dk}, method fields {dm}) — the log was not produced by this code version")
                continue
            note = f" [the code has config fields the log does not: task {dk}, method {dm} — the log predates this code version]"
            drift.add((tuple(dk), tuple(dm)))
        q_old, q_new = [qsig(q) for q in r.queries], [qsig(q) for q in N["queries"]]
        reg_old, reg_new = [c["regret"] for c in r.cps], [c["regret"] for c in N["checkpoints"]]
        if q_old == q_new and reg_old == reg_new:
            nok += 1
            rep.add("F", "PASS", f"rerun of {r.rel}: {len(q_old)} queries and {len(reg_old)} checkpoint regrets bit-identical (threads {r.threads})" + note)
        else:
            j = next((j for j, (a, b) in enumerate(zip(q_old, q_new)) if a != b), min(len(q_old), len(q_new)))
            rep.add("F", "FAIL", f"rerun of {r.rel} is NOT identical: first differing query at index {j} of {len(q_old)}; final regret logged {reg_old[-1]:.6g}, rerun {reg_new[-1]:.6g} "
                    f"(code {hx}, threads {r.threads}): nondeterminism, or the log was produced by a different code version" + note)
    if drift:
        rep.add("F", "WARN", f"the code in --code-dir has configuration fields that the logs lack ({sorted(drift)}): the logs were written by an earlier code version; "
                "the reruns say whether the current code still reproduces them")
    rep.add("F", "INFO", f"determinism: {nok}/{len(pick)} {"shortest" if fastest else "randomly chosen"} logs reproduced bit-identically with a snapshot of {code_dir} (content hash {hx}); candidates: {len(elig)} of {len(B.runs)} logs")


# ------------------------------------------------------------------------------------ H
V1_METHODS = ["bope", "pbo_eubo", "ours_two_phase", "separate_sum", "sim_design_composite", "ours_joint"]
V2_METHODS = ["ours_v2", "sim_design_composite_v2", "pbo_v2", "ours_v2_offset"]
EXACT = {"const_g": 1.0, "const_a": 1.0, "lam0_a": 0.0, "swap": 1.0}  # transform -> lambda; trajectories must be identical
STAT = {"perm": 1.0, "flip_y": 1.0}  # transform -> lambda; results must be statistically unchanged


def _canon(L: dict) -> list:
    """Order-free form of a query sequence: (type, winner, loser)."""
    out = []
    for q in L["queries"]:
        if q["type"] in ("S", "U"):
            out.append((q["type"], tuple(q["x"])))
        else:
            a, b = (q["x1"], q["x2"]) if q["type"] == "D" else (q["y1"], q["y2"])
            w, l = (a, b) if q["label"] == 1 else (b, a)
            out.append((q["type"], tuple(w), tuple(l)))
    return out


def _first_div(a: list, b: list) -> tuple[int, float]:
    for i, (p, q) in enumerate(zip(a, b)):
        if p != q:
            try:
                d = max(abs(u - v) for x, y in zip(p[1:], q[1:]) for u, v in zip(x, y)) if p[0] == q[0] else float("inf")
            except TypeError:
                d = float("inf")
            return i, d
    return min(len(a), len(b)), 0.0


def check_H(rep: Report, code_dir: str, work: str, rng: np.random.Generator, methods: list[str] | None = None, budget: int = 16,
            n_stat: int = 5, n_exact: int = 2, problem: str = "RE37", ranges_all: dict | None = None) -> None:
    snap, hx = snapshot(code_dir, work)
    out = os.path.join(work, f"meta_{hx}_b{budget}")
    os.makedirs(out, exist_ok=True)
    # ---- direct, exact properties of the task and the simulated human
    res = _run_pool(snap, [("direct", {"mode": "direct", "threads": 1, "seed": int(rng.integers(1 << 30)), "problem": problem})], out)["direct"]
    if "error" in res:
        rep.add("H", "FAIL", f"direct task tests crashed in {code_dir} ({hx}): {res['error']}", res.get("log", ""))
        return
    registry = res["registry"]
    if ranges_all is None:
        ranges_all = T.load_ranges(os.path.join(snap, "pmpbo", "data", "outcome_ranges.json"))
    for lam in (0.0, 1.0):
        k = f"lam{lam:g}"
        t = T.Truth(res[f"task_{k}"], ranges_all[problem])
        X = torch.tensor(res[f"probe_x_{k}"])
        with torch.no_grad():
            du = float((t.U(X) - torch.tensor(res[f"probe_U_{k}"])).abs().max())
            dh = float((t.h(X) - torch.tensor(res[f"probe_h_{k}"])).abs().max())
        rep.add("H", "PASS" if max(du, dh) < 1e-9 else "FAIL", f"code {hx}, {problem} λ={lam:g}: the code's Task.U / Task.h equal the audit's independent U / h at 64 random designs (max diff {du:.1e} / {dh:.1e})")
        ds, dc = abs(res[f"s_{k}"] - t.stats()["s"]) / t.stats()["s"], abs(res[f"c_a_{k}"] - t.stats()["c_a"])
        rep.add("H", "PASS" if ds < 1e-7 and dc < 1e-9 else "FAIL", f"code {hx}, λ={lam:g}: noise scale s and λ-scaling c_a equal the audit's recomputation (rel. diff s {ds:.1e}, c_a {dc:.1e})")
        dopt = t.optimum()["u"] - res[f"u_opt_{k}"]
        rep.add("H", "PASS" if abs(dopt) < 1e-4 * t.stats()["s"] else "FAIL", f"code {hx}, λ={lam:g}: cached optimum vs audit optimum: {dopt:+.2e}")
        pu, po = res[f"pad_U_maxdiff_{k}"], res[f"pad_uopt_diff_{k}"]
        rep.add("H", "PASS" if pu < 1e-12 and abs(po) < 1e-4 * t.stats()["s"] else "FAIL", f"padding invariance, λ={lam:g}: U unchanged by 3 inactive variables (max diff {pu:.1e}); optimum of the padded task − native = {po:+.2e}")
        hm = res[f"human_{k}"]
        lab, lba, d = np.array(hm["l_ab"]), np.array(hm["l_ba"]), np.array(hm["delta_over_s"])
        p = 1 / (1 + np.exp(-np.clip(d, -700, 700)))
        var = np.sum(p * (1 - p))
        z1 = (lab.sum() - p.sum()) / np.sqrt(var) if var > 0 else 0.0
        z2 = ((1 - lba).sum() - p.sum()) / np.sqrt(var) if var > 0 else 0.0
        same = float((lab == 1 - lba).mean())  # share of pairs with the same winner in both orders (reported only)
        ok = abs(z1) < 4 and abs(z2) < 4 and np.corrcoef(lab, d > 0)[0, 1] > 0 and np.corrcoef(1 - lba, d > 0)[0, 1] > 0
        rep.add("H", "PASS" if ok else "FAIL", f"human order symmetry, λ={lam:g}: P(first | a,b) and 1 − P(first | b,a) both match sigmoid(gap/s) (z = {z1:+.2f}, {z2:+.2f}; 256 random pairs; same winner in {100 * same:.0f} % of pairs)")
    rep.add("H", "PASS" if res["lam0_labels_changed_by_a"] == 0 else "FAIL", f"λ = 0: replacing a by garbage changes {res['lam0_labels_changed_by_a']}/300 design-comparison labels (same human seed)")
    rep.add("H", "PASS" if res["outcome_labels_changed_by_a"] == 0 else "FAIL", f"λ = 1: replacing a by garbage changes {res['outcome_labels_changed_by_a']}/300 outcome-comparison labels (same human seed)")
    # ---- method-level transforms
    if methods is None:
        methods = [m for m in V1_METHODS + V2_METHODS if m in registry]
    methods = [m for m in methods if m in registry]
    task = {"problem": problem}
    mcfg = {"checkpoint_every": 4, "diagnostics": False}
    plan = defaultdict(list)  # (transform, method) -> seeds
    for m in methods:
        plan[("base", m)] = list(range(n_stat))
        plan[("lam0", m)] = list(range(n_exact))
        for tr in STAT:
            plan[(tr, m)] = list(range(n_stat))
        for tr in EXACT:
            plan[(tr, m)] = list(range(n_exact))

    def specs_for(pl):
        sp = []
        for (tr, m), seeds in pl.items():
            lam = 0.0 if tr in ("lam0", "lam0_a") else 1.0
            jobs = [{"id": f"{tr}__{m}__s{sd}", "method": m, "task": {**task, "lam": lam}, "budget": budget, "seed": sd, "mcfg": mcfg} for sd in seeds]
            sp.append((f"{tr}__{m}", {"mode": "meta", "threads": 1, "transform": tr, "out": out, "jobs": jobs}))
        return sp

    def run_specs(pl):
        """Run what is missing; jobs whose log already exists in the work directory are reused."""
        todo, done = [], {}
        for tag, spec in specs_for(pl):
            paths = [os.path.join(out, j["id"] + ".json") for j in spec["jobs"]]
            if all(os.path.exists(p) for p in paths):
                done[tag] = [{"id": j["id"], "path": p} for j, p in zip(spec["jobs"], paths)]
            else:
                todo.append((tag, spec))
        done.update(_run_pool(snap, todo, out))
        return done

    results = run_specs(plan)
    logs, errors = {}, []
    for tag, rr in results.items():
        if isinstance(rr, dict):
            errors.append((tag, rr.get("error", "?"), rr.get("log", "")))
            continue
        for item in rr:
            if "error" in item:
                errors.append((item["id"], item["error"], item.get("traceback", "")))
            else:
                with open(item["path"]) as f:
                    logs[item["id"]] = json.load(f)
    for tag, e, tb in errors[:12]:
        rep.add("H", "FAIL", f"metamorphic run {tag} crashed: {e}", tb[-500:])

    def own_regret(L: dict, tr: str) -> np.ndarray:
        t = T.Truth(L["task"], ranges_all[problem])
        X = torch.tensor([c["x_rec"] for c in L["checkpoints"]], dtype=torch.double)
        if tr == "perm":
            perm = torch.randperm(t.d0, generator=torch.Generator().manual_seed(4242))
            if bool((perm == torch.arange(t.d0)).all()):
                perm = perm.roll(1)
            X = torch.cat([X[..., : t.d0][..., perm], X[..., t.d0:]], -1)
        with torch.no_grad():
            return t.optimum()["u"] - t.U(X).numpy()

    # second pass for exact transforms that were not exact: add seeds for a statistical comparison
    verdict, extra = {}, defaultdict(list)
    for m in methods:
        for tr in EXACT:
            base = "lam0" if tr == "lam0_a" else "base"
            ex, div = 0, []
            for sd in range(n_exact):
                a, b = logs.get(f"{base}__{m}__s{sd}"), logs.get(f"{tr}__{m}__s{sd}")
                if a is None or b is None:
                    continue
                ca, cb = _canon(a), _canon(b)
                ra, rb = [c["x_rec"] for c in a["checkpoints"]], [c["x_rec"] for c in b["checkpoints"]]
                if ca == cb and ra == rb:
                    ex += 1
                else:
                    div.append((sd, *_first_div(ca, cb), len(ca)))
            verdict[(tr, m)] = {"exact": ex, "n": n_exact, "div": div}
            if ex < n_exact:
                extra[(tr, m)] = list(range(n_exact, n_stat))
                if base == "lam0":
                    extra[("lam0", m)] = list(range(n_exact, n_stat))
    if extra:
        results = run_specs(extra)
        for tag, rr in results.items():
            for item in rr if isinstance(rr, list) else []:
                if "error" not in item:
                    with open(item["path"]) as f:
                        logs[item["id"]] = json.load(f)
                else:
                    rep.add("H", "FAIL", f"metamorphic run {item['id']} crashed: {item['error']}")
    rows, status = [], defaultdict(dict)
    for m in methods:
        for tr in list(EXACT) + list(STAT):
            base = "lam0" if tr == "lam0_a" else "base"
            v = verdict.get((tr, m))
            if v is not None and v["exact"] == v["n"] and v["n"] > 0:
                status[tr][m] = "EXACT"
                rows.append([tr, m, "identical trajectories", f"{v['exact']}/{v['n']} seeds", "–", "–", "EXACT"])
                continue
            seeds = [sd for sd in range(n_stat) if f"{base}__{m}__s{sd}" in logs and f"{tr}__{m}__s{sd}" in logs]
            if len(seeds) < 2:
                status[tr][m] = "NO DATA"
                rows.append([tr, m, "–", "–", "–", "–", "NO DATA"])
                continue
            ra = np.array([own_regret(logs[f"{base}__{m}__s{sd}"], "base") for sd in seeds])
            rb = np.array([own_regret(logs[f"{tr}__{m}__s{sd}"], tr) for sd in seeds])
            fa, fb = ra[:, -1], rb[:, -1]
            aa, ab = ra.mean(1), rb.mean(1)
            p_fin = sps.mannwhitneyu(fa, fb, alternative="two-sided").pvalue if not np.array_equal(np.sort(fa), np.sort(fb)) else 1.0
            p_auc = sps.mannwhitneyu(aa, ab, alternative="two-sided").pvalue if not np.array_equal(np.sort(aa), np.sort(ab)) else 1.0
            pmin = min(p_fin, p_auc)
            st = "DIFFERENT" if pmin < 0.01 else ("borderline" if pmin < 0.05 else "stat. unchanged")
            how = "trajectories differ" if v is None else f"exact in {v['exact']}/{v['n']}; first divergence at query {v['div'][0][1]} of {v['div'][0][3]} (max coord diff {v['div'][0][2]:.1e})" if v["div"] else "–"
            status[tr][m] = st if v is None else f"NOT EXACT, {st}"
            rows.append([tr, m, how, f"{len(seeds)} seeds", f"{fmt(fa.mean())} vs {fmt(fb.mean())}", f"final p = {p_fin:.3f}, mean-over-run p = {p_auc:.3f}", status[tr][m]])
    rep.table("H", f"Metamorphic tests, code {hx} ({code_dir}), {problem}, budget {budget}, own-truth regrets. Exact transforms must give bit-identical trajectories "
              "(compared as (winner, loser) sequences and recommendations); statistical ones are compared by Mann-Whitney over seeds (low power at this size)",
              ["transform", "method", "trajectory", "n", "mean final regret base vs transformed", "test", "verdict"], rows)
    for tr in list(EXACT) + list(STAT):
        st = status[tr]
        if not st:
            continue
        exact_ms = [m for m, s_ in st.items() if s_ == "EXACT"]
        bad = [m for m, s_ in st.items() if "DIFFERENT" in s_]
        notex = [m for m, s_ in st.items() if s_.startswith("NOT EXACT")]
        if bad:
            rep.add("H", "FAIL", f"transform '{tr}': results change for {bad} (passes for {[m for m in st if m not in bad]})")
        if tr in EXACT and notex:
            border = [m for m in notex if "borderline" in st[m]]
            lvl = "WARN" if border else "INFO"
            rep.add("H", lvl if not bad else "FAIL", f"transform '{tr}': trajectories are not bit-identical for {notex}" + (f" while they are for {exact_ms} — these methods fail an invariance the others pass exactly" if exact_ms else " (for no method: expected if the transform only holds up to floating point)")
                    + ". The first divergence is listed in the table (a coordinate difference near 1e-11 is floating-point order dependence that the optimisers then amplify; "
                    "the results are then compared statistically): " + ", ".join(f"{m}: {st[m]}" for m in notex))
        border_s = [m for m, s_ in st.items() if s_ == "borderline"]
        if border_s:
            rep.add("H", "WARN", f"transform '{tr}': borderline difference for {border_s} (0.01 ≤ p < 0.05 with {n_stat} seeds; rerun with more --meta-seeds before reading anything into it)")
        if not bad and not border_s and not (tr in EXACT and notex):
            rep.add("H", "PASS", f"transform '{tr}': invariant for all {len(st)} methods ({'exact' if tr in EXACT else 'statistically; n = ' + str(n_stat) + ' seeds, low power'})")
    rep.add("H", "INFO", "transforms: perm = relabel design coordinates; flip_y = outcomes shown as 1 − y with g mirrored; const_g / const_a = constant added to g / a; "
            "lam0_a = a replaced by garbage at λ = 0; swap = both items of every model-chosen comparison presented in the opposite order with a consistent human; padding and human symmetry are tested directly on the task")
