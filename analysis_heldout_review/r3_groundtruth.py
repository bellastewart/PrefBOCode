"""r3: independent ground truth. Own implementation of U (g, bump, lift matrix, c_a, s, outcome normalisation) on top of
the raw BOCoDe simulator only. Checks (i) the logged c_a, s; (ii) U and regret (and its g∘h / a split) at x_rec for every
d = 50 log and every native log of the five dimension-test problems (incl. the residual baselines, whose logs lack the split);
(iii) the optimum of every lifted / native held-out cell by an UPPER BOUND (max_z g(h0(z)) + max a, a separate native
multistart) and an achievable point (bump centre on S + group variables solving A x = z*, then 50-d L-BFGS polish, plus
random multistarts)."""
import json, pickle, sys, os, warnings
warnings.filterwarnings('ignore')
import numpy as np, torch, pandas as pd
from scipy.optimize import minimize
torch.set_num_threads(1); torch.set_default_dtype(torch.double)
os.environ.setdefault('BOCODE_CACHE_DIR', '/pscratch/sd/i/istewart/envs/prefbo/bocode_cache')
import bocode
from torch.quasirandom import SobolEngine
OUT = '/global/u2/i/istewart/prefBO/analysis_heldout_review'
FROZEN = json.load(open('/global/u2/i/istewart/prefBO/results_v5/frozen_heldout.json'))

# ---------------------------------------------------------------- own task implementation
class P:
    def __init__(self, name):
        self.p = bocode.get_problem(name)(); b = self.p.torch_bounds.double(); self.lb, self.ub = b[:, 0], b[:, 1]; self.d = len(self.lb)
        X = SobolEngine(self.d, scramble=True, seed=20261130).draw(2**16, dtype=torch.double)
        with torch.no_grad(): F = torch.cat([self.raw(c) for c in X.split(4096)])
        q = torch.quantile(F, torch.tensor([0.005, 0.995]), dim=0); self.lo, self.hi = q[0], q[1]
    def raw(self, x):
        sh = x.shape[:-1]; v, _ = self.p.evaluate(self.lb + (self.ub - self.lb) * x.reshape(-1, self.d)); return v.double().reshape(*sh, -1)
    def y(self, x): return (self.raw(x) - self.lo) / (self.hi - self.lo)
def g_cheb(Y, tau=0.05, rho=0.05):
    m = Y.shape[-1]; wl = (1.0 - Y) / m; return -(tau * torch.logsumexp(wl / tau, -1) + rho * wl.sum(-1))
def g_ttm(Y, kappa=5.0, tau=0.05):
    return Y[..., 0] - kappa * (tau * torch.nn.functional.softplus((0.6 - Y[..., 1:]) / tau)).sum(-1)
G = {'chebyshev': g_cheb, 'target_then_min': g_ttm}
def bump(xs):  # xs = x[..., S]
    c = torch.tensor([0.3 if k % 2 == 0 else 0.7 for k in range(xs.shape[-1])]); return -((xs - c) ** 2).mean(-1)
def lift(d0, d, seed=0):
    gen = torch.Generator().manual_seed(1_000_003 * seed + d); rest = (torch.randperm(d - d0, generator=gen) + d0).tolist()
    A = torch.zeros(d0, d); w = 0.5 + torch.rand(d, generator=gen)
    for j in range(d0): A[j, j] = w[j]
    for i, v in enumerate(rest): A[i % d0, v] = w[v]
    return A / A.sum(-1, keepdim=True)
class T:
    def __init__(self, prob, g, lam, lift_d, S=(0, 1, 2)):
        self.P = PR[prob]; self.g = G[g]; self.lam = lam; self.S = list(S); d0 = self.P.d
        self.A = lift(d0, lift_d) if lift_d else None; self.D = lift_d or d0
        Xs = SobolEngine(d0, scramble=True, seed=20261201).draw(2**14, dtype=torch.double)
        with torch.no_grad(): gh = self.g(self.P.y(Xs)[..., :-1]); ar = bump(Xs[:, self.S])
        self.c_a = (gh.std() / ar.std()).item()
        top = gh.sort(descending=True).values[: max(8, gh.numel() // 10)]
        i, j = torch.triu_indices(len(top), len(top), 1); diff = (top[i] - top[j]).abs()
        lo, hi = 1e-6, 1e3
        for _ in range(80):
            mid = (lo * hi) ** 0.5
            lo, hi = (lo, mid) if torch.sigmoid(-diff / mid).mean().item() > 0.3 else (mid, hi)
        self.s = (lo * hi) ** 0.5
    def parts(self, X):
        z = X @ self.A.T if self.A is not None else X[..., : self.P.d]
        return self.g(self.P.y(z)[..., :-1]), self.lam * self.c_a * bump(X[..., self.S])
    def U(self, X): gh, a = self.parts(X); return gh + a
    def ghnat(self, Z): return self.g(self.P.y(Z)[..., :-1])

PR = {p: P(p) for p in ['RE33', 'RE34', 'RE35', 'RE41', 'RE42', 'RE61']}
def maximise(f, x0, D, maxiter=2000):
    def fun(z):
        x = torch.tensor(z, requires_grad=True); u = f(x.unsqueeze(0)).squeeze(0)
        try: (gr,) = torch.autograd.grad(u, x); return -u.item(), -gr.numpy()
        except Exception: return -u.item(), None
    try:
        r = minimize(fun, x0, jac=True, method='L-BFGS-B', bounds=[(0, 1)] * D, options=dict(maxiter=maxiter, ftol=1e-15, gtol=1e-11))
    except Exception:
        r = minimize(lambda z: -f(torch.tensor(z).unsqueeze(0)).item(), x0, method='L-BFGS-B', bounds=[(0, 1)] * D, options=dict(maxiter=300))
    x = np.clip(r.x, 0, 1)
    with torch.no_grad(): return x, f(torch.tensor(x).unsqueeze(0)).item()

meta = pd.read_pickle(f'{OUT}/r1_meta.pkl'); X = pickle.load(open(f'{OUT}/r1_xrec.pkl', 'rb'))
cells = meta[(meta.dir != 'v5_breadth_knownS')][['problem', 'g', 'lam', 'lift_d']].drop_duplicates().reset_index(drop=True)
rng = np.random.default_rng(12345)
opt_rows, score_rows = [], []
for _, c in cells.iterrows():
    lift_d = None if pd.isna(c.lift_d) else int(c.lift_d)
    t = T(c.problem, c.g, c.lam, lift_d); m0 = meta[(meta.problem == c.problem) & (meta.g == c.g) & (meta.lam == c.lam) & (meta.lift_d.fillna(-1) == (lift_d or -1)) & (meta.dir == 'v5_heldout_knownS')].iloc[0]
    u_log, s_log, ca_log = m0.u_opt, m0.s, m0.c_a
    d0 = t.P.d
    # native g∘h max (multistart) -> upper bound for lifted (a <= 0, max a = 0 at centre)
    Z = SobolEngine(d0, scramble=True, seed=777).draw(8192, dtype=torch.double)
    with torch.no_grad(): v = t.ghnat(Z)
    best_z, best_gh = None, -np.inf
    for i in list(v.topk(24).indices) + list(rng.integers(0, 8192, 16)):
        z, u = maximise(t.ghnat, Z[i].numpy(), d0)
        if u > best_gh: best_z, best_gh = z, u
    if lift_d is None:
        Xs = SobolEngine(d0, scramble=True, seed=778).draw(16384, dtype=torch.double)
        with torch.no_grad(): uu = t.U(Xs)
        best_u, best_x = -np.inf, None
        for i in list(uu.topk(32).indices) + list(rng.integers(0, 16384, 16)):
            x, u = maximise(t.U, Xs[i].numpy(), d0)
            if u > best_u: best_u, best_x = u, x
        xo = X.get(('v5_heldout_knownS', c.problem, c.g, c.lam, None, 'ours_v3_knownS', 0, 'xopt'))
        if xo is not None:
            x, u = maximise(t.U, xo, d0)
            if u > best_u: best_u, best_x = u, x
        ub = np.nan
    else:
        D = lift_d; A = t.A.numpy(); grp = A.argmax(0)
        c_ = np.array([0.3, 0.7, 0.3]); starts = []
        # constructive start: x_S = c, group-mates solve A x = z*
        x0 = np.zeros(D); x0[:3] = c_
        for j in range(d0):
            if j >= 3: x0[j] = best_z[j]
            mates = [v for v in range(D) if grp[v] == j and v != j]
            fixed = A[j, j] * x0[j]; wm = A[j, mates].sum()
            x0[mates] = np.clip((best_z[j] - fixed) / wm, 0, 1)
        starts.append(x0)
        xo = X.get(('v5_heldout_knownS', c.problem, c.g, c.lam, lift_d, 'ours_v3_knownS', 0, 'xopt'))
        if xo is not None: starts.append(np.array(xo))
        Xs = SobolEngine(D, scramble=True, seed=779).draw(16384, dtype=torch.double)
        with torch.no_grad(): uu = t.U(Xs)
        starts += [Xs[i].numpy() for i in uu.topk(12).indices] + [rng.random(D) for _ in range(12)]
        best_u, best_x = -np.inf, None; ulist = []
        for x0 in starts:
            x, u = maximise(t.U, x0, D); ulist.append(u)
            if u > best_u: best_u, best_x = u, x
        ub = best_gh + 0.0
        # fraction of random starts that reach the best (multimodality in 50-d U)
    frac = np.nan if lift_d is None else np.mean(np.array(ulist[-24:]) > best_u - 0.01 * t.s)
    opt_rows.append(dict(problem=c.problem, g=c.g, lam=c.lam, d=lift_d or d0, s_mine=t.s, s_log=s_log, c_a_mine=t.c_a, c_a_log=ca_log,
                         u_log=u_log, u_mine=best_u, upper_bound=ub, gap_mine_vs_log_s=(best_u - u_log) / t.s,
                         gap_UB_vs_log_s=(ub - u_log) / t.s if lift_d else np.nan, frac_starts_reach=frac))
    print(opt_rows[-1], flush=True)
    # rescoring at x_rec for every log of this cell (d = 50 and native), all checkpoints
    sub = meta[(meta.problem == c.problem) & (meta.g == c.g) & (meta.lam == c.lam) & (meta.lift_d.fillna(-1) == (lift_d or -1)) & (meta.dir != 'v5_breadth_knownS')]
    if (lift_d or d0) in (50,) or lift_d is None:
        xs = torch.tensor(np.array(best_x)).unsqueeze(0)
        with torch.no_grad(): gh_opt, a_opt = [v.item() for v in t.parts(xs)]
        for _, r in sub.iterrows():
            for n in range(10, 101, 10):
                xr = X.get((r.dir, r.problem, r.g, r.lam, r.lift_d if lift_d else None, r.method, r.seed, n))
                if xr is None: continue
                with torch.no_grad(): gh, a = [v.item() for v in t.parts(torch.tensor(xr).unsqueeze(0))]
                score_rows.append(dict(problem=r.problem, g=r.g, lam=r.lam, d=lift_d or d0, method=r.method, seed=r.seed, n=n,
                                       U=gh + a, regret_logopt=(u_log - gh - a) / t.s, regret_myopt=(max(best_u, u_log) - gh - a) / t.s,
                                       gh_part=(gh_opt - gh) / t.s, a_part=(a_opt - a) / t.s))
pd.DataFrame(opt_rows).to_csv(f'{OUT}/r3_optima.csv', index=False)
pd.DataFrame(score_rows).to_pickle(f'{OUT}/r3_rescored.pkl')
print('done', len(score_rows))
