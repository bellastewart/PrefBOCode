#!/usr/bin/env python
"""Truss simple-simulator-baselines analysis, exactly per notes/67 (FROZEN, sha256 ef0b4355...).

Reads result JSONs directly (no summarize_v2 / compact_tables / cost_table).
Written before any baseline truss result value was opened.
Usage: python -I analyse_truss_simbase.py  -> prints a full report to stdout.
Sections marked EXPLORATORY are not part of the registered analysis.
"""
import glob
import hashlib
import json
import math
import os
import re
import sys

import numpy as np
import scipy
from scipy import stats

PREREG = "/global/u2/i/istewart/prefBO/notes/67_prereg_truss_simbaselines_FROZEN.md"
PREREG_SHA = "ef0b4355c63172f16cb1dac3be26923256c6fac4c60dd35a0c2f796380da2fd2"
BASEDIR = "/pscratch/sd/i/istewart/prefbo_runs/v5_truss_simbase"
CONFDIR = "/pscratch/sd/i/istewart/prefbo_runs/v5_truss_conf"
TASKDIR = "/global/u2/i/istewart/prefBO/results_v5/tasks_truss_simbase"
DRVDIR = "/pscratch/sd/i/istewart/prefbo_runs/drivers/truss_simbase"
SLURMDIR = "/pscratch/sd/i/istewart/prefbo_runs/slurm_logs"
WC = "/pscratch/sd/i/istewart/prefbo_runs/workcopies/v5_bopeprobs_truss_conf/pmpbo/data"
SCREEN_H = "/pscratch/sd/i/istewart/prefbo_runs/drivers/truss_conf/screen_rows.json"
SCREEN_R = ["/global/u2/i/istewart/prefBO/screening_bopeprobs/rows_C1.json",
            "/global/u2/i/istewart/prefBO/screening_bopeprobs/rows_C2.json"]
BUDGET = 100
SEEDS = list(range(10, 30))
MARGIN = 0.5

CELLS = [("TRUSS25", "R", [0, 1, 5], 0.891), ("TRUSS25", "H", [9, 11, 13], 2.27),
         ("TRUSS72", "R", [0, 4, 12], 0.747), ("TRUSS72", "H", [16, 18, 22], 3.4),
         ("TRUSS120", "R", [0, 1, 2], 3.58), ("TRUSS120", "H", [60, 61, 62], 1.03)]
STRUCTS = ["TRUSS25", "TRUSS72", "TRUSS120"]
NS_EXPECT = {"TRUSS25": 102, "TRUSS72": 196, "TRUSS120": 292}

SDC = "sim_design_composite_v3"
B1, B2, B3 = "residual_two_phase_lin", "bope_then_refine", "theiner_ar1_lin"
R1, R2, R3 = "residual_two_phase_trueg", "theiner_ar1_trueg", "fixed_weight_mobo"
BASE_ARMS = [B1, B2, B3, R1, R2, R3]
TESTED = {"H1": B1, "H2": B2, "H3": B3}
LABEL = {B1: "B1", B2: "B2", B3: "B3", R1: "R1", R2: "R2", R3: "R3", SDC: "SD"}
HASH = {B1: "e679bc7ecea83808", B2: "e679bc7ecea83808", R1: "e679bc7ecea83808", R3: "e679bc7ecea83808",
        B3: "8f7ab65da6dee973", R2: "8f7ab65da6dee973", SDC: "9f44b6cd13255cf5"}
COUNTS_EXPECT = {B1: (0, 100), B3: (0, 100), R1: (0, 100), R2: (0, 100), B2: (20, 80), R3: (0, 0)}
CONF_ARMS = [SDC, "sim_design_composite_v3_knownS", "pbo_v3", "pbo_v2_beta1", "pbo_v3_knownS", "ours_v3_knownS"]

anomalies = []


def cid(c):
    return "%s-%s" % (c[0], c[1])


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def out(*a):
    print(*a)
    sys.stdout.flush()


# ---------------------------------------------------------------- 0. hashes
h = sha(PREREG)
out("prereg sha256:", h, "OK" if h == PREREG_SHA else "MISMATCH -> STOP")
if h != PREREG_SHA:
    sys.exit(2)
out("script sha256:", sha(os.path.abspath(__file__)))
out("scipy", scipy.__version__, "numpy", np.__version__)


def match_cell(problem, a_coords, lam):
    for c in CELLS:
        if problem == c[0] and list(a_coords) == c[2] and abs(lam - c[3]) < 1e-9:
            return c
    return None


# ---------------------------------------------------------------- 1. tasks
out("\n== 1. Task files ==")
tasks = {}
for tf in sorted(glob.glob(os.path.join(TASKDIR, "*.tasks"))):
    n = 0
    for line in open(tf):
        line = line.strip()
        if not line:
            continue
        n += 1
        tok = line.split()
        prob = tok[tok.index("--problem") + 1]
        i = tok.index("--a-coords") + 1
        ac = []
        while i < len(tok) and not tok[i].startswith("--"):
            ac.append(int(tok[i]))
            i += 1
        lam = float(tok[tok.index("--lam") + 1])
        meth = tok[tok.index("--method") + 1]
        seed = int(tok[tok.index("--seed") + 1])
        outd = tok[tok.index("--out") + 1]
        for flag, val in (("--g", "chebyshev"), ("--a", "bump"), ("--held-back", "none"), ("--budget", "100"),
                          ("--target-err", "0.3"), ("--checkpoint-every", "10")):
            if tok[tok.index(flag) + 1] != val:
                anomalies.append("task line with %s != %s: %s" % (flag, val, line))
        c = match_cell(prob, ac, lam)
        if c is None:
            anomalies.append("task line with unknown cell: %s" % line)
            continue
        k = (cid(c), meth, seed)
        if k in tasks:
            anomalies.append("duplicate task %s" % (k,))
        tasks[k] = (os.path.basename(tf), outd)
    out("  %-22s %d lines" % (os.path.basename(tf), n))
out("  distinct tasks:", len(tasks))
exp_tasks = {(cid(c), a, j) for c in CELLS for a in BASE_ARMS for j in SEEDS}
if set(tasks) != exp_tasks:
    anomalies.append("task set != 6 arms x 6 cells x seeds 10-29 (missing %d, extra %d)" % (
        len(exp_tasks - set(tasks)), len(set(tasks) - exp_tasks)))
    out("  TASK SET MISMATCH")
else:
    out("  task set = 6 arms x 6 cells x 20 seeds exactly")
outs = {v[1] for v in tasks.values()}
out("  --out dirs:", outs)


# ---------------------------------------------------------------- 2. load
def load_dir(d, arms):
    runs = {}
    files = sorted(glob.glob(os.path.join(d, "*.json")))
    for f in files:
        D = json.load(open(f))
        t = D["task"]
        arm = D["method"]["name"]
        if arm not in arms:
            continue
        c = match_cell(t["problem"], t["a_coords"], t["lam"])
        if c is None or t["g"] != "chebyshev" or t["held_back"] is not None or t["a"] != "bump":
            anomalies.append("unmatched file %s" % os.path.basename(f))
            continue
        seed = D["seed"]
        k = (cid(c), arm, seed)
        if k in runs:
            anomalies.append("duplicate %s" % (k,))
        cnt = D["counts"]
        if "N_S" in cnt:
            NS, NO, ND = cnt["N_S"], cnt["N_O"], cnt["N_D"]
        else:
            NS, NO, ND = cnt["S"], cnt["O"], cnt["D"]
        cps = {cp["n_human"]: cp for cp in D["checkpoints"]}
        fin = D["final"]
        cp100 = cps.get(100)
        runs[k] = dict(file=os.path.basename(f), code=D.get("code_version"), budget=D.get("budget"),
                       n_last=D["checkpoints"][-1]["n_human"] if D["checkpoints"] else None,
                       NS=NS, NO=NO, ND=ND, final=fin["regret"], s=D["noise_scale_s"], u_opt=D["u_opt"],
                       reg20=cps[20]["regret"] if 20 in cps else None,
                       reg100cp=cp100["regret"] if cp100 else None,
                       gh=fin.get("regret_gh"), a=fin.get("regret_a"),
                       gh20=cps[20].get("regret_gh") if 20 in cps else None,
                       a20=cps[20].get("regret_a") if 20 in cps else None,
                       cli_method=D["cli"]["method"], cli_seed=D["cli"]["seed"], tkey=D["task_key"],
                       x_opt=tuple(D["x_opt"]), refs_s=D["refs"]["s"],
                       cp_regs=[cp["regret"] for cp in D["checkpoints"]],
                       wall=D.get("timing", {}).get("total"), x_rec=D["final"]["x_rec"])
    return runs, len(files)


base_runs, nb = load_dir(BASEDIR, BASE_ARMS)
conf_runs, nc = load_dir(CONFDIR, CONF_ARMS)
out("\n== 2. Load ==  baseline dir: %d files, %d runs parsed;  conf dir: %d files, %d runs parsed (6 arms)" % (
    nb, len(base_runs), nc, len(conf_runs)))
runs = dict(base_runs)
runs.update(conf_runs)

# reconciliation tasks <-> results
missing = sorted(exp_tasks - set(base_runs))
extra = sorted(set(base_runs) - exp_tasks)
out("  baseline results missing vs tasks: %d  %s" % (len(missing), missing[:20]))
out("  baseline results without task: %d  %s" % (len(extra), extra[:20]))
failed_files = glob.glob(os.path.join(BASEDIR, "*.failed"))
out("  .failed files in output dir: %d %s" % (len(failed_files), [os.path.basename(x) for x in failed_files]))
nfail = 0
for lg in sorted(glob.glob(os.path.join(SLURMDIR, "simb_*"))):
    try:
        txt = open(lg, errors="replace").read()
    except Exception:
        continue
    fl = [l for l in txt.splitlines() if "FAILED:" in l or "Killed" in l or "oom" in l.lower()]
    nfail += len(fl)
    out("  slurm log %-40s FAILED/Killed/oom lines: %d" % (os.path.basename(lg), len(fl)))
    for l in fl[:5]:
        out("     ", l[:200])
if nfail:
    anomalies.append("%d FAILED/Killed/oom lines in slurm logs" % nfail)
sdc_n = sum(1 for k in conf_runs if k[1] == SDC)
out("  PM-PBO-SD logs in conf dir: %d (expected 120)" % sdc_n)

# data-cache hashes (S4 / §1 check 6)
for fn in ("data_sha256_before_launch.txt", "data_sha256_after_runs.txt", "data_sha256_after.txt"):
    p = os.path.join(DRVDIR, fn)
    out("  %s: %s" % (fn, "present" if os.path.exists(p) else "absent"))
for cp in ("v5_truss_simbase_resid", "v5_truss_simbase_named"):
    dd = "/pscratch/sd/i/istewart/prefbo_runs/workcopies/%s/pmpbo/data" % cp
    hs = {os.path.basename(f): sha(f)[:16] for f in sorted(glob.glob(os.path.join(dd, "*.json")))}
    out("  current data sha256 (%s): %s" % (cp, hs))
bf = os.path.join(DRVDIR, "data_sha256_before_launch.txt")
if os.path.exists(bf):
    before = open(bf).read()
    for cp in ("v5_truss_simbase_resid", "v5_truss_simbase_named"):
        dd = "/pscratch/sd/i/istewart/prefbo_runs/workcopies/%s/pmpbo/data" % cp
        for f in sorted(glob.glob(os.path.join(dd, "*.json"))):
            hh = sha(f)
            if hh not in before:
                anomalies.append("data cache %s/%s sha256 %s not in before-launch record" % (cp, os.path.basename(f), hh[:16]))
                out("  CACHE CHANGED? %s/%s" % (cp, os.path.basename(f)))
    out("  cache check against before-launch record done")

# ---------------------------------------------------------------- 3. reference values / pairing
opt = json.load(open(os.path.join(WC, "optima.json")))
tstats = json.load(open(os.path.join(WC, "task_stats.json")))
centre = {}
for p in [SCREEN_H] + SCREEN_R:
    d = json.load(open(p))
    rows = d if isinstance(d, list) else list(d.values())
    for r in rows:
        if not isinstance(r, dict):
            continue
        for c in CELLS:
            if r.get("problem") == c[0] and list(r.get("a_coords", [])) == c[2] and r.get("lam") == c[3] \
                    and r.get("g") == "chebyshev":
                centre[cid(c)] = r["centre_s"]
out("\n== 3. Pairing: task_key, u_opt, s, x_opt identical across both directories and all arms ==")
for c in CELLS:
    C = cid(c)
    rs = [runs[k] for k in runs if k[0] == C and k[1] in BASE_ARMS + [SDC]]
    tk = {r["tkey"] for r in rs}
    uo = {r["u_opt"] for r in rs}
    ss = {r["s"] for r in rs}
    xo = {r["x_opt"] for r in rs}
    rss = {r["refs_s"] for r in rs}
    ok = len(tk) == len(uo) == len(ss) == len(xo) == 1
    out("  %-12s runs=%3d task_key=%d u_opt=%d s=%d x_opt=%d refs.s=%d  u_opt=%s s=%s centre=%.3f s  %s" % (
        C, len(rs), len(tk), len(uo), len(ss), len(xo), len(rss), sorted(uo)[0], sorted(ss)[0],
        centre.get(C, float("nan")), "IDENTICAL" if ok else "MISMATCH"))
    if not ok:
        anomalies.append("%s: pairing mismatch across dirs/arms" % C)
    tkey0 = list(tk)[0].split("|")[0]
    okey = [k for k in opt if k.split("|")[0] == tkey0 and ("|lam=%g|" % c[3]) in k]
    if okey and abs(opt[okey[0]]["u_opt"] - sorted(uo)[0]) > 1e-12:
        anomalies.append("%s: u_opt != cached optimum" % C)
    ts = tstats.get(tkey0, {}).get("s")
    if ts is not None and abs(ts - sorted(ss)[0]) > 1e-15:
        anomalies.append("%s: s != task_stats" % C)

# ---------------------------------------------------------------- 4. validity
out("\n== 4. Validity (hash, budget 100, last checkpoint n_human=100, CLI method/seed, counts) ==")
valid = {}
for c in CELLS:
    C = cid(c)
    for a in BASE_ARMS + [SDC]:
        for j in SEEDS:
            k = (C, a, j)
            r = runs.get(k)
            why = []
            if r is None:
                why.append("missing")
            else:
                if r["code"] != HASH[a]:
                    why.append("code %s" % r["code"])
                if r["budget"] != BUDGET:
                    why.append("budget=%s" % r["budget"])
                if a != R3 and (r["n_last"] != BUDGET or r["reg100cp"] is None):
                    why.append("n_last=%s" % r["n_last"])
                if r["cli_method"] != a or r["cli_seed"] != j:
                    why.append("cli mismatch")
                if a in COUNTS_EXPECT and (r["NO"], r["ND"]) != COUNTS_EXPECT[a]:
                    why.append("counts N_O,N_D=%s,%s (void: code fault)" % (r["NO"], r["ND"]))
                if a in BASE_ARMS and r["NS"] != NS_EXPECT[c[0]]:
                    anomalies.append("%s: N_S=%s != %d (not a void criterion)" % (k, r["NS"], NS_EXPECT[c[0]]))
                if r["reg100cp"] is not None and abs(r["reg100cp"] - r["final"]) > 1e-9:
                    anomalies.append("%s: final.regret != checkpoint-100 regret" % (k,))
                if a == R3 and len(set(r["cp_regs"])) > 1:
                    anomalies.append("%s: R3 checkpoints not flat" % (k,))
            valid[k] = not why
            if why:
                out("  INVALID", k, why)
for a in BASE_ARMS + [SDC]:
    nv = sum(valid[(cid(c), a, j)] for c in CELLS for j in SEEDS)
    sel = [runs[k] for k in runs if k[1] == a]
    out("  %-26s valid %3d/120  N_S %s  N_O %s  N_D %s  hashes %s" % (
        a, nv, sorted({r["NS"] for r in sel}), sorted({r["NO"] for r in sel}), sorted({r["ND"] for r in sel}),
        sorted({r["code"] for r in sel})))
out("  SD N_S per structure: %s" % {st: sorted({runs[k]["NS"] for k in runs if k[1] == SDC and k[0].startswith(st + "-")})
                                    for st in STRUCTS})


# ---------------------------------------------------------------- helpers
def reg(C, a, j, n=100, cap=False, imp=None):
    if imp is not None and (C, a, j) in imp:
        return imp[(C, a, j)]
    r = runs[(C, a, j)]
    if n == 100:
        v = r["final"]
    else:
        v = r["final"] if a == R3 else r["reg20"]
    v = v / r["s"]
    if cap:
        v = min(v, centre[C])
    return v


def delta(C, B, j, **kw):
    return reg(C, B, j, **kw) - reg(C, SDC, j, **{k: v for k, v in kw.items() if k != "imp"})


def complete_seeds(B):
    return [j for j in SEEDS if all(valid[(cid(c), a, j)] for c in CELLS for a in (B, SDC))]


def struct_weighted(B, seeds, cells=CELLS, structs=STRUCTS, **kw):
    P = []
    for j in seeds:
        sm = []
        for st in structs:
            cs = [c for c in cells if c[0] == st]
            if cs:
                sm.append(np.mean([delta(cid(c), B, j, **kw) for c in cs]))
        P.append(np.mean(sm))
    return np.array(P)


def wil(P):
    return float(stats.wilcoxon(P, alternative="two-sided", method="exact", zero_method="wilcox").pvalue)


def tci(P, conf=0.95):
    n = len(P)
    m = P.mean()
    se = P.std(ddof=1) / math.sqrt(n)
    q = stats.t.ppf(1 - (1 - conf) / 2, n - 1)
    return m, se, m - q * se, m + q * se


def signrank_cdf(n):
    M = n * (n + 1) // 2
    cnt = np.zeros(M + 1)
    cnt[0] = 1
    for i in range(1, n + 1):
        new = cnt.copy()
        new[i:] += cnt[:-i]
        cnt = new
    return np.cumsum(cnt) / 2 ** n


def hl(P, conf=0.95):
    n = len(P)
    w = np.sort([(P[i] + P[k]) / 2 for i in range(n) for k in range(i, n)])
    M = len(w)
    cdf = signrank_cdf(n)
    alpha = (1 - conf) / 2
    kk = max(k for k in range(1, M + 1) if cdf[k - 1] <= alpha) if cdf[0] <= alpha else 1
    cov = 1 - 2 * cdf[kk - 1]
    return float(np.median(w)), float(w[kk - 1]), float(w[M - kk]), cov


def describe(name, P, test=True):
    m, se, lo, hi = tci(P)
    _, _, lo90, hi90 = tci(P, 0.90)
    est, hlo, hhi, cov = hl(P, 0.95)
    _, hlo9, hhi9, cov9 = hl(P, 0.90)
    p = wil(P) if test else float("nan")
    out("  %-30s n=%d mean=%+.3f SE=%.3f t95=[%+.3f,%+.3f] t90=[%+.3f,%+.3f] HL=%+.3f HL95=[%+.3f,%+.3f](cov %.3f) "
        "HL90=[%+.3f,%+.3f](cov %.3f) median=%+.3f P>0: %d/%d%s" % (
            name, len(P), m, se, lo, hi, lo90, hi90, est, hlo, hhi, cov, hlo9, hhi9, cov9, np.median(P),
            int((P > 0).sum()), len(P), ("  p2s_exact=%.4g" % p) if test else ""))
    return dict(m=m, se=se, lo=lo, hi=hi, lo90=lo90, hi90=hi90, hl=est, hl95=(hlo, hhi), hl90=(hlo9, hhi9), p=p,
                wins=int((P > 0).sum()), n=len(P))


def cellmeans(B, seeds, **kw):
    return {cid(c): float(np.mean([delta(cid(c), B, j, **kw) for j in seeds])) for c in CELLS}


def loso(B, seeds, **kw):
    return {st: float(struct_weighted(B, seeds, structs=[s for s in STRUCTS if s != st], **kw).mean())
            for st in STRUCTS}


def holm(ps):
    order = sorted(ps, key=ps.get)
    adj = {}
    prev = 0.0
    for i, k in enumerate(order):
        v = min(1.0, max(prev, (len(order) - i) * ps[k]))
        adj[k] = v
        prev = v
    return adj


def classify(adjp, d, cm, lo, incomplete):
    if incomplete:
        return "incomplete", []
    m = d["m"]
    better = [adjp <= 0.05 and m > 0, m >= MARGIN, sum(v > 0 for v in cm.values()) >= 4, all(v > 0 for v in lo.values())]
    worse = [adjp <= 0.05 and m < 0, m <= -MARGIN, sum(v < 0 for v in cm.values()) >= 4, all(v < 0 for v in lo.values())]
    if all(better):
        return "SD better", better
    if all(worse):
        return "SD worse", worse
    if adjp > 0.05 and -MARGIN < d["hl90"][0] and d["hl90"][1] < MARGIN and -MARGIN < d["lo90"] and d["hi90"] < MARGIN:
        return "equivalent", better
    if adjp <= 0.05:
        fail = []
        crit = better if m > 0 else worse
        names = ["(i)", "(ii) |mean|>=0.5", "(iii) >=4/6 cells", "(iv) LOSO"]
        fail = [names[i] for i in range(1, 4) if not crit[i]]
        return "mixed-significant (fails %s)" % ", ".join(fail), crit
    return "inconclusive", better


# ---------------------------------------------------------------- 5. registered tests
out("\n== 5. REGISTERED TESTS (n = 100; Δ = regret(B) − regret(SD) in s; positive = SD better) ==")
res = {}
for H, B in TESTED.items():
    seeds = complete_seeds(B)
    dropped = sorted(set(SEEDS) - set(seeds))
    P = struct_weighted(B, seeds)
    out("\n  %s: %s vs SD   seeds %d (dropped %s)" % (H, B, len(seeds), dropped))
    out("    P per seed:", " ".join("%+.2f" % x for x in P))
    d = describe("P_%s" % LABEL[B], P)
    cm = cellmeans(B, seeds)
    lo = loso(B, seeds)
    res[H] = dict(B=B, seeds=seeds, dropped=dropped, P=P, d=d, cm=cm, lo=lo, incomplete=len(dropped) > 2)
    out("    cell means Δ:", {k: "%+.3f" % v for k, v in cm.items()},
        " cells>0: %d/6  cells<0: %d/6" % (sum(v > 0 for v in cm.values()), sum(v < 0 for v in cm.values())))
    out("    LOSO (structure-weighted mean Δ without X):", {k: "%+.3f" % v for k, v in lo.items()})
raw = {H: (1.0 if res[H]["incomplete"] else res[H]["d"]["p"]) for H in res}
adj = holm(raw)
out("\n  Holm over {H1,H2,H3}: raw %s  adjusted %s" % ({k: "%.4g" % v for k, v in raw.items()},
                                                     {k: "%.4g" % v for k, v in adj.items()}))
out("\n== VERDICTS ==")
for H in res:
    r = res[H]
    cls, crit = classify(adj[H], r["d"], r["cm"], r["lo"], r["incomplete"])
    r["cls"] = cls
    r["adj"] = adj[H]
    out("  %s (%s): %s   [adj p=%.4g, mean=%+.3f ± %.3f, cells>0 %d/6, LOSO %s]" % (
        H, r["B"], cls.upper(), adj[H], r["d"]["m"], r["d"]["se"], sum(v > 0 for v in r["cm"].values()),
        {k: "%+.2f" % v for k, v in r["lo"].items()}))
    bt = [adj[H] <= 0.05 and r["d"]["m"] > 0, r["d"]["m"] >= MARGIN, sum(v > 0 for v in r["cm"].values()) >= 4,
          all(v > 0 for v in r["lo"].values())]
    wt = [adj[H] <= 0.05 and r["d"]["m"] < 0, r["d"]["m"] <= -MARGIN, sum(v < 0 for v in r["cm"].values()) >= 4,
          all(v < 0 for v in r["lo"].values())]
    eq = [adj[H] > 0.05, -MARGIN < r["d"]["hl90"][0] and r["d"]["hl90"][1] < MARGIN,
          -MARGIN < r["d"]["lo90"] and r["d"]["hi90"] < MARGIN]
    out("     SD-better items (i)-(iv): %s" % ["PASS" if x else "FAIL" for x in bt])
    out("     SD-worse  items (i)-(iv): %s" % ["PASS" if x else "FAIL" for x in wt])
    out("     equivalence (adj p>0.05, HL90 in ±0.5, t90 in ±0.5): %s" % ["PASS" if x else "FAIL" for x in eq])

# missing-data bounds
out("\n== Missing-data bounds (only for tests with >= 1 dropped seed) ==")
anyd = False
for H in res:
    r = res[H]
    if not r["dropped"]:
        continue
    anyd = True
    B = r["B"]
    sdc_ok = all(valid[(cid(c), SDC, j)] for c in CELLS for j in r["dropped"])
    if not sdc_ok:
        anomalies.append("%s: SD run missing for a dropped seed; bounds cannot impute SD" % H)
    classes = []
    for bound in ("a_unfavourable", "b_favourable"):
        imp = {}
        for c in CELLS:
            C = cid(c)
            obs = [reg(C, B, j) for j in SEEDS if valid[(C, B, j)]]
            v = max(centre[C], max(obs)) if bound.startswith("a") else min(obs)
            for j in r["dropped"]:
                if not valid[(C, B, j)]:
                    imp[(C, B, j)] = v
        P = struct_weighted(B, SEEDS, imp=imp)
        d = describe("%s bound %s" % (H, bound), P)
        cm = cellmeans(B, SEEDS, imp=imp)
        lo = loso(B, SEEDS, imp=imp)
        raw2 = dict(raw)
        raw2[H] = d["p"]
        adj2 = holm(raw2)
        cls, _ = classify(adj2[H], d, cm, lo, False)
        classes.append(cls)
        out("     -> class under bound %s: %s (adj p %.4g)" % (bound, cls, adj2[H]))
    out("  %s: bounds agree: %s" % (H, classes[0] == classes[1]))
if not anyd:
    out("  no seed dropped from any test; no imputation needed")

# ---------------------------------------------------------------- 6. descriptive (registered §5)
out("\n== 6. DESCRIPTIVE (registered §5; no tests) ==")
all_seeds = {B: complete_seeds(B) for B in BASE_ARMS}
out("\n-- Structure-weighted P for every arm (n=100), incl. references (p-values not used for claims) --")
desc = {}
for B in BASE_ARMS:
    desc[B] = describe("P_%s (%s)" % (LABEL[B], B), struct_weighted(B, all_seeds[B]), test=False)


def cellrow(B, seeds, n=100, cap=False):
    out("  %s %s (seeds %d)%s%s" % (LABEL[B], B, len(seeds), " @n=20" if n == 20 else "", " CAPPED" if cap else ""))
    for c in CELLS:
        C = cid(c)
        d = np.array([delta(C, B, j, n=n, cap=cap) for j in seeds])
        out("    %-12s mean=%+8.3f SE=%6.3f median=%+8.3f  SD wins=%2d/%d" % (
            C, d.mean(), d.std(ddof=1) / math.sqrt(len(d)), np.median(d), int((d > 0).sum()), len(d)))
    for grp, cs in (("R-only", [c for c in CELLS if c[1] == "R"]), ("H-only", [c for c in CELLS if c[1] == "H"])):
        P = struct_weighted(B, seeds, cells=cs, n=n, cap=cap)
        out("    %-12s structure-weighted mean=%+.3f SE=%.3f >0: %d/%d" % (
            grp, P.mean(), P.std(ddof=1) / math.sqrt(len(P)), int((P > 0).sum()), len(P)))
    for st in STRUCTS:
        P = struct_weighted(B, seeds, structs=[st], n=n, cap=cap)
        out("    struct %-8s mean=%+.3f SE=%.3f >0: %d/%d" % (st, P.mean(), P.std(ddof=1) / math.sqrt(len(P)),
                                                            int((P > 0).sum()), len(P)))
    out("    LOSO: %s" % {k: "%+.3f" % v for k, v in loso(B, seeds, n=n, cap=cap).items()})


out("\n-- Per-cell Δ, n = 100 --")
for B in BASE_ARMS:
    cellrow(B, all_seeds[B])
out("\n-- n = 20 (descriptive only) --")
for B in BASE_ARMS:
    describe("P_%s @20" % LABEL[B], struct_weighted(B, all_seeds[B], n=20), test=False)
for B in BASE_ARMS:
    cellrow(B, all_seeds[B], n=20)
out("\n-- Regret capped at cube-centre regret (n = 100) --")
for B in BASE_ARMS:
    describe("P_%s capped" % LABEL[B], struct_weighted(B, all_seeds[B], cap=True), test=False)
for B in BASE_ARMS:
    cellrow(B, all_seeds[B], cap=True)

out("\n-- Mean regret (s) per arm and cell, n = 100 [n = 20], with the six notes/49 arms --")
ARMS_ALL = CONF_ARMS + BASE_ARMS
out("  %-34s" % "arm" + "".join("%17s" % cid(c) for c in CELLS) + "   mean(6)")
for a in ARMS_ALL:
    row = []
    allv = []
    for c in CELLS:
        C = cid(c)
        js = [j for j in SEEDS if (C, a, j) in runs and runs[(C, a, j)]["n_last"] is not None]
        if a in BASE_ARMS + [SDC]:
            js = [j for j in js if valid[(C, a, j)]]
        v = np.array([reg(C, a, j) for j in js]) if js else np.array([np.nan])
        v20 = np.array([reg(C, a, j, n=20) for j in js if a == R3 or runs[(C, a, j)]["reg20"] is not None]) \
            if js else np.array([np.nan])
        row.append("%7.2f [%6.2f]" % (v.mean(), v20.mean()))
        allv.append(v.mean())
    out("  %-34s" % a + "".join("%17s" % x for x in row) + "   %6.2f" % np.mean(allv))
out("  cube-centre regret (s):" + "".join("%17.2f" % centre[cid(c)] for c in CELLS))

out("\n-- Regret split, final (mean over seeds, in s): g∘h part / a part --")
for a in [SDC] + BASE_ARMS:
    parts = []
    for c in CELLS:
        C = cid(c)
        js = [j for j in SEEDS if valid[(C, a, j)]]
        gh = [runs[(C, a, j)]["gh"] for j in js]
        if any(x is None for x in gh):
            parts.append("     n/a")
            continue
        g = np.mean([runs[(C, a, j)]["gh"] / runs[(C, a, j)]["s"] for j in js])
        aa = np.mean([runs[(C, a, j)]["a"] / runs[(C, a, j)]["s"] for j in js])
        parts.append("%6.2f/%5.2f" % (g, aa))
    out("  %-26s " % a + "  ".join(parts))

out("\n-- Counts N_S/N_O/N_D (verified above in §4) --")
for a in BASE_ARMS + [SDC]:
    for st in STRUCTS:
        sel = [runs[k] for k in runs if k[1] == a and k[0].startswith(st + "-")]
        out("  %-26s %-8s %s" % (a, st, sorted({(r["NS"], r["NO"], r["ND"]) for r in sel})))

out("\n-- Lifted-problem counterparts (other study; levels only, no pooling; d = 50, 10 seeds) --")
out("  notes/56 §5 (not told S): SD − residual_two_phase_lin = +1.784 ± 0.220 (SD 4.374 vs 2.590), 10/10 seeds SD worse")
out("  notes/56 §5 (not told S): SD − residual_two_phase_trueg = +2.230 ± 0.266 (SD 4.374 vs 2.144), 10/10 seeds SD worse")
out("  notes/37 §3.2 (not told S): theiner_ar1_lin R100 = 8.94, theiner_ar1_trueg R100 = 8.17 (vs SD 4.374 from notes/56; "
    "unpaired, different seeds/runs)")
out("  [B2, R3: no lifted not-told counterpart]")
for H, B in (("B1", B1), ("R1", R1), ("B3", B3), ("R2", R2)):
    out("  truss: SD − %s (sign flipped to match notes/56) = %+.3f ± %.3f" % (B, -desc[B]["m"], desc[B]["se"]))

out("\n-- Reference sentence numbers (n = 100) --")
for B in (R1, R2, R3):
    js = all_seeds[B]
    lvl = np.mean([np.mean([np.mean([reg(cid(c), B, j) for c in CELLS if c[0] == st]) for st in STRUCTS]) for j in js])
    out("  %s %s: structure-weighted level %.3f s; paired Δ %+.3f ± %.3f; SD ahead %d/%d" % (
        LABEL[B], B, lvl, desc[B]["m"], desc[B]["se"], desc[B]["wins"], desc[B]["n"]))
js = SEEDS
lvl_sd = np.mean([np.mean([np.mean([reg(cid(c), SDC, j) for c in CELLS if c[0] == st]) for st in STRUCTS]) for j in js])
out("  SD structure-weighted level %.3f s" % lvl_sd)
for B in (B1, B2, B3):
    lvl = np.mean([np.mean([np.mean([reg(cid(c), B, j) for c in CELLS if c[0] == st]) for st in STRUCTS])
                   for j in all_seeds[B]])
    out("  %s %s: structure-weighted level %.3f s" % (LABEL[B], B, lvl))
mR1, mR3 = desc[R1]["m"], desc[R3]["m"]
if mR1 < -MARGIN or mR3 < -MARGIN:
    clause = "oracle clause A (an oracle reference ahead by > 0.5 s)"
elif mR1 > MARGIN and mR3 > MARGIN:
    clause = "oracle clause B (SD ahead of both oracle references by > 0.5 s)"
else:
    clause = "oracle clause C (within 0.5 s)"
out("  oracle clause selector: mean Δ_R1 = %+.3f, mean Δ_R3 = %+.3f -> %s" % (mR1, mR3, clause))

# ---------------------------------------------------------------- 7. EXPLORATORY
out("\n== 7. EXPLORATORY (not registered) ==")
out("-- Per-structure mean regret (s), rank of each arm (1 = best) --")
for st in STRUCTS:
    vals = {}
    for a in [SDC] + BASE_ARMS:
        vals[a] = np.mean([reg(cid(c), a, j) for c in CELLS if c[0] == st for j in SEEDS if valid[(cid(c), a, j)]])
    order = sorted(vals, key=vals.get)
    out("  %-8s " % st + "  ".join("%s=%.2f(#%d)" % (LABEL[a], vals[a], order.index(a) + 1) for a in [SDC] + BASE_ARMS))
out("-- Runs above cube-centre regret / max regret per arm and cell (cliff-type collapses) --")
for c in CELLS:
    C = cid(c)
    s = []
    for a in [SDC] + BASE_ARMS:
        v = np.array([reg(C, a, j) for j in SEEDS if valid[(C, a, j)]])
        s.append("%s %2d>c max %6.1f" % (LABEL[a], int((v > centre[C]).sum()), v.max()))
        if v.max() > 3 * centre[C]:
            anomalies.append("%s %s: max regret %.2f s > 3x centre (%.2f)" % (C, a, v.max(), centre[C]))
        if v.min() < -0.01:
            anomalies.append("%s %s: regret/s min %.4f < -0.01" % (C, a, v.min()))
    out("  %-12s (centre %.2f) " % (C, centre[C]) + " | ".join(s))
out("-- TRUSS72: fraction of x_rec coordinates within 5%% of the lower bound (unit box assumed if x in [0,1]) --")
for c in CELLS:
    if c[0] != "TRUSS72":
        continue
    C = cid(c)
    for a in [SDC] + BASE_ARMS:
        fr = []
        for j in SEEDS:
            if valid[(C, a, j)]:
                x = np.asarray(runs[(C, a, j)]["x_rec"], float)
                fr.append(float((x < 0.05).mean()))
        xo = np.asarray(list({runs[(C, SDC, SEEDS[0])]["x_opt"]})[0], float)
        out("  %-12s %-26s mean frac x_rec<0.05: %.3f  (x_opt frac<0.05: %.3f; x range assumed [0,1])" % (
            C, a, np.mean(fr), float((xo < 0.05).mean())))
out("-- Wall time per arm (total, min; median over runs) --")
for a in BASE_ARMS:
    w = [runs[k]["wall"] for k in runs if k[1] == a and runs[k]["wall"] is not None]
    out("  %-26s median %.1f min, max %.1f min" % (a, np.median(w) / 60, np.max(w) / 60))

out("\n== ANOMALIES ==")
for a in anomalies:
    out("  -", a)
if not anomalies:
    out("  none")
