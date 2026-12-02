import json, glob, os, math
import numpy as np
def se(v): v = np.asarray(v, float); return v.std(ddof=1) / math.sqrt(len(v)) if len(v) > 1 else float("nan")
E5 = "/pscratch/sd/i/istewart/prefbo_runs/v2_E5_da2"
for kind in ("ours_v2", "pbo_v2"):
    rows = []
    for f in sorted(glob.glob(f"maxiter200/{kind}_beta1__L20__s*.json")):
        s = int(f.split("__s")[1][:-5]); A = json.load(open(f))
        g = glob.glob(f"{E5}/RE37_chebyshev_bump_lam2_L20_*__{kind}_beta1__b150__s{s}.json")
        if not g: continue
        B = json.load(open(g[0]))
        lim = lambda L: sum(v for k, v in L["fit_status"].items() if k.startswith("not_converged"))
        at = lambda L, n: next(c["regret"] for c in L["checkpoints"] if c["n_human"] == n)
        rows.append((s, at(A, 60), at(B, 60), at(A, 150), at(B, 150), lim(A), lim(B), A["queries"] == B["queries"]))
        print(f"  {kind} seed {s}: maxiter200 regret@60 {at(A,60):.4f} @150 {at(A,150):.4f} (iter-limit events {lim(A)}) | node maxiter60 @60 {at(B,60):.4f} @150 {at(B,150):.4f} (events {lim(B)}) | identical queries {A['queries']==B['queries']}")
    if len(rows) > 1:
        r = np.array([x[1:5] for x in rows])
        print(f"{kind}: maxiter200 − maxiter60: @60 {np.mean(r[:,0]-r[:,1]):+.4f} ± {se(r[:,0]-r[:,1]):.4f}; @150 {np.mean(r[:,2]-r[:,3]):+.4f} ± {se(r[:,2]-r[:,3]):.4f} (n={len(rows)})")
