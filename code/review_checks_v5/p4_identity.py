"""Query-by-query comparison of pairs of logs of the same task/method/seed."""
import json, sys, numpy as np
def cmp(f1, f2):
    A, B = json.load(open(f1)), json.load(open(f2))
    qa, qb = A["queries"], B["queries"]; n = min(len(qa), len(qb)); first = None; md = 0.0
    for i in range(n):
        a, b = qa[i], qb[i]
        if a["type"] != b["type"] or a.get("label") != b.get("label"): first = i; break
        for k in ("x", "x1", "x2", "y", "y1", "y2"):
            if a.get(k) is not None and b.get(k) is not None:
                md = max(md, float(np.abs(np.array(a[k]) - np.array(b[k])).max()))
    ra = [c["regret"] for c in A["checkpoints"]]; rb = [c["regret"] for c in B["checkpoints"]]
    print(f"{A['method']['name']} d={A['task']['lift_d']} s{A['seed']}: codes {A['code_version'][:6]} vs {B['code_version'][:6]}; n_queries {len(qa)}/{len(qb)}; first type/label mismatch: {first}; max |coord diff| {md:.2e}; max |checkpoint regret diff| {max(abs(x-y) for x,y in zip(ra,rb)):.2e}; schedule equal: {A['schedule']==B['schedule']}")
R = "/global/u2/i/istewart/prefBO/results_v5/"; N = "/pscratch/sd/i/istewart/prefbo_runs/v5_R3_dev/"
for a, b in [(R+"debug_r3/RE37_chebyshev_bump_lam3.14_L20_07fd2a__ours_v3__b100__s0.json", R+"dev_r1/RE37_chebyshev_bump_lam3.14_L20_07fd2a__ours_v3__b100__s0.json"),
             (R+"debug_r3/RE37_chebyshev_bump_lam3.14_L20_07fd2a__pbo_v3__b100__s0.json", R+"dev_r1/RE37_chebyshev_bump_lam3.14_L20_07fd2a__pbo_v3__b100__s0.json"),
             (R+"debug_r3/RE37_chebyshev_bump_lam3.12_L50_3231d8__ours_v3_knownS__b100__s0.json", N+"RE37_chebyshev_bump_lam3.12_L50_3231d8__ours_v3_knownS__b100__s0.json"),
             (R+"debug_r3/RE37_chebyshev_bump_lam3.12_L50_3231d8__pbo_v3_knownS__b100__s0.json", N+"RE37_chebyshev_bump_lam3.12_L50_3231d8__pbo_v3_knownS__b100__s0.json"),
             (R+"debug_r3/RE37_chebyshev_bump_lam3.12_L50_3231d8__ours_v3_sparse__b100__s0.json", N+"RE37_chebyshev_bump_lam3.12_L50_3231d8__ours_v3_sparse__b100__s0.json")] + [tuple(sys.argv[1:3])] * (len(sys.argv) > 2):
    cmp(a, b)
