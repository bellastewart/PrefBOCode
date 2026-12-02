import glob, json, numpy as np
for lam in (0, 1):
    fs = sorted(glob.glob(f"/pscratch/sd/i/istewart/prefbo_runs/wave1/RE37_*lam{lam}_*__pbo_eubo__b100__s*.json"))
    X = np.array([json.load(open(f))["final"]["x_rec"] for f in fs])
    corner = ((X < 1e-6) | (X > 1 - 1e-6)).all(1)
    print(f"wave-1 RE37 pbo_eubo lam={lam}: {len(fs)} runs, final recommendation is an exact cube corner in {int(corner.sum())}; recs:", np.round(X, 2).tolist())
