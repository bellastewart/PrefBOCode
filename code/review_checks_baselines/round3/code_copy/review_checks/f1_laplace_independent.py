"""Adversarial check of F1/F2: independent numpy Laplace (logit pairwise GP with prior mean) vs BoTorch PairwiseGP
with swapped mean_module. Fixed hyperparameters. No code from code/poc_* is imported (OffsetMLL is re-typed verbatim
from the PoC as the object under test; pmpbo.models.OffsetLaplaceMLL is imported read-only)."""
import sys, warnings; warnings.filterwarnings("ignore")
import numpy as np, torch
torch.set_num_threads(4)
from botorch.models.likelihoods.pairwise import PairwiseLogitLikelihood, PairwiseProbitLikelihood
from botorch.models.pairwise_gp import PairwiseGP, PairwiseLaplaceMarginalLogLikelihood
from gpytorch.means import Mean
sys.path.insert(0, "/global/u2/i/istewart/prefBO/code")
from pmpbo.models import OffsetLaplaceMLL as PmpboMLL

class OffsetMean(Mean):
    def __init__(self, fn): super().__init__(); self.fn = fn
    def forward(self, x): return self.fn(x)

class PocOffsetMLL(PairwiseLaplaceMarginalLogLikelihood):  # verbatim from code/poc_offset_pairwise.py
    def forward(self, post, comp):
        m = self.model; f = post.mean.squeeze(-1); mu = m._prior_mean(m.transform_inputs(m.datapoints))
        wrong = 0.5 * (f.unsqueeze(-2) @ torch.cholesky_solve(f.unsqueeze(-1), m.covar_chol)).squeeze()
        r = f - mu; right = 0.5 * (r.unsqueeze(-2) @ torch.cholesky_solve(r.unsqueeze(-1), m.covar_chol)).squeeze()
        return super().forward(post, comp) + wrong - right

# ---------------- independent numpy implementation ----------------
def np_kernel(A, B, ls, os_):
    d2 = (((A[:, None, :] - B[None, :, :]) / ls) ** 2).sum(-1)
    return os_ * np.exp(-0.5 * d2)
def sig(z): return 1.0 / (1.0 + np.exp(-z))
def np_laplace(X, comps, mu, ls, os_, iters=200, tol=1e-13):
    """Mode of sum_k log sig(f_w - f_l) - 0.5 (f-mu)^T K^-1 (f-mu); never inverts K (Rasmussen-Williams style)."""
    n = len(X); K = np_kernel(X, X, ls, os_)
    D = np.zeros((len(comps), n)); D[np.arange(len(comps)), comps[:, 0]] = 1; D[np.arange(len(comps)), comps[:, 1]] = -1
    f = mu.copy()
    for it in range(iters):
        z = D @ f; g = D.T @ (1 - sig(z)); W = D.T @ ((sig(z) * (1 - sig(z)))[:, None] * D)
        f_new = mu + K @ np.linalg.solve(np.eye(n) + W @ K, W @ (f - mu) + g)
        done = np.abs(f_new - f).max() < tol; f = f_new
        if done: break
    z = D @ f; g = D.T @ (1 - sig(z)); W = D.T @ ((sig(z) * (1 - sig(z)))[:, None] * D)
    loglik = -np.log1p(np.exp(-z)).sum()
    quad = 0.5 * g @ (f - mu)            # at the mode K^-1 (f-mu) = g
    logdet = np.linalg.slogdet(np.eye(n) + K @ W)[1]
    return dict(f=f, g=g, W=W, K=K, mll=loglik - quad - 0.5 * logdet, loglik=loglik, quad=quad, logdet=logdet, it=it,
                stat=np.abs(f - mu - K @ g).max())
def np_predict(Xs, X, mu_s, L, ls, os_):
    ks = np_kernel(Xs, X, ls, os_); n = len(X)
    mean = mu_s + ks @ L["g"]
    cov = np_kernel(Xs, Xs, ls, os_) - ks @ np.linalg.solve(np.eye(n) + L["W"] @ L["K"], L["W"] @ ks.T)
    return mean, np.diag(cov)

# ---------------- data ----------------
def a_true(x): return 2.0 * torch.exp(-8 * ((x[..., 0] - 0.3) ** 2 + (x[..., 1] - 0.6) ** 2))
def offset(x): return 2.0 * torch.sin(9 * x[..., 0]) * torch.cos(7 * x[..., 1]) + 3 * (x[..., 0] - x[..., 1]) ** 2
def make(seed, n_pts, n_cmp, off=offset):
    g = torch.Generator().manual_seed(seed)
    X = torch.rand(n_pts, 2, dtype=torch.double, generator=g); U = off(X) + a_true(X)
    idx = torch.stack([torch.randperm(n_pts, generator=g)[:2] for _ in range(n_cmp)])
    win = torch.rand(n_cmp, dtype=torch.double, generator=g) < torch.sigmoid(U[idx[:, 0]] - U[idx[:, 1]])
    return X, torch.where(win.unsqueeze(-1), idx, idx.flip(-1))
def build(X, comps, off, ls, os_, lik=None):
    m = PairwiseGP(X, comps, likelihood=lik or PairwiseLogitLikelihood())
    m.covar_module.base_kernel.lengthscale = torch.full((1, 2), ls, dtype=torch.double); m.covar_module.outputscale = os_
    if off is not None: m.mean_module = OffsetMean(off)
    m._x0 = None; m._update(m.transform_inputs(m.datapoints)); return m
def prior_lp(mll):
    return sum(p.log_prob(c(mod)).sum() for _, mod, p, c, _ in mll.named_priors()).item()
def mll_val(cls, m):
    m.train(); mll = cls(m.likelihood, m); v = mll(m(*m.train_inputs), m.train_targets); return v, mll

torch.manual_seed(0); np.random.seed(0)
print("=== A. fixed hyperparameters: BoTorch (mean_module swap) vs independent numpy Laplace ===")
Xs = torch.rand(40, 2, dtype=torch.double, generator=torch.Generator().manual_seed(999))
for seed, n_pts, n_cmp, ls, os_ in [(11, 30, 60, 0.30, 2.0), (12, 60, 150, 0.20, 1.0), (13, 25, 80, 0.50, 4.0)]:
    X, comps = make(seed, n_pts, n_cmp)
    L = np_laplace(X.numpy(), comps.numpy(), offset(X).numpy(), ls, os_)
    m = build(X, comps, offset, ls, os_)
    Kdiff = np.abs(m.covar.detach().numpy() - L["K"]).max()
    fdiff = np.abs(m.utility.detach().numpy() - L["f"]).max()
    v_stock, mllobj = mll_val(PairwiseLaplaceMarginalLogLikelihood, m); pl = prior_lp(mllobj)
    v_poc, _ = mll_val(PocOffsetMLL, m); v_pm, _ = mll_val(PmpboMLL, m)
    fdiff_tr = np.abs(m.utility.detach().numpy() - L["f"]).max()
    m.eval()
    with torch.no_grad(): post = m.posterior(Xs); pm = post.mean.squeeze(-1).numpy(); pv = post.variance.squeeze(-1).numpy()
    nm_, nv = np_predict(Xs.numpy(), X.numpy(), offset(Xs).numpy(), L, ls, os_)
    L0 = np_laplace(X.numpy(), comps.numpy(), np.zeros(n_pts), ls, os_)
    print(f"seed={seed} n={n_pts} m={n_cmp} ls={ls} os={os_}: numpy Newton its={L['it']} stationarity={L['stat']:.1e} "
          f"cond(K)={np.linalg.cond(L['K']):.1e}")
    print(f"  max|K_botorch-K_np|={Kdiff:.2e}  max|f_map diff|={fdiff:.2e} (after training-mode forward {fdiff_tr:.2e})  "
          f"max|f_map_np - f_map_np(zero mean)|={np.abs(L['f']-L0['f']).max():.2f}")
    print(f"  posterior mean max diff={np.abs(pm-nm_).max():.2e}  variance max diff={np.abs(pv-nv).max():.2e} (var range {nv.min():.3f}-{nv.max():.3f})")
    print(f"  MLL (hyperprior log-prob {pl:.4f} removed): numpy={L['mll']:.6f}  stock={v_stock.item()-pl:.6f}  "
          f"PoC OffsetMLL={v_poc.item()-pl:.6f}  pmpbo OffsetLaplaceMLL={v_pm.item()-pl:.6f}")
    print(f"     numpy parts: loglik={L['loglik']:.4f} quad={L['quad']:.4f} 0.5logdet={0.5*L['logdet']:.4f}; max logit at mode={np.abs(L['f'][comps[:,0]]-L['f'][comps[:,1]]).max():.2f}")

print("\n=== B. zero-mean sanity (stock model, stock MLL) vs numpy with mu=0 ===")
X, comps = make(11, 30, 60); L0 = np_laplace(X.numpy(), comps.numpy(), np.zeros(30), 0.3, 2.0)
m0 = build(X, comps, None, 0.3, 2.0); v, mo = mll_val(PairwiseLaplaceMarginalLogLikelihood, m0)
print(f"  f_map diff={np.abs(m0.utility.detach().numpy()-L0['f']).max():.2e}  MLL numpy={L0['mll']:.6f} stock={v.item()-prior_lp(mo):.6f}")

print("\n=== C. hyperparameter gradient of corrected MLL: autograd vs central finite differences of the numpy MLL ===")
X, comps = make(11, 30, 60); m = build(X, comps, offset, 0.3, 2.0)
for name, cls in [("PoC OffsetMLL", PocOffsetMLL), ("pmpbo OffsetLaplaceMLL", PmpboMLL), ("stock MLL", PairwiseLaplaceMarginalLogLikelihood)]:
    m.zero_grad(); v, mo = mll_val(cls, m)
    pl = sum(p.log_prob(c(mod)).sum() for _, mod, p, c, _ in mo.named_priors()); (v - pl).backward()
    gl = m.covar_module.base_kernel.raw_lengthscale.grad.flatten().numpy().copy(); go_raw = m.covar_module.raw_outputscale.grad.item()
    c = m.covar_module.raw_outputscale_constraint; r = m.covar_module.raw_outputscale.detach()
    dos = ((c.transform(r + 1e-6) - c.transform(r - 1e-6)) / 2e-6).item()
    print(f"  {name:24s} dMLL/dls={gl}  dMLL/dos={go_raw/dos:.6f}")
def nm(ls, os_): return np_laplace(X.numpy(), comps.numpy(), offset(X).numpy(), np.asarray(ls), os_)["mll"]
e = 1e-5; fdiff_ = [(nm([0.3 + e, 0.3], 2.0) - nm([0.3 - e, 0.3], 2.0)) / (2 * e), (nm([0.3, 0.3 + e], 2.0) - nm([0.3, 0.3 - e], 2.0)) / (2 * e)]
print(f"  numpy finite differences  dMLL/dls={np.array(fdiff_)}  dMLL/dos={(nm([0.3,0.3],2.0+e)-nm([0.3,0.3],2.0-e))/(2*e):.6f}")

print("\n=== D. invariance to a constant shift of the offset (a_hat = post mean - offset must not change) ===")
X, comps = make(11, 30, 60)
base = None
for cshift in [0.0, 10.0, 100.0, 500.0, 800.0, 1000.0, -1000.0]:
    off_c = (lambda x, c=cshift: offset(x) + c)
    for warm in [False, True]:
        try:
            m = PairwiseGP(X, comps, likelihood=PairwiseLogitLikelihood())
            m.covar_module.base_kernel.lengthscale = torch.full((1, 2), 0.3, dtype=torch.double); m.covar_module.outputscale = 2.0
            m.mean_module = OffsetMean(off_c)
            m._x0 = off_c(X).numpy().copy() if warm else None   # warm = pmpbo-style start at the offset
            m._update(m.datapoints); m.eval()
            with torch.no_grad(): a_hat = (m.posterior(Xs).mean.squeeze(-1) - off_c(Xs)).numpy()
            v, mo = mll_val(PocOffsetMLL, m)
            if base is None: base = a_hat
            print(f"  shift={cshift:8.1f} x0={'offset' if warm else 'wincount'}: max|a_hat - a_hat(shift 0)|={np.abs(a_hat-base).max():.3e}  "
                  f"nan_in_utility={bool(torch.isnan(m.utility).any())}  corrected MLL={v.item():.4f}")
        except Exception as ex:
            print(f"  shift={cshift:8.1f} x0={'offset' if warm else 'wincount'}: EXCEPTION {type(ex).__name__}: {str(ex)[:120]}")

print("\n=== E. large-offset case (true logits beyond +-8): log_p clamp vs unclamped numpy ===")
for scale in [1.0, 5.0, 20.0]:
    off_s = (lambda x, s=scale: s * offset(x)); X, comps = make(11, 30, 60, off_s)
    L = np_laplace(X.numpy(), comps.numpy(), off_s(X).numpy(), 0.3, 2.0); m = build(X, comps, off_s, 0.3, 2.0)
    v, mo = mll_val(PocOffsetMLL, m); pl = prior_lp(mo)
    z = L['f'][comps[:, 0]] - L['f'][comps[:, 1]]
    print(f"  offset x{scale}: max|logit|={np.abs(z).max():.1f} (n beyond 8: {(np.abs(z)>8).sum()})  f_map diff={np.abs(m.utility.detach().numpy()-L['f']).max():.2e}  MLL numpy={L['mll']:.4f}  corrected-BoTorch={v.item()-pl:.4f}")

print("\n=== F. F2 likelihood conventions ===")
u = torch.tensor([0.7, -0.4, 3.0, -9.0], dtype=torch.double); D = torch.tensor([[1., -1, 0, 0], [0, 1, -1, 0], [0, 0, 1, -1]], dtype=torch.double)
diff = D @ u
print("  default likelihood class:", type(PairwiseGP(None, None).likelihood).__name__)
print("  diffs:", diff.tolist())
print("  logit p      :", PairwiseLogitLikelihood().p(u, D).tolist(), " sigmoid(diff):", torch.sigmoid(diff).tolist())
print("  logit log_p  :", PairwiseLogitLikelihood().log_p(u, D).tolist(), " logsigmoid(diff):", torch.nn.functional.logsigmoid(diff).tolist())
N = torch.distributions.Normal(0., 1.)
print("  probit p     :", PairwiseProbitLikelihood().p(u, D).tolist(), " Phi(diff/sqrt2):", N.cdf(diff / 2 ** 0.5).tolist(), " Phi(diff):", N.cdf(diff).tolist())
lg = PairwiseLogitLikelihood()
g = lg.negative_log_gradient_sum(u, D); print("  logit -dlogp/df (library):", g.tolist(), " analytic -D^T(1-sig):", (-(D.T @ (1 - torch.sigmoid(diff)))).tolist())
ub = torch.tensor([800.0, 799.0, 0, 0], dtype=torch.double); print("  logit gradient at utilities (800,799):", lg.negative_log_gradient_sum(ub, D[:1]).tolist())
