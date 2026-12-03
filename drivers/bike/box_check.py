"""BIKE step 2a (prefbo env, compute node; no bikebench import): choose the box half-width w.
Rule (frozen in PLAN.md before running): box_j = [max(q01_j, ref_j - w (q99_j - q01_j)), min(q99_j, ref_j + w (q99_j - q01_j))];
w = the largest value in {0.05, 0.1, 0.15, 0.2, 0.3} such that >= 90 % of a scrambled Sobol sample (2^14 points, seed
20261202) of the box passes all 31 geometric checks AND the validity model (<= 0). Safety factors are NOT part of this rule."""
import json, hashlib
import numpy as np, torch
from torch.quasirandom import SobolEngine
D = "/pscratch/sd/i/istewart/prefbo_runs/external/bikebench/export"
spec = json.load(open(f"{D}/bike_spec.json"))
assert hashlib.sha256(open(spec["file"], "rb").read()).hexdigest() == spec["sha256"]
m = torch.jit.load(spec["file"])
q01, q99, ref = (np.array(spec[k]) for k in ("q01", "q99", "ref_values"))
d = len(ref); names = spec["output_names"]
X = SobolEngine(d, scramble=True, seed=20261202).draw(2**14).double()
out = {}
for w in [0.05, 0.1, 0.15, 0.2, 0.3]:
    lb = np.maximum(q01, ref - w * (q99 - q01)); ub = np.minimum(q99, ref + w * (q99 - q01))
    Z = torch.tensor(lb) + torch.tensor(ub - lb) * X
    with torch.no_grad():
        Y = torch.cat([m(c.float()) for c in Z.split(4096)]).double().numpy()
    geom = (Y[:, 8:] <= 0).all(1); val = Y[:, 7] <= 0; sf = (Y[:, 4:6] <= 0).all(1)
    r = dict(w=w, geom=geom.mean(), validity=val.mean(), geom_and_validity=(geom & val).mean(), sf_ge_1=sf.mean(),
             all=(geom & val & sf).mean(), n=len(Y), n_one_sided=int(((lb == q01) | (ub == q99)).sum()),
             per_check_fail={names[8 + k]: float((Y[:, 8 + k] > 0).mean()) for k in range(31) if (Y[:, 8 + k] > 0).any()})
    out[w] = r
    print(json.dumps({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()}), flush=True)
ok = [w for w in out if out[w]["geom_and_validity"] >= 0.90]
w_star = max(ok) if ok else None
print("CHOSEN w =", w_star)
json.dump(dict(rule=__doc__, results={str(k): v for k, v in out.items()}, w=w_star, sobol_seed=20261202, n=2**14),
          open("/pscratch/sd/i/istewart/prefbo_runs/drivers/bike/box_check.json", "w"), indent=1, default=float)
