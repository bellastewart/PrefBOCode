#!/usr/bin/env python
"""Confirmatory truss analysis, exactly per notes/47 (FROZEN, sha256 d2681f8d...).

Reads result JSONs directly. Written before any result value was opened.
Usage: python -I analyse_truss_conf.py [RESULT_DIR]  -> prints a full report to stdout.
"""
import glob
import hashlib
import json
import math
import os
import sys
from collections import defaultdict

import numpy as np
import scipy
from scipy import stats

PREREG = "/global/u2/i/istewart/prefBO/notes/47_prereg_truss_confirmatory_FROZEN.md"
PREREG_SHA = "d2681f8ddf67205c2079c1d5e8245037cb62a1c9c6c80cebde3cedb9dd882384"
RESDIR = sys.argv[1] if len(sys.argv) > 1 else "/pscratch/sd/i/istewart/prefbo_runs/v5_truss_conf"
CODE = "9f44b6cd13255cf5"
BUDGET = 100
SEEDS = list(range(10, 30))
WC = "/pscratch/sd/i/istewart/prefbo_runs/workcopies/v5_bopeprobs_truss_conf/pmpbo/data"
SCREEN_H = "/pscratch/sd/i/istewart/prefbo_runs/drivers/truss_conf/screen_rows.json"
SCREEN_R = ["/global/u2/i/istewart/prefBO/screening_bopeprobs/rows_C1.json",
            "/global/u2/i/istewart/prefBO/screening_bopeprobs/rows_C2.json"]

# cells: (structure, R/H, a_coords, lam)
CELLS = [("TRUSS25", "R", [0, 1, 5], 0.891), ("TRUSS25", "H", [9, 11, 13], 2.27),
         ("TRUSS72", "R", [0, 4, 12], 0.747), ("TRUSS72", "H", [16, 18, 22], 3.4),
         ("TRUSS120", "R", [0, 1, 2], 3.58), ("TRUSS120", "H", [60, 61, 62], 1.03)]
STRUCTS = ["TRUSS25", "TRUSS72", "TRUSS120"]
SDC, SDCK, PV3, PV2, PV3K, OURSK = ("sim_design_composite_v3", "sim_design_composite_v3_knownS", "pbo_v3",
                                    "pbo_v2_beta1", "pbo_v3_knownS", "ours_v3_knownS")
ARMS = [SDC, SDCK, PV3, PV2, PV3K, OURSK]
NO_OC_ARMS = [SDC, SDCK, PV3, PV2, PV3K]
TEST_ARMS = [SDC, SDCK]
NEG_TOL = 0.01  # regret/s below -NEG_TOL is flagged


def cid(c):
    return "%s-%s" % (c[0], c[1])


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def out(*a):
    print(*a)


# ---------------------------------------------------------------- 0. prereg hash
h = sha(PREREG)
out("prereg sha256:", h, "OK" if h == PREREG_SHA else "MISMATCH -> STOP")
if h != PREREG_SHA:
    sys.exit(2)
out("script sha256:", sha(os.path.abspath(__file__)))
out("scipy", scipy.__version__, "numpy", np.__version__)

# ---------------------------------------------------------------- 1. load
key_to_cell = {}
runs = {}  # (cell, arm, seed) -> dict
anomalies = []
files = sorted(glob.glob(os.path.join(RESDIR, "*.json")))
out("result files:", len(files))
for f in files:
    d = json.load(open(f))
    t = d["task"]
    cell = None
    for c in CELLS:
        if t["problem"] == c[0] and list(t["a_coords"]) == c[2] and abs(t["lam"] - c[3]) < 1e-9 \
                and t["g"] == "chebyshev" and t["held_back"] is None:
            cell = c
    if cell is None:
        anomalies.append("unmatched file %s" % os.path.basename(f))
        continue
    arm = d["method"]["name"]
    seed = d["seed"]
    k = (cid(cell), arm, seed)
    if k in runs:
        anomalies.append("duplicate %s" % (k,))
    cps = {cp["n_human"]: cp for cp in d["checkpoints"]}
    runs[k] = dict(file=os.path.basename(f), code=d.get("code_version"), budget=d.get("budget"),
                   n_last=max(cps) if cps else None, counts=d["counts"], final_regret=d["final"]["regret"],
                   s=d["noise_scale_s"], u_opt=d["u_opt"], reg20=cps[20]["regret"] if 20 in cps else None,
                   reg100cp=cps[100]["regret"] if 100 in cps else None, refs_s=d["refs"]["s"],
                   cli_method=d["cli"]["method"], cli_seed=d["cli"]["seed"], tkey=d["task_key"],
                   x_opt0=d["x_opt"][:3])

# ---------------------------------------------------------------- 2. reference values (optimum, s, centre)
opt = json.load(open(os.path.join(WC, "optima.json")))
tstats = json.load(open(os.path.join(WC, "task_stats.json")))
centre = {}
srow = {}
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
                srow[cid(c)] = r
out("\n== Reference values per cell (must be identical across arms) ==")
for c in CELLS:
    C = cid(c)
    rs = [runs[(C, a, j)] for a in ARMS for j in SEEDS if (C, a, j) in runs]
    uo = {r["u_opt"] for r in rs}
    ss = {r["s"] for r in rs}
    tk = {r["tkey"] for r in rs}
    okey = [k for k in opt if k.split("|")[0] == list(tk)[0].split("|")[0] and ("|lam=%g|" % c[3]) in k]
    cache_u = opt[okey[0]]["u_opt"] if okey else None
    ts = tstats.get(list(tk)[0].split("|")[0], {}).get("s")
    out("%-12s u_opt values=%d %s cache=%s | s values=%d %s task_stats=%s screen=%s | centre_s=%s | "
        "screen u_opt=%s uopt_check_s=%s" % (
            C, len(uo), sorted(uo), cache_u, len(ss), sorted(ss), ts, srow.get(C, {}).get("s"), centre.get(C),
            srow.get(C, {}).get("u_opt"), srow.get(C, {}).get("uopt_check_s")))
    if len(uo) != 1 or len(ss) != 1 or len(tk) != 1:
        anomalies.append("%s: u_opt/s/task_key not identical across arms" % C)
    if cache_u is not None and abs(list(uo)[0] - cache_u) > 1e-12:
        anomalies.append("%s: logged u_opt != cached optimum" % C)
    if ts is not None and abs(list(ss)[0] - ts) > 1e-15:
        anomalies.append("%s: logged s != task_stats s" % C)
    uc = srow.get(C, {}).get("uopt_check_s")
    if uc is not None and abs(uc) > 0.01:
        anomalies.append("%s: screening uopt_check_s = %.4f s (|.| > 0.01 s)" % (C, uc))

# ---------------------------------------------------------------- 3. validity
out("\n== Validity ==")
valid = {}
for c in CELLS:
    for a in ARMS:
        for j in SEEDS:
            k = (cid(c), a, j)
            r = runs.get(k)
            why = []
            if r is None:
                why.append("missing")
            else:
                if r["code"] != CODE:
                    why.append("code %s" % r["code"])
                if r["budget"] != BUDGET or r["n_last"] != BUDGET or r["reg100cp"] is None:
                    why.append("budget not reached (budget=%s n_last=%s)" % (r["budget"], r["n_last"]))
                if r["cli_method"] != a or r["cli_seed"] != j:
                    why.append("cli mismatch")
                if a in TEST_ARMS and r["counts"]["N_O"] > 0:
                    why.append("test-arm N_O=%d (void)" % r["counts"]["N_O"])
                if r["reg100cp"] is not None and abs(r["reg100cp"] - r["final_regret"]) > 1e-9:
                    anomalies.append("%s: final.regret != checkpoint-100 regret" % (k,))
            valid[k] = not why
            if why:
                out("INVALID", k, why)
nvalid = sum(valid.values())
out("valid runs: %d / %d" % (nvalid, len(CELLS) * len(ARMS) * len(SEEDS)))
out("N_O per arm (sum, max):")
for a in ARMS:
    nos = [runs[k]["counts"]["N_O"] for k in runs if k[1] == a]
    out("  %-32s sum=%d max=%d  (N_S max=%d, N_D range=%s)" % (
        a, sum(nos), max(nos), max(runs[k]["counts"]["N_S"] for k in runs if k[1] == a),
        (min(runs[k]["counts"]["N_D"] for k in runs if k[1] == a), max(runs[k]["counts"]["N_D"] for k in runs if k[1] == a))))
    if a in NO_OC_ARMS and max(nos) > 0:
        anomalies.append("no-OC arm %s has N_O>0 in some run" % a)


def reg(C, a, j, n=100, cap=False):
    r = runs[(C, a, j)]
    v = (r["final_regret"] if n == 100 else r["reg20"]) / r["s"]
    if cap:
        v = min(v, centre[C])
    return v


def complete_seeds(arms):
    return [j for j in SEEDS if all(valid.get((cid(c), a, j), False) for c in CELLS for a in arms)]


# ---------------------------------------------------------------- 4. helpers
def delta(C, base, test, j, **kw):
    return reg(C, base, j, **kw) - reg(C, test, j, **kw)


def struct_weighted(base, test, seeds, cells=CELLS, structs=STRUCTS, **kw):
    """P_j = mean over structures of [mean over that structure's included cells of Δ]."""
    P = []
    for j in seeds:
        sm = []
        for st in structs:
            cs = [c for c in cells if c[0] == st]
            if cs:
                sm.append(np.mean([delta(cid(c), base, test, j, **kw) for c in cs]))
        P.append(np.mean(sm))
    return np.array(P)


def wil(P):
    return stats.wilcoxon(P, alternative="greater", method="exact", zero_method="wilcox").pvalue


def tci(P):
    n = len(P)
    m = P.mean()
    se = P.std(ddof=1) / math.sqrt(n)
    q = stats.t.ppf(0.975, n - 1)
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
    # largest k with P(T <= k-1) <= alpha ; CI = [w_(k), w_(M+1-k)] (1-indexed)
    kk = max(k for k in range(1, M + 1) if (cdf[k - 1] if k - 1 >= 0 else 0) <= alpha) if cdf[0] <= alpha else 1
    cov = 1 - 2 * cdf[kk - 1]
    return float(np.median(w)), float(w[kk - 1]), float(w[M - kk]), cov


def fmt(m):
    return "%.3f" % m


def summary(name, P):
    m, se, lo, hi = tci(P)
    est, hlo, hhi, cov = hl(P)
    out("  %-26s n=%d mean=%+.3f SE=%.3f t95=[%+.3f,%+.3f] HL=%+.3f exactCI=[%+.3f,%+.3f](cov %.3f) "
        "median=%+.3f >0: %d/%d  p_exact1s=%.3g" % (name, len(P), m, se, lo, hi, est, hlo, hhi, cov,
                                                   np.median(P), int((P > 0).sum()), len(P), wil(P)))
    return m, se


# ---------------------------------------------------------------- 5. primary + S1
out("\n== Seed sets (complete-case per test) ==")
seeds_prim = complete_seeds([SDC, PV3, PV2])
seeds_s1 = complete_seeds([SDCK, PV3K])
out("primary seeds: %d (dropped %s)" % (len(seeds_prim), sorted(set(SEEDS) - set(seeds_prim))))
out("S1 seeds: %d (dropped %s)" % (len(seeds_s1), sorted(set(SEEDS) - set(seeds_s1))))
prim_incomplete = len(SEEDS) - len(seeds_prim) > 2
K = len(CELLS)

out("\n== PRIMARY (n = 100) ==")
P1 = struct_weighted(PV3, SDC, seeds_prim)
P2 = struct_weighted(PV2, SDC, seeds_prim)
out("  P1 per seed:", " ".join("%+.2f" % x for x in P1))
out("  P2 per seed:", " ".join("%+.2f" % x for x in P2))
m1, se1 = summary("P1 (pbo_v3 - sdc)", P1)
m2, se2 = summary("P2 (pbo_v2_beta1 - sdc)", P2)
p1, p2 = wil(P1), wil(P2)
p_prim = max(p1, p2)
out("  p(P1)=%.4g p(P2)=%.4g  primary p = max = %.4g" % (p1, p2, p_prim))
out("  seeds with P1>0 and P2>0: %d/%d" % (int(((P1 > 0) & (P2 > 0)).sum()), len(P1)))

out("\n== S1 (n = 100) ==")
PS = struct_weighted(PV3K, SDCK, seeds_s1)
out("  PS per seed:", " ".join("%+.2f" % x for x in PS))
mS, seS = summary("PS (pbo_v3_knownS - sdcK)", PS)
p_s1 = wil(PS)

# Holm
ps = {"primary": p_prim, "S1": p_s1}
order = sorted(ps, key=ps.get)
adj = {}
adj[order[0]] = min(1.0, 2 * ps[order[0]])
adj[order[1]] = min(1.0, max(2 * ps[order[0]], ps[order[1]]))
out("\n== Holm over {primary, S1} ==  raw: %s  adjusted: %s" % (
    {k: "%.4g" % v for k, v in ps.items()}, {k: "%.4g" % v for k, v in adj.items()}))


def cellmean(C, base, test, seeds, **kw):
    return float(np.mean([delta(C, base, test, j, **kw) for j in seeds]))


# criteria
crit = {}
crit[1] = adj["primary"] <= 0.05 and m1 >= 0.5
crit[2] = adj["primary"] <= 0.05 and m2 >= 0.5
need = math.ceil(2 * K / 3)
cm1 = {cid(c): cellmean(cid(c), PV3, SDC, seeds_prim) for c in CELLS}
cm2 = {cid(c): cellmean(cid(c), PV2, SDC, seeds_prim) for c in CELLS}
both = sum(1 for c in CELLS if cm1[cid(c)] > 0 and cm2[cid(c)] > 0)
n1pos = sum(1 for v in cm1.values() if v > 0)
n2pos = sum(1 for v in cm2.values() if v > 0)
crit[3] = both >= need
out("\n== Criterion 3: need %d of %d. cells with both mean Δ1>0 and mean Δ2>0: %d (Δ1>0: %d, Δ2>0: %d)" % (
    need, K, both, n1pos, n2pos))
out("   (separate-count reading would give %s)" % (n1pos >= need and n2pos >= need))
hstructs = [st for st in STRUCTS if any(c[0] == st and c[1] == "H" for c in CELLS)]
Rcells = [c for c in CELLS if c[1] == "R" and c[0] in hstructs]
Hcells = [c for c in CELLS if c[1] == "H"]
r_only = float(np.mean([cm2[cid(c)] for c in Rcells]))
h_only = float(np.mean([cm2[cid(c)] for c in Hcells]))
crit[4] = r_only > 0 and h_only > 0
out("== Criterion 4: R-only pooled mean Δ2 = %+.3f, H-only pooled mean Δ2 = %+.3f" % (r_only, h_only))
loso = {}
for st in STRUCTS:
    rem = [s for s in STRUCTS if s != st]
    loso[st] = float(struct_weighted(PV2, SDC, seeds_prim, structs=rem).mean())
crit[5] = all(v > 0 for v in loso.values())
out("== Criterion 5 (LOSO, structure-weighted mean Δ2 without X): %s" % {k: "%+.3f" % v for k, v in loso.items()})
out("   LOSO Δ1 (descriptive): %s" % {st: "%+.3f" % struct_weighted(PV3, SDC, seeds_prim,
                                        structs=[s for s in STRUCTS if s != st]).mean() for st in STRUCTS})

out("\n== S1 components ==")
s1 = {}
s1["a"] = adj["S1"] <= 0.05
s1["b"] = mS >= 0.5
cmS = {cid(c): cellmean(cid(c), PV3K, SDCK, seeds_s1) for c in CELLS}
smS = {st: float(np.mean([np.mean([delta(cid(c), PV3K, SDCK, j) for c in CELLS if c[0] == st]) for j in seeds_s1]))
       for st in STRUCTS}
s1["c"] = sum(v > 0 for v in smS.values()) >= 2
rS = float(np.mean([cmS[cid(c)] for c in Rcells]))
hS = float(np.mean([cmS[cid(c)] for c in Hcells]))
s1["d"] = rS > 0 and hS > 0
out("  (a) Holm-adj p=%.4g  (b) mean PS=%+.3f  (c) structure means %s  (d) R-only %+.3f H-only %+.3f" % (
    adj["S1"], mS, {k: "%+.3f" % v for k, v in smS.items()}, rS, hS))
out("  LOSO ΔS (descriptive): %s" % {st: "%+.3f" % struct_weighted(PV3K, SDCK, seeds_s1,
                                   structs=[s for s in STRUCTS if s != st]).mean() for st in STRUCTS})

out("\n== VERDICTS ==")
for i in range(1, 6):
    out("  criterion %d: %s" % (i, "PASS" if crit[i] else "FAIL"))
prim_pass = all(crit.values()) and not prim_incomplete
s1_pass = all(s1.values())
out("  primary incomplete: %s" % prim_incomplete)
out("  PRIMARY: %s" % ("PASS" if prim_pass else "FAIL"))
for k in "abcd":
    out("  S1(%s): %s" % (k, "PASS" if s1[k] else "FAIL"))
out("  S1: %s" % ("PASS" if s1_pass else "FAIL"))

# ---------------------------------------------------------------- 6. descriptive
out("\n== DESCRIPTIVE: per-arm regret (in s) per cell, n=100 / n=20 ==")
for c in CELLS:
    C = cid(c)
    out("  %s (λ=%g, centre=%.2f s)" % (C, c[3], centre[C]))
    for a in ARMS:
        js = [j for j in SEEDS if valid.get((C, a, j))]
        v = np.array([reg(C, a, j) for j in js])
        v20 = np.array([reg(C, a, j, n=20) for j in js])
        out("    %-32s n=%2d mean=%8.3f median=%7.3f min=%7.3f max=%8.3f  >centre:%2d | n20 mean=%8.3f median=%7.3f"
            % (a, len(js), v.mean(), np.median(v), v.min(), v.max(), int((v > centre[C]).sum()), v20.mean(),
               np.median(v20)))
        if v.min() < -NEG_TOL:
            anomalies.append("%s %s: regret/s min %.4f < -%.2f" % (C, a, v.min(), NEG_TOL))
        if v.max() > 3 * centre[C]:
            anomalies.append("%s %s: max regret %.2f s > 3x centre (%.2f) -> possible cliff/collapse"
                             % (C, a, v.max(), centre[C]))


def cellrow(base, test, seeds, n=100, cap=False, label=""):
    out("  %s" % label)
    for c in CELLS:
        C = cid(c)
        d = np.array([delta(C, base, test, j, n=n, cap=cap) for j in seeds])
        out("    %-12s mean=%+7.3f SE=%.3f median=%+7.3f wins=%2d/%d" % (
            C, d.mean(), d.std(ddof=1) / math.sqrt(len(d)), np.median(d), int((d > 0).sum()), len(d)))
    for grp, cs in (("R-only", [c for c in CELLS if c[1] == "R"]), ("H-only", Hcells)):
        P = struct_weighted(base, test, seeds, cells=cs, n=n, cap=cap)
        out("    %-12s structure-weighted mean=%+.3f SE=%.3f >0: %d/%d" % (
            grp, P.mean(), P.std(ddof=1) / math.sqrt(len(P)), int((P > 0).sum()), len(P)))


out("\n== DESCRIPTIVE: per-cell deltas, n=100 ==")
cellrow(PV3, SDC, seeds_prim, label="Δ1 = pbo_v3 - sdc")
cellrow(PV2, SDC, seeds_prim, label="Δ2 = pbo_v2_beta1 - sdc")
cellrow(PV3K, SDCK, seeds_s1, label="ΔS = pbo_v3_knownS - sdc_knownS")

out("\n== DESCRIPTIVE: n=20 ==")
for nm, b, t, sd in (("P1", PV3, SDC, seeds_prim), ("P2", PV2, SDC, seeds_prim), ("PS", PV3K, SDCK, seeds_s1)):
    summary(nm + " @20", struct_weighted(b, t, sd, n=20))
cellrow(PV3, SDC, seeds_prim, n=20, label="Δ1 @20")
cellrow(PV2, SDC, seeds_prim, n=20, label="Δ2 @20")
cellrow(PV3K, SDCK, seeds_s1, n=20, label="ΔS @20")

out("\n== DESCRIPTIVE: regret capped at cube-centre regret (n=100) ==")
for nm, b, t, sd in (("P1", PV3, SDC, seeds_prim), ("P2", PV2, SDC, seeds_prim), ("PS", PV3K, SDCK, seeds_s1)):
    summary(nm + " capped", struct_weighted(b, t, sd, cap=True))

out("\n== DESCRIPTIVE: sdc vs pbo_v3_knownS and vs per-cell best PBO (n=100) ==")
seeds_x = complete_seeds([SDC, PV3, PV2, PV3K])
summary("pbo_v3_knownS - sdc", struct_weighted(PV3K, SDC, seeds_x))
cellrow(PV3K, SDC, seeds_x, label="pbo_v3_knownS - sdc per cell")
best = {}
for c in CELLS:
    C = cid(c)
    best[C] = min((PV3, PV2, PV3K), key=lambda a: np.mean([reg(C, a, j) for j in seeds_x]))
out("  per-cell best PBO arm:", best)
Pb = []
for j in seeds_x:
    Pb.append(np.mean([np.mean([delta(cid(c), best[cid(c)], SDC, j) for c in CELLS if c[0] == st]) for st in STRUCTS]))
summary("best-PBO - sdc", np.array(Pb))
for c in CELLS:
    C = cid(c)
    d = np.array([delta(C, best[C], SDC, j) for j in seeds_x])
    out("    %-12s best=%s mean=%+.3f median=%+.3f wins=%d/%d" % (C, best[C], d.mean(), np.median(d),
                                                                 int((d > 0).sum()), len(d)))

out("\n== DESCRIPTIVE: ours_v3_knownS (reference only; D>0 means ours better) ==")
for base_nm, base in (("pbo_v3_knownS - ours_v3_knownS", PV3K), ("sdc_knownS - ours_v3_knownS", SDCK)):
    sd = complete_seeds([base, OURSK])
    out("  D = %s (seeds %d)" % (base_nm, len(sd)))
    for c in CELLS:
        C = cid(c)
        d = np.array([delta(C, base, OURSK, j) for j in sd])
        out("    %-12s mean=%+9.3f median=%+7.3f wins(ours)=%d/%d" % (C, d.mean(), np.median(d),
                                                                   int((d > 0).sum()), len(d)))
    neg = 0
    for st in STRUCTS:
        ds = [np.mean([delta(cid(c), base, OURSK, j) for c in CELLS if c[0] == st]) for j in sd]
        med = float(np.median(ds))
        neg += med < 0
        out("    structure %-9s median of per-seed structure-mean D = %+.3f" % (st, med))
    out("    median D < 0 on %d/3 structures -> collapse %s" % (neg, "REPLICATES" if neg >= 2 else "does not replicate"))

out("\n== ANOMALIES ==")
for a in anomalies:
    out("  -", a)
if not anomalies:
    out("  none")
