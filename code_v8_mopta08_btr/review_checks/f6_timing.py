"""Adversarial re-timing of F6. Usage: python f6_timing.py DEVICE REPEATS D:NCMP [D:NCMP ...]
Same layout as the report (2 fresh points per comparison, logit, default kernel, construct + fit_gpytorch_mll), own script,
different seed per repeat, one warm-up fit (n_cmp=20) that is not counted."""
import sys, time, warnings; warnings.filterwarnings("ignore")
import numpy as np, torch
from botorch.fit import fit_gpytorch_mll
from botorch.models.likelihoods.pairwise import PairwiseLogitLikelihood
from botorch.models.pairwise_gp import PairwiseGP, PairwiseLaplaceMarginalLogLikelihood
torch.set_num_threads(4)
dev, reps = sys.argv[1], int(sys.argv[2])
def one(d, n_cmp, seed):
    g = torch.Generator().manual_seed(seed); np.random.seed(seed)
    X = torch.rand(2 * n_cmp, d, dtype=torch.double, generator=g).to(dev)
    U = 3 * torch.sin(3 * X[:, :3]).sum(-1) + X[:, 3:].sum(-1) / d
    idx = torch.arange(2 * n_cmp, device=dev).view(n_cmp, 2)
    win = (torch.rand(n_cmp, dtype=torch.double, generator=g).to(dev) < torch.sigmoid(U[idx[:, 0]] - U[idx[:, 1]]))
    comps = torch.where(win.unsqueeze(-1), idx, idx.flip(-1))
    t0 = time.perf_counter()
    m = PairwiseGP(X, comps, likelihood=PairwiseLogitLikelihood())
    fit_gpytorch_mll(PairwiseLaplaceMarginalLogLikelihood(m.likelihood, m))
    if dev == "cuda": torch.cuda.synchronize()
    return time.perf_counter() - t0
one(10, 20, 0)
for spec in sys.argv[3:]:
    d, n = map(int, spec.split(":"))
    ts = [one(d, n, 1000 + r) for r in range(reps)]
    print(f"RESULT device={dev} threads={torch.get_num_threads()} d={d} n_cmp={n} n_pts={2*n} total_fit_s per repeat={[round(t, 2) for t in ts]} "
          f"min={min(ts):.2f} median={sorted(ts)[len(ts)//2]:.2f} max={max(ts):.2f}", flush=True)
