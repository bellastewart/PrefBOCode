#!/usr/bin/env python
"""Independent analysis of the BOPE / truss block (pre-registration notes/33 section 4).

Reads the result JSONs directly (no summarize_v2 / compact_tables / cost_table). Writes every number to stdout and
per-run / per-cell CSVs next to this script (analysis/bopeprobs_out/).

Run (login node, light):
  source /pscratch/sd/i/istewart/envs/prefbo/bin/activate
  export BOCODE_CACHE_DIR=/pscratch/sd/i/istewart/envs/prefbo/bocode_cache
  python analysis/analyse_bopeprobs.py PKGDIR > analysis/bopeprobs_out/analysis.out

PKGDIR = a COPY of code_snapshots/v5_bopeprobs (directory containing pmpbo/). A copy is used so that the task-side
caches of the frozen snapshot can never be written by this script. The task code is only used to evaluate U, g(h)
and a at logged designs (rescoring, BOPE's best-evaluated metric, an optimum polish check).
"""
import csv
import glob
import itertools
import json
import math
import os
import shlex
import sys
from collections import Counter, defaultdict

import numpy as np

ROOT = "/global/u2/i/istewart/prefBO"
TASKDIR = f"{ROOT}/results_v5/tasks_bopeprobs"
RUNS = "/pscratch/sd/i/istewart/prefbo_runs"
OUT = f"{ROOT}/analysis/bopeprobs_out"
SCREEN = f"{ROOT}/screening_bopeprobs"
NEG_TOL = 0.01  # s; the registered tolerance for "cached optimum beaten"

PKG = sys.argv[1] if len(sys.argv) > 1 else None


# ------------------------------------------------------------------ statistics
def signrank_exact(x, alternative="greater"):
    """Exact one-sided Wilcoxon signed-rank p (zeros dropped, average ranks for ties, full 2^n enumeration)."""
    x = np.asarray([v for v in x if abs(v) > 1e-12], dtype=float)
    n = len(x)
    if n == 0:
        return 1.0
    a = np.abs(x)
    order = a.argsort()
    ranks = np.empty(n)
    sa = a[order]
    i = 0
    while i < n:
        j = i
        while j + 1 < n and sa[j + 1] == sa[i]:
            j += 1
        ranks[order[i:j + 1]] = (i + j) / 2 + 1
        i = j + 1
    w_obs = ranks[x > 0].sum()
    tot = 0
    cnt = 0
    for signs in itertools.product([0, 1], repeat=n):
        w = sum(r for r, s in zip(ranks, signs) if s)
        tot += 1
        if alternative == "greater":
            cnt += w >= w_obs - 1e-9
        else:
            cnt += w <= w_obs + 1e-9
    return cnt / tot


def holm(ps):
    m = len(ps)
    idx = sorted(range(m), key=lambda i: ps[i])
    adj = [0.0] * m
    run = 0.0
    for k, i in enumerate(idx):
        run = max(run, min(1.0, (m - k) * ps[i]))
        adj[i] = run
    return adj


def mse(v):
    v = np.asarray(v, dtype=float)
    return v.mean(), (v.std(ddof=1) / math.sqrt(len(v)) if len(v) > 1 else float("nan"))


T975_9 = 2.262157  # t_{0.975, 9}


def fmt(v):
    m, se = mse(v)
    return f"{m:+.2f} ± {se:.2f}"


def fmtp(v):
    m, se = mse(v)
    return f"{m:.2f} ± {se:.2f}"


def ci(v):
    m, se = mse(v)
    return f"[{m - T975_9 * se:+.2f}, {m + T975_9 * se:+.2f}]"


def wins(v, tol=1e-9):
    v = np.asarray(v)
    return f"{int((v > tol).sum())}/{int((v < -tol).sum())}/{int((abs(v) <= tol).sum())}"


# ------------------------------------------------------------------ 1. reconciliation
def parse_line(line):
    t = shlex.split(line)
    d, i = {}, 0
    while i < len(t):
        k = t[i][2:].replace("-", "_")
        vals = []
        i += 1
        while i < len(t) and not t[i].startswith("--"):
            vals.append(t[i])
            i += 1
        d[k] = vals if k == "a_coords" else (vals[0] if vals else True)
    return d


def norm_key(problem, g, a, a_coords, lam, method, seed, budget, out):
    ac = tuple(int(c) for c in a_coords) if a != "none" else ()
    return (os.path.basename(out.rstrip("/")), problem, g, a, ac, round(float(lam), 6), method, int(seed), int(budget))


def main():
    os.makedirs(OUT, exist_ok=True)
    tasks = {}
    dup_tasks = []
    qfile = {}
    for f in sorted(glob.glob(f"{TASKDIR}/Q*.tasks")):
        q = os.path.basename(f).split("_")[0]
        for line in open(f):
            if not line.strip():
                continue
            d = parse_line(line)
            k = norm_key(d["problem"], d["g"], d["a"], d.get("a_coords", []), d["lam"], d["method"], d["seed"], d["budget"], d["out"])
            if k in tasks:
                dup_tasks.append(k)
            tasks[k] = d
            qfile[k] = q
    print(f"task lines: {len(tasks) + len(dup_tasks)} (distinct {len(tasks)}, duplicate lines {len(dup_tasks)})")
    print("per file:", dict(Counter(qfile.values())))

    logs = {}
    dup_logs, stray = [], []
    for blk in "ABC":
        for f in sorted(glob.glob(f"{RUNS}/v5_bopeprobs_{blk}/*.json")):
            L = json.load(open(f))
            c = L["cli"]
            k = norm_key(c["problem"], c["g"], c["a"], c["a_coords"], c["lam"], c["method"], c["seed"], c["budget"], os.path.dirname(f))
            if k in logs:
                dup_logs.append((k, f))
            L["_file"] = f
            logs[k] = L
            if k not in tasks:
                stray.append((k, f))
    missing = [k for k in tasks if k not in logs]
    print(f"result JSONs: {len(logs) + len(dup_logs)}; matched {sum(k in logs for k in tasks)}; missing {len(missing)}; "
          f"duplicate {len(dup_logs)}; stray {len(stray)}")
    for k in missing[:20]:
        print("  MISSING", qfile[k], k)
    for k, f in stray[:20]:
        print("  STRAY", k, f)

    # cli/task-line field agreement
    mism = []
    for k, d in tasks.items():
        if k not in logs:
            continue
        c = logs[k]["cli"]
        for fld, conv in (("target_err", float), ("flip_prob", float), ("n_init_sim", int), ("sim_every", int),
                          ("checkpoint_every", int), ("held_back", str)):
            if fld in d:
                if c.get(fld) is None or conv(c[fld]) != conv(d[fld]):
                    mism.append((k, fld, d[fld], c.get(fld)))
        if logs[k]["budget"] != int(d["budget"]) or logs[k]["seed"] != int(d["seed"]):
            mism.append((k, "budget/seed", d["budget"], logs[k]["budget"]))
    print(f"task-line vs logged CLI field mismatches: {len(mism)}")
    for m in mism[:20]:
        print("  MISMATCH", m)

    # ------------------------------------------------------------------ 2. integrity
    print("\n== integrity")
    rows = []
    code_by_arm = defaultdict(Counter)
    early, nonfinite, fitfail, ckmis, cntmis = [], [], [], [], []
    for k, L in logs.items():
        meth = L["cli"]["method"]
        code_by_arm[meth][L["code_version"]] += 1
        ck = L["checkpoints"]
        last = ck[-1]
        B = L["budget"]
        if meth == "oracle":
            n_init = int(L["cli"].get("n_init_sim") or 0)
            nU = sum(q["type"] == "U" for q in L["queries"])
            if last["n_human"] != B and last["n_human"] != n_init + B:
                early.append((k, last["n_human"], B))
            exp_total = (n_init if n_init else None)
            rows_note = nU
        else:
            if last["n_human"] != B:
                early.append((k, last["n_human"], B))
            nh = L["counts"]["N_O"] + L["counts"]["N_D"]
            if nh != B:
                cntmis.append((k, L["counts"], B))
            ce = int(L["cli"]["checkpoint_every"])
            if len(ck) != B // ce:
                ckmis.append((k, len(ck), B // ce))
        fr = L["final"]
        if any(not math.isfinite(float(fr[x])) for x in ("U_rec", "regret")):
            nonfinite.append(k)
        if L.get("fit_failures", 0):
            fitfail.append((k, L["fit_failures"]))
        if abs(fr["regret"] - last["regret"]) > 1e-12:
            print("  final != last checkpoint", k)
    print("code_version by arm:", {m: dict(c) for m, c in code_by_arm.items()})
    print(f"runs whose last checkpoint is not at the budget: {len(early)}", early[:5])
    print(f"non-oracle runs with N_O+N_D != budget: {len(cntmis)}", cntmis[:5])
    print(f"non-oracle runs with #checkpoints != budget/every: {len(ckmis)}", ckmis[:5])
    print(f"non-finite final: {len(nonfinite)}; fit_failures>0: {len(fitfail)}", fitfail[:10])
    oracle_counts = Counter((k[1], k[2], k[0], L["budget"], L["counts"]["N_S"]) for k, L in logs.items() if L["cli"]["method"] == "oracle")
    print("oracle (cell, budget, N_S evaluations):", dict(oracle_counts))
    sims = Counter((k[0], k[6], L["counts"]["N_S"]) for k, L in logs.items() if L["cli"]["method"] not in ("oracle",) and k[0] == "v5_bopeprobs_A")
    print("block A N_S per arm:", dict(sims))
    fs = defaultdict(list)
    for k, L in logs.items():
        st = L.get("fit_status") or {}
        c = st.get("count", None)
        nc = sum(v for kk, v in st.get("not_converged", {}).items()) if isinstance(st.get("not_converged"), dict) else 0
        fs[L["cli"]["method"]].append((c, nc))
    print("fit_status (sum count, sum not_converged) by arm:", {m: (sum((a or 0) for a, _ in v), sum(b for _, b in v)) for m, v in fs.items()})

    # ------------------------------------------------------------------ cells, units, u_opt consistency
    s_ref = {}
    for r in json.load(open(f"{SCREEN}/rows_A.json")):
        s_ref[(r["problem"], r["g"])] = r["s_rule03"]
    scr = {}
    for fn in ("rows_B.json", "rows_C1.json", "rows_C2.json"):
        for r in json.load(open(f"{SCREEN}/{fn}")):
            scr[(r["problem"], r["g"])] = r
    scrA = {(r["problem"], r["g"]): r for r in json.load(open(f"{SCREEN}/rows_A.json"))}

    cells = defaultdict(dict)  # (blk, problem, g) -> method -> seed -> L
    for k, L in logs.items():
        blk = k[0][-1]
        cells[(blk, k[1], k[2])].setdefault(k[6], {})[k[7]] = L

    print("\n== u_opt / s consistency per cell")
    unit = {}
    for ck_, arms in sorted(cells.items()):
        blk, p, g = ck_
        uo = sorted({round(L["u_opt"], 12) for a in arms.values() for L in a.values()})
        ss = sorted({round(L["noise_scale_s"], 15) for a in arms.values() for L in a.values()})
        if blk == "A":
            unit[ck_] = s_ref[(p, g)]
            sc_u = scrA[(p, g)]["u_opt"]
        else:
            unit[ck_] = ss[0]
            sc_u = scr[(p, g)]["u_opt"]
            if abs(scr[(p, g)]["s"] - ss[0]) > 1e-12:
                print("  s differs from screening", ck_, scr[(p, g)]["s"], ss)
        print(f"  {ck_}: distinct u_opt {len(uo)} {uo[:3]}; distinct s {len(ss)}; unit {unit[ck_]:.6g}; "
              f"u_opt - screening = {(uo[0] - sc_u) / unit[ck_]:+.2e} s; arms {sorted(arms)} seeds {sorted({len(a) for a in arms.values()})}")

    # ------------------------------------------------------------------ rescoring with the task code (copy)
    tasks_obj = {}
    U_fn = {}
    if PKG:
        sys.path.insert(0, PKG)
        import torch
        torch.set_num_threads(2)
        from pmpbo.task import Task, TaskConfig
        for ck_, arms in cells.items():
            L0 = next(iter(next(iter(arms.values())).values()))
            tasks_obj[ck_] = Task(TaskConfig(**L0["task"]))
        print("\n== rescoring final x_rec with the task code")
        worst = 0.0
        worst_parts = 0.0
        for k, L in logs.items():
            ck_ = (k[0][-1], k[1], k[2])
            t = tasks_obj[ck_]
            with torch.no_grad():
                x = torch.tensor(L["final"]["x_rec"], dtype=torch.double).reshape(1, -1)
                u = float(t.U(x))
                xo = torch.tensor(L["x_opt"], dtype=torch.double).reshape(1, -1)
                uo = float(t.U(xo))
            worst = max(worst, abs((L["u_opt"] - u) - L["final"]["regret"]) / unit[ck_])
            worst = max(worst, abs(uo - L["u_opt"]) / unit[ck_])
            if "regret_gh" in L["final"]:
                worst_parts = max(worst_parts, abs(L["final"]["regret_gh"] + L["final"]["regret_a"] - L["final"]["regret"]) / unit[ck_])
        print(f"  max |rescored regret - logged| and |U(x_opt) - u_opt| over all runs: {worst:.2e} s; "
              f"max |gh + a - regret|: {worst_parts:.2e} s")

    # negative regrets
    print("\n== negative regrets (any checkpoint), in s")
    negs = []
    for k, L in logs.items():
        ck_ = (k[0][-1], k[1], k[2])
        for c in L["checkpoints"]:
            r = c["regret"] / unit[ck_]
            if r < -1e-9:
                negs.append((r, ck_, k[6], k[7], c.get("n_human")))
    negs.sort()
    print(f"  {len(negs)} checkpoint regrets < 0; below -{NEG_TOL} s: {sum(r < -NEG_TOL for r, *_ in negs)}")
    for n in negs[:15]:
        print("   ", n)
    by_cell = Counter(n[1] for n in negs)
    print("  by cell:", dict(by_cell))

    # optimum polish check (independent): L-BFGS-B on U from x_opt and the best 10 logged final recommendations
    if PKG:
        from scipy.optimize import minimize
        print("\n== independent optimum check (L-BFGS-B polish of U from cached x* and the 10 best final x_rec per cell)")
        opt_rows = []
        for ck_, arms in sorted(cells.items()):
            t = tasks_obj[ck_]
            allL = [L for a in arms.values() for L in a.values()]
            u_opt = allL[0]["u_opt"]
            D = len(allL[0]["final"]["x_rec"])
            starts = [allL[0]["x_opt"]] + [L["final"]["x_rec"] for L in sorted(allL, key=lambda L: L["final"]["regret"])[:10]]
            # BOPE's best evaluated designs (block A) are added below via best-evaluated search

            def fun(z):
                x = torch.tensor(z, dtype=torch.double, requires_grad=True)
                u = t.U(x.reshape(1, -1)).squeeze()
                (gr,) = torch.autograd.grad(u, x)
                return -u.item(), -gr.numpy()
            best = -np.inf
            for z0 in starts:
                try:
                    res = minimize(fun, np.clip(np.asarray(z0, float), 0, 1), jac=True, method="L-BFGS-B", bounds=[(0, 1)] * D,
                                   options={"maxiter": 500})
                    best = max(best, -res.fun)
                except Exception as e:  # noqa: BLE001
                    print("   polish error", ck_, e)
            imp = (best - u_opt) / unit[ck_]
            opt_rows.append((ck_, imp))
            print(f"  {ck_}: best polished - cached u_opt = {imp:+.4f} s {'  <-- BEATEN beyond 0.01 s' if imp > NEG_TOL else ''}")

    # ------------------------------------------------------------------ per-run table
    R = {}  # (blk,p,g) -> method -> seed -> dict
    for ck_, arms in cells.items():
        for meth, seeds in arms.items():
            for sd, L in seeds.items():
                u = unit[ck_]
                fr = L["final"]
                R.setdefault(ck_, {}).setdefault(meth, {})[sd] = dict(
                    regret=fr["regret"] / u, gh=fr.get("regret_gh", float("nan")) / u, a=fr.get("regret_a", float("nan")) / u,
                    wall=L["timing"]["total"] if "timing" in L else float("nan"), N_S=L["counts"]["N_S"], L=L)
    with open(f"{OUT}/runs.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["block", "problem", "g", "method", "seed", "budget", "regret_s", "regret_gh_s", "regret_a_s", "N_S", "wall_s", "file"])
        for ck_ in sorted(R):
            for meth in sorted(R[ck_]):
                for sd in sorted(R[ck_][meth]):
                    r = R[ck_][meth][sd]
                    w.writerow([*ck_, meth, sd, r["L"]["budget"], f"{r['regret']:.6g}", f"{r['gh']:.6g}", f"{r['a']:.6g}", r["N_S"], f"{r['wall']:.1f}", r["L"]["_file"]])

    def vec(ck_, meth, key="regret"):
        return np.array([R[ck_][meth][s][key] for s in range(10)])

    def table(ck_list, title, extra=None):
        print(f"\n{title}")
        meths = sorted({m for c in ck_list for m in R[c]})
        for c in ck_list:
            blk, p, g = c
            refs = next(iter(R[c][next(iter(R[c]))].values()))["L"]["refs"]
            u = unit[c]
            print(f"  -- {p} {g} (unit {u:.5g}; best corner {refs['best_corner_regret'] / u:.2f} s{' exact' if refs['best_corner_exact'] else ' bound'}; "
                  f"bope_floor {refs['bope_floor'] / u:.2f} s)")
            for m in meths:
                if m not in R[c]:
                    continue
                print(f"     {m:34s} regret {fmtp(vec(c, m))}  gh {fmtp(vec(c, m, 'gh'))}  a {fmtp(vec(c, m, 'a'))}  "
                      f"median {np.median(vec(c, m)):.2f}  wall {np.mean(vec(c, m, 'wall')):.0f}s  N_S {np.mean(vec(c, m, 'N_S')):.0f}")

    # ================================================================== Block A
    A = sorted(c for c in R if c[0] == "A")
    table(A, "== Block A: regret of final recommendation in s_ref (mean ± SE over 10 seeds)")
    print("\n  centre regret (s_ref), from screening:", {c[2]: round(scrA[(c[1], c[2])]["centre_s03"], 2) for c in A})

    # BOPE metric: best evaluated design
    bestev = {}
    if PKG:
        print("\n== Block A, BOPE's metric: regret of the best EVALUATED design (s_ref)")
        for c in A:
            t = tasks_obj[c]
            for m in R[c]:
                vals = []
                for sd in range(10):
                    L = R[c][m][sd]["L"]
                    q = L["queries"]
                    if m == "oracle":
                        X = [qq["x"] for qq in q if qq["type"] == "U"]
                    elif m == "pbo_restricted_ts":
                        X = [qq["x"] for qq in q if qq["type"] == "E"]
                    elif m in ("pbo_v3", "pbo_v2_beta1", "pbo_eubo"):
                        X = [qq["x1"] for qq in q if qq["type"] == "D"] + [qq["x2"] for qq in q if qq["type"] == "D"]
                    else:  # simulator methods: simulated designs
                        X = [qq["x"] for qq in q if qq["type"] == "S"]
                    with torch.no_grad():
                        U = t.U(torch.tensor(X, dtype=torch.double))
                    vals.append((L["u_opt"] - float(U.max())) / unit[c])
                    if m == "oracle":  # cross-check against logged u
                        lu = max(float(qq["u"]) for qq in q if qq["type"] == "U")
                        assert abs(lu - float(U.max())) < 1e-9, (c, sd)
                bestev[(c, m)] = np.array(vals)
            print(f"  -- {c[1]} {c[2]}")
            for m in sorted(R[c]):
                print(f"     {m:22s} best-evaluated regret {fmtp(bestev[(c, m)])}")

    print("\n== Block A predictions")
    d_rb = {c: vec(c, "pbo_restricted_ts") - vec(c, "bope") for c in A}
    a1 = [d_rb[c].mean() for c in A]
    for c in A:
        print(f"  A1 {c[1]} {c[2]}: restricted - bope = {fmt(d_rb[c])} CI {ci(d_rb[c])} wins(restr worse) {wins(d_rb[c])} "
              f"p(>0)={signrank_exact(d_rb[c]):.4f}")
    nA1 = sum(v >= 1 for v in a1)
    nA1_within = sum(abs(v) < 1 for v in a1)
    print(f"  A1: cells with mean gap >= 1 s_ref: {nA1}/4 (needs >= 3); cells within 1 s_ref: {nA1_within} (refuted if >= 2)")
    for arm in ("pbo_v3", "pbo_eubo", "pbo_v2_beta1"):
        n_ok = 0
        pooled = np.mean([vec(c, arm) - vec(c, "bope") for c in A], axis=0)
        for c in A:
            dv = vec(c, arm) - vec(c, "bope")
            ok = dv.mean() <= 0.5 * d_rb[c].mean()
            n_ok += ok
            print(f"  A2 {arm} {c[1]} {c[2]}: {arm} - bope = {fmt(dv)}; half gap = {0.5 * d_rb[c].mean():+.2f}; ok={ok}")
        print(f"  A2 {arm}: cells ok {n_ok}/4 (needs >= 3); pooled {arm} - bope = {fmt(pooled)} CI {ci(pooled)} (needs < 1)")
    for arm in ("ours_v3", "ours_v2_beta1"):
        Dm = np.array([vec(c, arm) - vec(c, "bope") for c in A])  # 4 x 10
        pooled = Dm.mean(0)
        pooled_abs = np.abs(Dm).mean(0)
        p_lo = signrank_exact(pooled + 0.5, "greater")
        p_hi = signrank_exact(0.5 - pooled, "greater")
        p_worse = signrank_exact(pooled, "greater")
        print(f"  A3 {arm}: per-seed mean over cells of (arm - bope) = {fmt(pooled)} CI {ci(pooled)}; "
              f"per-seed mean over cells of |arm - bope| = {fmtp(pooled_abs)}; TOST p(> -0.5) = {p_lo:.4f}, p(< +0.5) = {p_hi:.4f}; "
              f"one-sided p(arm worse) = {p_worse:.4f}; wins (arm worse/better/tie) {wins(pooled)}")
        for c in A:
            dv = vec(c, arm) - vec(c, "bope")
            print(f"      {c[1]} {c[2]}: {fmt(dv)}, |.| {fmtp(np.abs(dv))}, p(worse)={signrank_exact(dv):.4f}, p(better)={signrank_exact(-dv):.4f}")
    if bestev:
        print("\n  Same A1–A3 quantities on BOPE's metric (best evaluated design), descriptive:")
        for c in A:
            print(f"    {c[1]} {c[2]}: restricted - bope {fmt(bestev[(c, 'pbo_restricted_ts')] - bestev[(c, 'bope')])}; "
                  f"pbo_v3 - bope {fmt(bestev[(c, 'pbo_v3')] - bestev[(c, 'bope')])}; pbo_eubo - bope {fmt(bestev[(c, 'pbo_eubo')] - bestev[(c, 'bope')])}; "
                  f"ours_v3 - bope {fmt(bestev[(c, 'ours_v3')] - bestev[(c, 'bope')])}; oracle - bope {fmt(bestev[(c, 'oracle')] - bestev[(c, 'bope')])}")

    # ================================================================== Block B
    B = sorted(c for c in R if c[0] == "B")
    table(B, "== Block B: regret in s (mean ± SE over 10 seeds)")
    print("\n== Block B predictions")
    for c in B:
        print(f"  B1 {c[1]} {c[2]}: bope {fmtp(vec(c, 'bope'))} (>= 7 needed); min seed {vec(c, 'bope').min():.2f}")
    print(f"  B1 cells with bope mean >= 7: {sum(vec(c, 'bope').mean() >= 7 for c in B)}/4")
    for arm in ("ours_v3", "pbo_v3"):
        print(f"  B2 {arm} cell means: {[round(vec(c, arm).mean(), 2) for c in B]} (all <= 1 needed)")
    pooled = np.mean([vec(c, "pbo_v3") - vec(c, "ours_v3") for c in B], axis=0)
    print(f"  B2 pooled pbo_v3 - ours_v3 = {fmt(pooled)} CI {ci(pooled)} (|.| < 0.5 needed); wins {wins(pooled)}; "
          f"p(>0)={signrank_exact(pooled):.4f} p(<0)={signrank_exact(-pooled):.4f}")
    for c in B:
        dv = vec(c, "pbo_v3") - vec(c, "ours_v3")
        print(f"      {c[1]} {c[2]}: {fmt(dv)} wins {wins(dv)}")
    pooled = np.mean([vec(c, "pbo_v3_knownS") - vec(c, "ours_v3_knownS") for c in B], axis=0)
    print(f"  B3a pooled pbo_v3_knownS - ours_v3_knownS = {fmt(pooled)} CI {ci(pooled)} (0 <= . < 0.5 needed); wins {wins(pooled)}; "
          f"p(>0)={signrank_exact(pooled):.4f}")
    for c in B:
        dv = vec(c, "pbo_v3_knownS") - vec(c, "ours_v3_knownS")
        print(f"      {c[1]} {c[2]}: {fmt(dv)} wins {wins(dv)}")
    pooled = np.mean([vec(c, "sim_design_composite_v3_knownS") - vec(c, "ours_v3_knownS") for c in B], axis=0)
    print(f"  B3b pooled sdc_v3_knownS - ours_v3_knownS = {fmt(pooled)} CI {ci(pooled)} (|.| < 0.5 needed); wins {wins(pooled)}")
    pooled = np.mean([vec(c, "pbo_restricted_ts") - vec(c, "pbo_v3") for c in B], axis=0)
    print(f"  B4 pooled pbo_restricted_ts - pbo_v3 = {fmt(pooled)} CI {ci(pooled)} (>= 1 needed); wins {wins(pooled)}; p(>0)={signrank_exact(pooled):.4f}")
    for c in B:
        dv = vec(c, "pbo_restricted_ts") - vec(c, "pbo_v3")
        print(f"      {c[1]} {c[2]}: {fmt(dv)} wins {wins(dv)}")

    # ================================================================== Block C
    C = sorted(c for c in R if c[0] == "C")
    cc = {(c[1], c[2]): c for c in C}
    prim = [cc[(p, "chebyshev")] for p in ("TRUSS25g", "TRUSS25", "TRUSS72g", "TRUSS72", "TRUSS120")]
    sec = [cc[("TRUSS72", "target_then_min")], cc[("TRUSS120", "target_then_min")]]
    table(prim + sec, "== Block C: regret in s (mean ± SE over 10 seeds)")
    ung = [cc[(p, "chebyshev")] for p in ("TRUSS25", "TRUSS72", "TRUSS120")]

    def Dv(c, a="pbo_v3_knownS", b="ours_v3_knownS", key="regret"):
        return vec(c, a, key) - vec(c, b, key)

    print("\n== Block C primary: D = pbo_v3_knownS - ours_v3_knownS (s)")
    for c in prim + sec:
        d = Dv(c)
        print(f"  {c[1]:9s} {c[2]:16s} D = {fmt(d)} CI {ci(d)} wins(ours better/worse/tie) {wins(d)} p(>0) = {signrank_exact(d):.4f}")
    T1 = np.mean([Dv(c) for c in ung], axis=0)
    pT1 = signrank_exact(T1)
    ps = [signrank_exact(Dv(c)) for c in ung]
    print(f"  T1 pooled over ungrouped (per seed mean) = {fmt(T1)} CI {ci(T1)}; wins {wins(T1)}; exact one-sided p = {pT1:.4f}")
    print(f"     per-problem p {[round(p, 4) for p in ps]}, Holm {[round(p, 4) for p in holm(ps)]}; per-problem means {[round(Dv(c).mean(), 2) for c in ung]}")
    for drop in range(3):
        keep = [c for i, c in enumerate(ung) if i != drop]
        print(f"     leave out {ung[drop][1]}: pooled {np.mean([Dv(c) for c in keep], axis=0).mean():+.2f}")
    T2 = np.mean([Dv(cc[("TRUSS25", "chebyshev")]) - Dv(cc[("TRUSS25g", "chebyshev")]),
                  Dv(cc[("TRUSS72", "chebyshev")]) - Dv(cc[("TRUSS72g", "chebyshev")])], axis=0)
    pT2 = signrank_exact(T2)
    print(f"  T2 per-seed mean over 25/72 of D(ungrouped) - D(grouped) = {fmt(T2)} CI {ci(T2)}; wins {wins(T2)}; p = {pT2:.4f}")
    for s_ in ("25", "72"):
        x = Dv(cc[(f"TRUSS{s_}", "chebyshev")]) - Dv(cc[(f"TRUSS{s_}g", "chebyshev")])
        print(f"     {s_}-bar: {fmt(x)} p = {signrank_exact(x):.4f}")
    print(f"  C1: pooled D >= 1: {T1.mean() >= 1}; p <= 0.05: {pT1 <= 0.05}; D > 0 on each: {[bool(Dv(c).mean() > 0) for c in ung]}")

    print("\n  C3: g∘h part, ours_v3_knownS - bope (s; positive = ours worse on the measured part)")
    n_gap = 0
    for c in prim:
        d = vec(c, "ours_v3_knownS", "gh") - vec(c, "bope", "gh")
        n_gap += d.mean() > 1
        print(f"    {c[1]:9s}: ours gh {fmtp(vec(c, 'ours_v3_knownS', 'gh'))}, bope gh {fmtp(vec(c, 'bope', 'gh'))}, diff {fmt(d)}  |diff| <= 1: {abs(d.mean()) <= 1}")
    for c in sec:
        d = vec(c, "ours_v3_knownS", "gh") - vec(c, "bope", "gh")
        print(f"    (secondary) {c[1]} {c[2]}: diff {fmt(d)}")
    print(f"    primary cells with ours gh worse than bope by > 1 s: {n_gap}")

    print("\n  C4: sim_design_composite_v3_knownS - ours_v3_knownS (s; positive = ours better)")
    for c in prim + sec:
        d = Dv(c, "sim_design_composite_v3_knownS")
        print(f"    {c[1]:9s} {c[2]:16s} {fmt(d)} wins {wins(d)} p(>0) {signrank_exact(d):.4f} p(<0) {signrank_exact(-d):.4f}")
    c4 = np.mean([Dv(c, "sim_design_composite_v3_knownS") for c in ung], axis=0)
    print(f"    pooled over d >= 25 primary cells (TRUSS25, 72, 120): {fmt(c4)} CI {ci(c4)} wins {wins(c4)}")

    print("\n  C5 (not told S): D' = pbo_v3 - ours_v3")
    for c in prim + sec:
        d = Dv(c, "pbo_v3", "ours_v3")
        print(f"    {c[1]:9s} {c[2]:16s} {fmt(d)} wins {wins(d)} p(>0) {signrank_exact(d):.4f} p(<0) {signrank_exact(-d):.4f}")
    c5 = np.mean([Dv(c, "pbo_v3", "ours_v3") for c in ung], axis=0)
    p5lo = signrank_exact(-c5)
    print(f"    pooled over ungrouped: {fmt(c5)} CI {ci(c5)} wins {wins(c5)} p(>0) {signrank_exact(c5):.4f} p(<0) {p5lo:.4f}")

    print("\n  Secondary: D against the best preference-only arm per cell (pbo_v3_knownS, pbo_v3, pbo_v2_beta1)")
    Db = []
    for c in prim + sec:
        best = min(("pbo_v3_knownS", "pbo_v3", "pbo_v2_beta1"), key=lambda m: vec(c, m).mean())
        d = Dv(c, best)
        if c in ung:
            Db.append(d)
        print(f"    {c[1]:9s} {c[2]:16s} best pref-only = {best}: {fmt(d)} wins {wins(d)} p {signrank_exact(d):.4f}")
    Db = np.mean(Db, axis=0)
    print(f"    pooled ungrouped: {fmt(Db)} p {signrank_exact(Db):.4f}")
    print("\n  Secondary: other not-told-S arms vs ours_v3 (positive = ours_v3 better)")
    for c in prim + sec:
        print(f"    {c[1]:9s} {c[2]:16s} " + "; ".join(f"{m} - ours_v3 {fmt(Dv(c, m, 'ours_v3'))}" for m in ("ours_v2_beta1", "pbo_v2_beta1", "sim_design_composite_v3", "bope")))
    print("\n  Secondary: ours_v3_knownS vs bope (total regret; positive = ours better)")
    for c in prim + sec:
        d = Dv(c, "bope")
        print(f"    {c[1]:9s} {c[2]:16s} bope - ours_v3_knownS {fmt(d)} wins {wins(d)} p {signrank_exact(d):.4f}")
    print("\n  Secondary: ours_v3_knownS vs ours_v3 (value of being told S; positive = knownS better)")
    for c in prim + sec:
        d = Dv(c, "ours_v3", "ours_v3_knownS")
        print(f"    {c[1]:9s} {c[2]:16s} {fmt(d)} wins {wins(d)}")
    print("\n  Secondary: regret split of D (gh part, a part)")
    for c in prim + sec:
        print(f"    {c[1]:9s} {c[2]:16s} D_gh {fmt(Dv(c, key='gh'))}  D_a {fmt(Dv(c, key='a'))}")

    # checkpoint trajectories of D (descriptive)
    print("\n  D at each checkpoint (mean over seeds):")
    for c in prim + sec:
        traj = []
        for i in range(10):
            a_ = [R[c]["pbo_v3_knownS"][s]["L"]["checkpoints"][i]["regret"] for s in range(10)]
            b_ = [R[c]["ours_v3_knownS"][s]["L"]["checkpoints"][i]["regret"] for s in range(10)]
            traj.append(round((np.mean(a_) - np.mean(b_)) / unit[c], 2))
        print(f"    {c[1]:9s} {c[2]:16s} {traj}")

    # screening checks for the truss cells, as registered
    print("\n== Screening rule, truss cells (from screening rows; registered rule: cost >= 3 s, corner >= 3 s (>= 4 s bound), "
          "2 <= sdU/s <= 30, cached optimum not beaten by > 0.01 s; near-maximiser cost = caveat only)")
    for c in prim + sec:
        r = scr[(c[1], c[2])]
        L0 = R[c]["ours_v3_knownS"][0]["L"]
        ok_cost = r["cost_s"] >= 3
        ok_corner = r["corner_s"] >= (3 if r["corner_exact"] else 4)
        ok_sd = 2 <= r["sdU_s"] <= 30
        ok_chk = r["uopt_check_s"] <= 0.01
        ok_centre = r["centre_s"] >= 3
        print(f"  {c[1]:9s} {c[2]:16s} cost {r['cost_s']:.2f} [{ok_cost}] corner {r['corner_s']:.2f}{'' if r['corner_exact'] else ' (bound)'} [{ok_corner}] "
              f"sdU/s {r['sdU_s']:.2f} [{ok_sd}] check {r['uopt_check_s']:+.4f} [{ok_chk}] centre {r['centre_s']:.2f} [{ok_centre}] "
              f"near-max cost min {r['cost_min_s']:+.2f} (caveat{'; NEGATIVE: a near-maximiser beat cached u_opt' if r['cost_min_s'] < -NEG_TOL else ''}) "
              f"=> registered rule {'PASS' if all((ok_cost, ok_corner, ok_sd, ok_chk)) else 'FAIL'}; "
              f"logged refs: floor {L0['refs']['bope_floor'] / unit[c]:.2f}, corner {L0['refs']['best_corner_regret'] / unit[c]:.2f}")

    # ================================================================== EXPLORATORY (not registered)
    print("\n== EXPLORATORY: heavy tails. Per arm and truss cell: median regret; #seeds with final regret > cube-centre regret; "
          "mean #design coordinates at the lower bound (x < 1e-3) in the final recommendation")
    for c in prim + sec:
        centre = scr[(c[1], c[2])]["centre_s"]
        print(f"  -- {c[1]} {c[2]} (centre {centre:.1f} s)")
        for m in sorted(R[c]):
            v = vec(c, m)
            n0 = np.mean([(np.asarray(R[c][m][s]["L"]["final"]["x_rec"]) < 1e-3).sum() for s in range(10)])
            print(f"     {m:34s} median {np.median(v):7.2f}  max {v.max():8.1f}  >centre {int((v > centre).sum()):2d}/10  coords at 0: {n0:5.1f}")
    print("\n  Median of D per cell (pbo_v3_knownS - ours_v3_knownS):",
          {f"{c[1]}/{c[2]}": round(float(np.median(Dv(c))), 2) for c in prim + sec})
    print("  T1 statistic with per-cell medians instead of means is not registered; rank-based T1 above is already outlier-robust (0/10 seeds positive).")

    if PKG:
        print("\n== EXPLORATORY: optimum check with 64 Sobol starts + the lambda = 0 optimum, TRUSS72 chebyshev (screening reported "
              "a near-maximiser with U 0.04 s above the cached u_opt)")
        from torch.quasirandom import SobolEngine
        from pmpbo.util import read_json  # noqa: F401
        c = cc[("TRUSS72", "chebyshev")]
        t = tasks_obj[c]
        L0 = R[c]["ours_v3_knownS"][0]["L"]
        u_opt = L0["u_opt"]
        D = len(L0["x_opt"])
        opt_cache = json.load(open(os.path.join(PKG, "pmpbo", "data", "optima.json")))
        from dataclasses import replace
        k0 = replace(t.cfg, lam=0.0).key()
        starts = [opt_cache[k0]["x_opt_native"]] if k0 in opt_cache else []
        print(f"  lambda=0 optimum in cache: {bool(starts)}")
        starts += SobolEngine(D, scramble=True, seed=11).draw(64).double().tolist()

        def fun(z):
            x = torch.tensor(z, dtype=torch.double, requires_grad=True)
            u = t.U(x.reshape(1, -1)).squeeze()
            (gr,) = torch.autograd.grad(u, x)
            return -u.item(), -gr.numpy()
        best = -np.inf
        for z0 in starts:
            res = minimize(fun, np.asarray(z0, float), jac=True, method="L-BFGS-B", bounds=[(0, 1)] * D, options={"maxiter": 1000})
            best = max(best, -res.fun)
        print(f"  best polished - cached u_opt = {(best - u_opt) / unit[c]:+.4f} s over {len(starts)} starts")


if __name__ == "__main__":
    main()
