"""PoC: PairwiseGP for a(x) when comparisons follow sigma(U(x)-U(x')), U = o(x) + a(x), o = g(h(x)) known.
Trick: PairwiseGP hardcodes ConstantMean, but every use goes through self.mean_module, so we swap it for a
fixed-offset mean (latent f = U ~ GP(o, k)  <=>  a = f - o ~ GP(0, k)). The stock Laplace MLL ignores the
prior mean in its 0.5 f^T K^-1 f term, so OffsetMLL corrects that. Logit (Bradley-Terry) likelihood throughout."""
import warnings; warnings.filterwarnings("ignore")
import torch
from botorch.fit import fit_gpytorch_mll
from botorch.models.likelihoods.pairwise import PairwiseLogitLikelihood
from botorch.models.pairwise_gp import PairwiseGP, PairwiseLaplaceMarginalLogLikelihood
from gpytorch.means import Mean

class OffsetMean(Mean):
    def __init__(self, fn): super().__init__(); self.fn = fn
    def forward(self, x): return self.fn(x)

class OffsetMLL(PairwiseLaplaceMarginalLogLikelihood):
    def forward(self, post, comp):
        m = self.model; f = post.mean.squeeze(-1); mu = m._prior_mean(m.transform_inputs(m.datapoints))
        wrong = 0.5 * (f.unsqueeze(-2) @ torch.cholesky_solve(f.unsqueeze(-1), m.covar_chol)).squeeze()
        r = f - mu; right = 0.5 * (r.unsqueeze(-2) @ torch.cholesky_solve(r.unsqueeze(-1), m.covar_chol)).squeeze()
        return super().forward(post, comp) + wrong - right  # exact unless the stock clamp(min=0) is active

def fit(X, comps, offset=None):
    model = PairwiseGP(X, comps, likelihood=PairwiseLogitLikelihood())
    if offset is not None:
        model.mean_module = OffsetMean(offset); model._x0 = None
        model._update(model.transform_inputs(model.datapoints))  # redo MAP under the new prior mean
    mll = (OffsetMLL if offset is not None else PairwiseLaplaceMarginalLogLikelihood)(model.likelihood, model)
    fit_gpytorch_mll(mll); return model.eval()

def a_true(x): return 2.0 * torch.exp(-8 * ((x[..., 0] - 0.3) ** 2 + (x[..., 1] - 0.6) ** 2))   # smooth unmeasured part
def offset(x): return 2.0 * torch.sin(9 * x[..., 0]) * torch.cos(7 * x[..., 1]) + 3 * (x[..., 0] - x[..., 1]) ** 2  # g(h(x))
def cerr(est, tru): e = (est - est.mean()) - (tru - tru.mean()); return e.pow(2).mean().sqrt().item()  # RMSE up to a constant

g = torch.linspace(0, 1, 25, dtype=torch.double); Xt = torch.cartesian_prod(g, g)
for n_pts, n_cmp in [(30, 60), (60, 150)]:
    res = []
    for seed in range(5):
        torch.manual_seed(seed)
        X = torch.rand(n_pts, 2, dtype=torch.double); U = offset(X) + a_true(X)
        idx = torch.stack([torch.randperm(n_pts)[:2] for _ in range(n_cmp)])
        win = torch.rand(n_cmp, dtype=torch.double) < torch.sigmoid(U[idx[:, 0]] - U[idx[:, 1]])  # Bradley-Terry labels
        comps = torch.where(win.unsqueeze(-1), idx, idx.flip(-1))
        m_off, m_no = fit(X, comps, offset), fit(X, comps)
        with torch.no_grad():
            a_off = m_off.posterior(Xt).mean.squeeze(-1) - offset(Xt)   # offset-mean model
            a_no = m_no.posterior(Xt).mean.squeeze(-1) - offset(Xt)     # no-offset model, known offset subtracted post hoc
            a_raw = m_no.posterior(Xt).mean.squeeze(-1)                 # no-offset model read naively as a(x)
        res.append([cerr(a_off, a_true(Xt)), cerr(a_no, a_true(Xt)), cerr(a_raw, a_true(Xt)), cerr(torch.zeros(len(Xt)), a_true(Xt))])
    r = torch.tensor(res)
    print(f"n_pts={n_pts} n_cmp={n_cmp} centered RMSE of a_hat on 25x25 grid, mean (sd) over 5 seeds:")
    for k, name in enumerate(["offset-mean PairwiseGP", "no-offset fit, offset subtracted", "no-offset fit, raw", "predict a=0 (reference)"]):
        print(f"  {name:34s} {r[:, k].mean():.3f} ({r[:, k].std():.3f})   per-seed {[round(v, 3) for v in r[:, k].tolist()]}")
