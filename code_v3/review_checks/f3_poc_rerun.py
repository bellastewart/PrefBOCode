"""Adversarial rerun of F3 (offset-mean PairwiseGP vs no-offset). Own data generation, new seeds, three functions.
Usage: python f3_poc_rerun.py FUNC SEED0 NSEEDS   (FUNC in poc|smooth|d4)"""
import sys, warnings; warnings.filterwarnings("ignore")
import numpy as np, torch
torch.set_num_threads(4)
from botorch.fit import fit_gpytorch_mll
from botorch.models.likelihoods.pairwise import PairwiseLogitLikelihood
from botorch.models.pairwise_gp import PairwiseGP, PairwiseLaplaceMarginalLogLikelihood
from gpytorch.means import Mean
sys.path.insert(0, "/global/u2/i/istewart/prefBO/code/review_checks")
from f1_laplace_independent_lib import np_laplace, np_predict

CALLS = {"n": 0}
class OffsetMean(Mean):
    def __init__(self, fn): super().__init__(); self.fn = fn
    def forward(self, x): return self.fn(x)
class OffsetMLL(PairwiseLaplaceMarginalLogLikelihood):  # PoC version, verbatim, plus a call counter
    def forward(self, post, comp):
        CALLS["n"] += 1
        m = self.model; f = post.mean.squeeze(-1); mu = m._prior_mean(m.transform_inputs(m.datapoints))
        wrong = 0.5 * (f.unsqueeze(-2) @ torch.cholesky_solve(f.unsqueeze(-1), m.covar_chol)).squeeze()
        r = f - mu; right = 0.5 * (r.unsqueeze(-2) @ torch.cholesky_solve(r.unsqueeze(-1), m.covar_chol)).squeeze()
        return super().forward(post, comp) + wrong - right

def fit(X, comps, offset=None, mode="fit"):
    """mode: fit (corrected MLL if offset), stock (stock MLL even with offset), fixed (default hyperparameters)."""
    model = PairwiseGP(X, comps, likelihood=PairwiseLogitLikelihood())
    if offset is not None:
        model.mean_module = OffsetMean(offset); model._x0 = None
        model._update(model.transform_inputs(model.datapoints))
    if mode != "fixed":
        cls = OffsetMLL if (offset is not None and mode == "fit") else PairwiseLaplaceMarginalLogLikelihood
        fit_gpytorch_mll(cls(model.likelihood, model))
    return model.eval()

FUNCS = {
    # the PoC's function (rough, large offset; smooth bump a)
    "poc": (2, lambda x: 2.0 * torch.exp(-8 * ((x[..., 0] - 0.3) ** 2 + (x[..., 1] - 0.6) ** 2)),
            lambda x: 2.0 * torch.sin(9 * x[..., 0]) * torch.cos(7 * x[..., 1]) + 3 * (x[..., 0] - x[..., 1]) ** 2),
    # adversarial: smooth, easy offset; a is the rougher part
    "smooth": (2, lambda x: 1.0 * torch.sin(6 * x[..., 0]) * torch.cos(5 * x[..., 1]),
               lambda x: 1.5 * (x[..., 0] + x[..., 1]) - 1.5),
    # 4-D
    "d4": (4, lambda x: 1.5 * torch.exp(-6 * ((x - 0.4) ** 2).sum(-1)) - 0.8 * x[..., 0] * x[..., 3],
           lambda x: 3 * torch.cos(4 * x[..., 0]) * x[..., 1] + 8 * (x[..., 2] - 0.5) ** 2 - x[..., 3]),
}
def cerr(est, tru): e = (est - est.mean()) - (tru - tru.mean()); return e.pow(2).mean().sqrt().item()

name, seed0, nseeds = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
d, a_true, offset = FUNCS[name]
Xt = torch.rand(2000, d, dtype=torch.double, generator=torch.Generator().manual_seed(424242))  # held-out random test set
at, ot = a_true(Xt), offset(Xt)
print(f"FUNC={name} d={d}: sd(a)={at.std():.3f} sd(offset)={ot.std():.3f} on 2000 uniform test points; seeds {seed0}..{seed0+nseeds-1}")
cols = ["offset_fit", "nooffset_fit_subtract", "a=0", "offset_fixedhyp", "nooffset_fixedhyp_subtract", "offset_STOCKmll"]
for n_pts, n_cmp in [(30, 60), (60, 150)]:
    res, chk = [], []
    for seed in range(seed0, seed0 + nseeds):
        g = torch.Generator().manual_seed(seed); np.random.seed(seed); torch.manual_seed(seed)
        X = torch.rand(n_pts, d, dtype=torch.double, generator=g); U = offset(X) + a_true(X)
        idx = torch.stack([torch.randperm(n_pts, generator=g)[:2] for _ in range(n_cmp)])
        win = torch.rand(n_cmp, dtype=torch.double, generator=g) < torch.sigmoid(U[idx[:, 0]] - U[idx[:, 1]])
        comps = torch.where(win.unsqueeze(-1), idx, idx.flip(-1))
        assert (idx[:, 0] != idx[:, 1]).all()
        row = []
        c0 = CALLS["n"]; m = fit(X, comps, offset); ncalls = CALLS["n"] - c0
        with torch.no_grad(): pm = m.posterior(Xt).mean.squeeze(-1)
        row.append(cerr(pm - ot, at))
        # independent check of the fitted model's posterior mean at its fitted hyperparameters
        ls = m.covar_module.base_kernel.lengthscale.detach().numpy().ravel(); os_ = m.covar_module.outputscale.item()
        L = np_laplace(X.numpy(), comps.numpy(), offset(X).numpy(), ls, os_)
        nmn, _ = np_predict(Xt.numpy()[:200], X.numpy(), ot.numpy()[:200], L, ls, os_)
        chk.append((np.abs(nmn - pm.numpy()[:200]).max(), ncalls, float(ls.min()), os_))
        m2 = fit(X, comps, None)
        with torch.no_grad(): row.append(cerr(m2.posterior(Xt).mean.squeeze(-1) - ot, at))
        row.append(cerr(torch.zeros_like(at), at))
        for off_, mode in [(offset, "fixed"), (None, "fixed"), (offset, "stock")]:
            try:
                mm = fit(X, comps, off_, mode)
                with torch.no_grad(): row.append(cerr(mm.posterior(Xt).mean.squeeze(-1) - ot, at))
            except Exception as ex:
                row.append(float("nan"))
        res.append(row)
    r = np.array(res)
    print(f"\n n_pts={n_pts} n_cmp={n_cmp}  centered RMSE of a_hat (2000 random test points), mean (sd) over {nseeds} seeds")
    for k, c in enumerate(cols):
        print(f"   {c:28s} {np.nanmean(r[:, k]):.3f} ({np.nanstd(r[:, k], ddof=1):.3f})  per-seed {np.round(r[:, k], 3).tolist()}")
    print(f"   wins: offset_fit < nooffset_fit_subtract in {(r[:,0]<r[:,1]).sum()}/{nseeds}; offset_fit < a=0 in {(r[:,0]<r[:,2]).sum()}/{nseeds}; "
          f"offset_fixedhyp < a=0 in {(r[:,3]<r[:,2]).sum()}/{nseeds}; offset_fit < offset_fixedhyp in {(r[:,0]<r[:,3]).sum()}/{nseeds}; "
          f"offset_fit < offset_STOCKmll in {(r[:,0]<r[:,5]).sum()}/{nseeds}")
    print(f"   check: max |BoTorch post mean - numpy Laplace| at fitted hyp over seeds = {max(c[0] for c in chk):.2e}; "
          f"OffsetMLL.forward calls per fit min={min(c[1] for c in chk)}; fitted min-lengthscale range {min(c[2] for c in chk):.3f}-{max(c[2] for c in chk):.3f}; "
          f"outputscale range {min(c[3] for c in chk):.2f}-{max(c[3] for c in chk):.2f}")
