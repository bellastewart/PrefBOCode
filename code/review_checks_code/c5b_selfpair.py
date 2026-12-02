"""Reproduce the wave-1 crash 'size of tensor a (42) must match the size of tensor b (43)': a comparison whose two
points coincide within PairwiseGP's consolidate_atol (1e-4)."""
import sys, warnings
import numpy as np, torch
sys.path.insert(0, ".")
import pmpbo
from pmpbo import models as M
warnings.simplefilter("ignore")
torch.manual_seed(0); np.random.seed(0)
X = torch.rand(8, 3, dtype=torch.double)
comps = torch.tensor([[0, 1], [2, 3], [4, 5], [6, 7]])
m = M.fit_pairwise(X, comps)
print("distinct points: OK, n datapoints", m.datapoints.shape[0])
for eps in (1e-3, 5e-5, 0.0):
    X2 = X.clone(); X2[7] = X2[6] + eps
    try:
        m = M.fit_pairwise(X2, comps)
        print(f"pair (6,7) separated by {eps:g} per coordinate: OK, consolidated datapoints {m.datapoints.shape[0]}")
    except Exception as e:  # noqa: BLE001
        print(f"pair (6,7) separated by {eps:g} per coordinate: {type(e).__name__}: {str(e)[:110]}")
