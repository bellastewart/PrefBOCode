"""Post-hoc comparisons for notes/44. Input: runs_posthoc.csv (from load.py). Output: stdout (-> stats.out), comparisons.csv.
Convention: Delta = regret(comparator) - regret(arm), in s; Delta > 0 means the ARM is better. Seeds paired.
Tests: exact one-sided Wilcoxon signed-rank (H1: Delta > 0) by full enumeration of the 2^n sign patterns (average ranks
for ties, zeros dropped); exact one-sided sign test. No project summariser used."""
import itertools, os, sys
import numpy as np, pandas as pd

OUT = os.path.dirname(os.path.abspath(__file__))
A = pd.read_csv(f"{OUT}/runs_posthoc.csv")
TESTS = []  # every test looked at, for the multiplicity count


def wilcoxon_greater(x):
    x = np.asarray(x, float); x = x[x != 0]; n = len(x)
    if n == 0: return 1.0
    r = pd.Series(np.abs(x)).rank().to_numpy(); obs = r[x > 0].sum()
    tot = 0; ge = 0
    for signs in itertools.product((0, 1), repeat=n):
        w = r[np.array(signs, bool)].sum(); tot += 1; ge += w >= obs - 1e-9
    return ge / tot


def sign_greater(x):
    from math import comb
    x = np.asarray(x); k = int((x > 0).sum()); n = int((x != 0).sum())
    return sum(comb(n, i) for i in range(k, n + 1)) / 2 ** n if n else 1.0


def table(block, cells, budget):
    """seed x (cell, method) regret table"""
    sub = A[(A.block == block)]
    sub = sub[sub.apply(lambda r: (r.problem, r.g, r.d) in cells, axis=1)]
    return sub.pivot_table(index="seed", columns=["problem", "g", "d", "method"], values=f"r{budget}")


def per_cell_delta(T, cells, arm, comp):
    """comp may be a method name or 'bestPBO:<m1>,<m2>,...' (best = lowest mean regret in that cell, post hoc)."""
    out = {}
    for c in cells:
        if comp.startswith("best:"):
            cand = comp[5:].split(",")
            means = {m: T[c + (m,)].mean() for m in cand}
            m = min(means, key=means.get)
        else:
            m = comp
        out[c] = (T[c + (m,)] - T[c + (arm,)], m)
    return out


def summarise(label, D, family, budget, record=True):
    D = np.asarray(D, float)
    m, se = D.mean(), D.std(ddof=1) / np.sqrt(len(D))
    p = wilcoxon_greater(D); ps = sign_greater(D)
    rec = dict(family=family, label=label, budget=budget, mean=m, se=se, median=np.median(D), wins=int((D > 0).sum()),
               losses=int((D < 0).sum()), p_wilcoxon=p, p_sign=ps)
    if record: TESTS.append(rec)
    return rec


def fmt(r):
    return (f"{r['label']:<62} n={r['budget']:<3} {r['mean']:+8.2f} ± {r['se']:5.2f}  med {r['median']:+7.2f}  "
            f"{r['wins']:>2}/{r['losses']:<2}  pW {r['p_wilcoxon']:.3f}  pSign {r['p_sign']:.3f}")


# ----------------------------------------------------------------------------------------------- trusses
T3 = [("TRUSS25", "chebyshev", "nat"), ("TRUSS72", "chebyshev", "nat"), ("TRUSS120", "chebyshev", "nat")]
TG = [("TRUSS25g", "chebyshev", "nat"), ("TRUSS72g", "chebyshev", "nat")]
TT = [("TRUSS72", "target_then_min", "nat"), ("TRUSS120", "target_then_min", "nat")]
ALL7 = T3 + TG + TT
PBO_ALL = "best:pbo_v3,pbo_v2_beta1,pbo_v3_knownS"
PBO_NOT = "best:pbo_v3,pbo_v2_beta1"
COMPS = {
    # arm: [(comparator, label)]
    "sim_design_composite_v3_knownS": [("pbo_v3_knownS", "matched PBO (pbo_v3_knownS)"), (PBO_ALL, "best PBO per cell (any)"),
                                        ("ours_v3_knownS", "ours_v3_knownS")],
    "sim_design_composite_v3": [("pbo_v3", "matched PBO (pbo_v3)"), (PBO_NOT, "best not-told PBO per cell"),
                                 ("pbo_v3_knownS", "PBO told S (pbo_v3_knownS)"), (PBO_ALL, "best PBO per cell (any)"),
                                 ("ours_v3_knownS", "ours_v3_knownS")],
    # reference arms WITH outcome comparisons (the referee's table lists them); not part of the no-OC question
    "ours_v3": [("pbo_v3", "matched PBO (pbo_v3)"), ("pbo_v3_knownS", "PBO told S (pbo_v3_knownS)"), (PBO_ALL, "best PBO per cell (any)")],
    "ours_v2_beta1": [("pbo_v2_beta1", "matched PBO (pbo_v2_beta1)"), ("pbo_v3_knownS", "PBO told S"), (PBO_ALL, "best PBO per cell (any)")],
    "ours_v3_knownS": [("pbo_v3_knownS", "matched PBO (pbo_v3_knownS) [=registered D]"), (PBO_ALL, "best PBO per cell (any)")],
}
NOOC = {"sim_design_composite_v3_knownS", "sim_design_composite_v3"}
rows = []
print("=" * 30, "TRUSSES (block C). Delta = comparator - arm, s; >0 arm better")
for budget in (20, 100):
    T = table("C", ALL7, budget)
    print(f"\n######## budget n = {budget}")
    print("cell means (s):")
    meth = sorted(set(k[3] for k in T.columns))
    for c in ALL7:
        print("  ", c[0], c[1][:5], "  ".join(f"{m.replace('sim_design_composite','sdc')}={T[c + (m,)].mean():.2f}" for m in meth))
    for arm, comps in COMPS.items():
        fam = "trussNoOC" if arm in NOOC else "trussRef"
        print(f"\n--- arm {arm}  ({'NO outcome comparisons' if arm in NOOC else 'uses outcome comparisons'})")
        for comp, lab in comps:
            d = per_cell_delta(T, ALL7, arm, comp)
            for name, cells in (("POOL3 ungrouped cheb (registered pool)", T3), ("POOL5 all primary cheb", T3 + TG),
                                ("POOL2 ttm (secondary)", TT)):
                D = np.mean([d[c][0].to_numpy() for c in cells], axis=0)
                r = summarise(f"{arm[:22]} vs {lab} | {name}", D, fam, budget); print(fmt(r)); rows.append(r)
                if name.startswith("POOL3"):
                    # problem-level spread and leave-one-out
                    pm = {c[0]: d[c][0].mean() for c in cells}
                    loo = {k: np.mean([d[c][0].to_numpy() for c in cells if c[0] != k], axis=0).mean() for k in pm}
                    print("      per problem:", ", ".join(f"{k} {v:+.2f}" for k, v in pm.items()),
                          "| LOO pooled:", ", ".join(f"-{k} {v:+.2f}" for k, v in loo.items()),
                          f"| problem-level sd {np.std(list(pm.values()), ddof=1):.2f}")
            for c in ALL7:
                dd, m = d[c]
                r = summarise(f"   {c[0]} {c[1][:5]} vs {m}", dd.to_numpy(), fam + "_cell", budget)
                print(fmt(r)); rows.append(r)

# ----------------------------------------------------------------------------------------------- held-out lifted
print("\n" + "=" * 30, "HELD-OUT (v5_heldout_knownS). Delta = comparator - arm; >0 arm better")
H = A[A.block == "H"]
cellsH = sorted(set(zip(H.problem, H.g, H.d)))
for budget in (20, 100):
    T = table("H", cellsH, budget)
    print(f"\n######## budget n = {budget}")
    for arm, comp in [("sim_design_composite_v3_knownS", "ours_v3_knownS"), ("sim_design_composite_v3_knownS", "pbo_v3_knownS"),
                      ("ours_v3_knownS", "pbo_v3_knownS"), ("sim_design_composite_v3", "ours_v3"), ("sim_design_composite_v3", "pbo_v3")]:
        print(f"--- {arm} vs {comp}")
        for dl in ("nat", "10", "20", "50"):
            cs = [c for c in cellsH if c[2] == dl]
            D = np.mean([(T[c + (comp,)] - T[c + (arm,)]).to_numpy() for c in cs], axis=0)
            r = summarise(f"{arm[:22]} vs {comp} | d={dl} ({len(cs)} problems)", D, "heldout", budget); print(fmt(r))
            print("      per problem:", ", ".join(f"{c[0]} {(T[c + (comp,)] - T[c + (arm,)]).mean():+.2f}" for c in cs))
        cs = [c for c in cellsH if c[2] in ("20", "50")]
        D = np.mean([(T[c + (comp,)] - T[c + (arm,)]).to_numpy() for c in cs], axis=0)
        r = summarise(f"{arm[:22]} vs {comp} | d>=20 ({len(cs)} cells)", D, "heldout", budget); print(fmt(r))

# block B (BOPE problems, native d) and breadth (native, other g): sdc_knownS vs ours_knownS
for blk, nm in (("B", "block B (BOPE problems + bump, native d)"), ("BR", "breadth (native d, other g)")):
    S = A[A.block == blk]; cs = sorted(set(zip(S.problem, S.g, S.d)))
    for budget in (20, 100):
        T = table(blk, cs, budget)
        for arm, comp in [("sim_design_composite_v3_knownS", "ours_v3_knownS"), ("sim_design_composite_v3_knownS", "pbo_v3_knownS")]:
            D = np.mean([(T[c + (comp,)] - T[c + (arm,)]).to_numpy() for c in cs], axis=0)
            r = summarise(f"{nm}: {arm[:22]} vs {comp} ({len(cs)} cells)", D, "other", budget); print(fmt(r))
            print("      per cell:", ", ".join(f"{c[0]}/{c[1][:6]} {(T[c + (comp,)] - T[c + (arm,)]).mean():+.2f}" for c in cs))

# ----------------------------------------------------------------------------------------------- multiplicity
R = pd.DataFrame(TESTS); R.to_csv(f"{OUT}/comparisons.csv", index=False)
print("\n" + "=" * 30, "MULTIPLICITY")
print(R.groupby("family").size())
for fam in ("trussNoOC",):
    F = R[R.family == fam].copy(); m = len(F)
    F = F.sort_values("p_wilcoxon").reset_index(drop=True)
    F["holm"] = np.maximum.accumulate([min(1, (m - i) * p) for i, p in enumerate(F.p_wilcoxon)])
    print(f"\nfamily {fam}: {m} pooled tests (no-OC arms x comparators x 3 pools x 2 budgets). Smallest Holm-adjusted:")
    print(F[["label", "budget", "mean", "se", "wins", "p_wilcoxon", "holm"]].head(12).to_string())
    cf = R[R.family.isin(["trussNoOC", "trussNoOC_cell"])]; print(f"incl. per-cell tests: {len(cf)}; Bonferroni threshold 0.05/{len(cf)} = {0.05/len(cf):.5f}; min attainable p (n=10) = {1/1024:.5f}")
print(f"\nall tests in this script: {len(R)}")
