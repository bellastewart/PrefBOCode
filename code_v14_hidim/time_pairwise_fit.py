"""Rough wall time of a PairwiseGP (logit, Laplace) fit. Usage: python time_pairwise_fit.py DEVICE D N_CMP [N_CMP ...]
Worst-case data layout for a PBO run: every comparison uses two fresh designs, so n_points = 2 * n_comparisons.
Single run per config (seed 0); reports construct+hyperparameter-fit time and one posterior call on 1000 points."""
import sys
import time
import warnings

warnings.filterwarnings("ignore")
import torch
from botorch.fit import fit_gpytorch_mll
from botorch.models.likelihoods.pairwise import PairwiseLogitLikelihood
from botorch.models.pairwise_gp import PairwiseGP, PairwiseLaplaceMarginalLogLikelihood

dev, d = sys.argv[1], int(sys.argv[2])
torch.set_num_threads(4)
if dev == "cuda":  # warm up CUDA so init is not charged to the first config
    torch.linalg.cholesky(torch.eye(8, dtype=torch.double, device="cuda"))
for n_cmp in map(int, sys.argv[3:]):
    torch.manual_seed(0)
    X = torch.rand(2 * n_cmp, d, dtype=torch.double, device=dev)
    U = 3 * torch.sin(3 * X[:, :3]).sum(-1) + X[:, 3:].sum(-1) / d  # arbitrary smooth utility
    idx = torch.arange(2 * n_cmp, device=dev).view(n_cmp, 2)
    win = torch.rand(n_cmp, dtype=torch.double, device=dev) < torch.sigmoid(U[idx[:, 0]] - U[idx[:, 1]])
    comps = torch.where(win.unsqueeze(-1), idx, idx.flip(-1))
    t0 = time.perf_counter()
    model = PairwiseGP(X, comps, likelihood=PairwiseLogitLikelihood())
    t1 = time.perf_counter()
    fit_gpytorch_mll(PairwiseLaplaceMarginalLogLikelihood(model.likelihood, model))
    if dev == "cuda":
        torch.cuda.synchronize()
    t2 = time.perf_counter()
    model.eval()
    with torch.no_grad():
        model.posterior(torch.rand(1000, d, dtype=torch.double, device=dev)).mean
    if dev == "cuda":
        torch.cuda.synchronize()
    t3 = time.perf_counter()
    print(f"RESULT device={dev} d={d} n_cmp={n_cmp} n_pts={2 * n_cmp} construct_s={t1 - t0:.2f} fit_s={t2 - t1:.2f} "
          f"total_fit_s={t2 - t0:.2f} posterior1000_s={t3 - t2:.3f}", flush=True)
