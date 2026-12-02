"""Independent verification of pmpbo/laplace.py (snapshot copy): MAP, evidence, gradients, predictive moments of
differences, vs (a) a point-space numpy Laplace solver, (b) BoTorch PairwiseGP at equal hyperparameters."""
import os, sys, math, warnings
os.environ["OMP_NUM_THREADS"] = "1"
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "snapshot_copy")); sys.path.insert(0, "/global/u2/i/istewart/prefBO/code/review_checks")
warnings.filterwarnings("ignore")
import numpy as np, torch
torch.set_num_threads(1)
from pmpbo import laplace as LP, models as M
from f1_laplace_independent_lib import sig

def np_joint_kernel(Z1, Z2, th, m, D):
    s2, rho = np.exp(th[0]), np.exp(th[1]); lsy, lsa = np.exp(th[2:2+m]), np.exp(th[2+m:])
    def rbf(A, B, ls): return np.exp(-0.5 * (((A[:, None, :] - B[None, :, :]) / ls) ** 2).sum(-1))
    ky = rbf(Z1[:, :m], Z2[:, :m], lsy); ka = rbf(Z1[:, m:m+D], Z2[:, m:m+D], lsa)
    return s2 * ky, s2 * rho * np.outer(Z1[:, -1], Z2[:, -1]) * ka
def np_plain_kernel(Z1, Z2, th):
    ls = np.exp(th[1:]); return np.exp(th[0]) * np.exp(-0.5 * (((Z1[:, None, :] - Z2[None, :, :]) / ls) ** 2).sum(-1))

def np_laplace_pts(K, k, iters=500):
    """point space: n = 2k points, duel i: point i beats point k+i. Newton with step halving on the exact objective."""
    n = 2 * k; Dm = np.zeros((k, n)); Dm[np.arange(k), np.arange(k)] = 1; Dm[np.arange(k), k + np.arange(k)] = -1
    Kj = K + 1e-10 * np.eye(n)
    f = np.zeros(n)
    def obj(f): 
        z = Dm @ f; return -np.logaddexp(0, -z).sum() - 0.5 * f @ np.linalg.solve(Kj, f)
    for it in range(iters):
        z = Dm @ f; g = Dm.T @ (1 - sig(z)); W = Dm.T @ ((sig(z) * (1 - sig(z)))[:, None] * Dm)
        f_new = K @ np.linalg.solve(np.eye(n) + W @ K, W @ f + g)
        st = 1.0
        while st > 1e-8 and obj(f + st * (f_new - f)) < obj(f) - 1e-13: st *= 0.5
        fn = f + st * (f_new - f); done = np.abs(fn - f).max() < 1e-12; f = fn
        if done: break
    z = Dm @ f; g = Dm.T @ (1 - sig(z)); w = sig(z) * (1 - sig(z)); W = Dm.T @ (w[:, None] * Dm)
    logZ = -np.logaddexp(0, -z).sum() - 0.5 * g @ f - 0.5 * np.linalg.slogdet(np.eye(n) + K @ W)[1]
    return dict(f=f, g=g, W=W, logZ=logZ, stat=np.abs(f - K @ g).max(), Dm=Dm)

def data(k, m, D, seed, scale, joint=True):
    g = torch.Generator().manual_seed(seed)
    def f(Y, X, s): return scale * (torch.sin(3 * Y[:, 0]) + Y[:, -1] ** 2) + s * scale * torch.cos(4 * X[:, 0])
    ko = k // 3 if joint else 0
    Y1, Y2 = torch.rand(k, m, generator=g, dtype=torch.double), torch.rand(k, m, generator=g, dtype=torch.double)
    X1, X2 = torch.rand(k, D, generator=g, dtype=torch.double), torch.rand(k, D, generator=g, dtype=torch.double)
    if joint:
        Z1 = torch.cat([M.aug_outcome(Y1[:ko], D), M.aug_design(Y1[ko:], X1[ko:])]); Z2 = torch.cat([M.aug_outcome(Y2[:ko], D), M.aug_design(Y2[ko:], X2[ko:])])
        d = f(Z1[:, :m], Z1[:, m:m+D], Z1[:, -1]) - f(Z2[:, :m], Z2[:, m:m+D], Z2[:, -1])
    else:
        Z1, Z2 = X1, X2; d = scale * (torch.sin(3 * X1[:, 0]) + X1[:, 1] ** 2) - scale * (torch.sin(3 * X2[:, 0]) + X2[:, 1] ** 2)
    first = torch.rand(k, generator=g, dtype=torch.double) < torch.sigmoid(d)
    return torch.where(first[:, None], Z1, Z2), torch.where(first[:, None], Z2, Z1)

print("=== A. joint kernel vs independent point-space numpy solver")
worst = dict(mean=0, cov=0, dvar=0, logZ=0, comp=0)
for seed, (k, m, D, scale, thv) in enumerate([(12, 2, 3, 2.0, None), (30, 3, 4, 5.0, None), (30, 3, 4, 20.0, "big"), (45, 2, 6, 5.0, "rand"), (20, 3, 10, 8.0, "rand")]):
    Zw, Zl = data(k, m, D, seed, scale)
    kern = LP.Kern("joint", m=m, D=D); th = kern.default_theta().clone()
    if thv == "big": th[0] = math.log(200.0); th[1] = math.log(3.0)
    if thv == "rand": th = th + 0.7 * torch.randn(len(th), generator=torch.Generator().manual_seed(seed), dtype=torch.double)
    pm = LP.PairModel(kern, Zw, Zl, theta=th); pm.mean_d = pm._mean_d()
    Z = torch.cat([Zw, Zl]).numpy(); thn = th.numpy()
    Ky, Ka = np_joint_kernel(Z, Z, thn, m, D); K = Ky + Ka
    L = np_laplace_pts(K, k)
    gt = torch.Generator().manual_seed(100 + seed)
    Yt, Xt = torch.rand(25, m, generator=gt, dtype=torch.double), torch.rand(25, D, generator=gt, dtype=torch.double)
    Zt = M.aug_design(Yt, Xt); Ztn = Zt.numpy()
    ksy, ksa = np_joint_kernel(Ztn, Z, thn, m, D); ks = ksy + ksa
    kssy, kssa = np_joint_kernel(Ztn, Ztn, thn, m, D)
    n = 2 * k; S = np.linalg.solve(np.eye(n) + L["W"] @ K, L["W"])
    mean_np = ks @ L["g"]; cov_np = kssy + kssa - ks @ S @ ks.T
    cov_a_np = kssa - ksa @ S @ ksa.T; cov_y_np = kssy - ksy @ S @ ksy.T; mean_a_np = ksa @ L["g"]
    with torch.no_grad():
        e_mean = np.abs(pm.mean(Zt).numpy() - mean_np).max(); e_cov = np.abs(pm.cov(Zt).numpy() - cov_np).max()
        dv = pm.diff_var(Zt[:12], Zt[12:24]).numpy(); dv_np = np.array([cov_np[i, i] + cov_np[12+i, 12+i] - 2 * cov_np[i, 12+i] for i in range(12)])
        dva = pm.diff_var(Zt[:12], Zt[12:24], "a").numpy(); dva_np = np.array([cov_a_np[i, i] + cov_a_np[12+i, 12+i] - 2 * cov_a_np[i, 12+i] for i in range(12)])
        e_comp = max(np.abs(pm.cov(Zt, "a").numpy() - cov_a_np).max(), np.abs(pm.cov(Zt, "y").numpy() - cov_y_np).max(), np.abs(pm.mean(Zt, "a").numpy() - mean_a_np).max(),
                     np.abs(pm.cross_cov(Zt, Zt, "y").numpy() - (kssy - ks @ S @ ksy.T)).max())
        logZ = -(pm.neg_log_post(th) + kern.log_prior(th)).item()
    # exact gradient check by central differences of the numpy evidence
    thr = th.clone().requires_grad_(True); (gr,) = torch.autograd.grad(pm.neg_log_post(thr) + kern.log_prior(thr), thr)
    gnum = np.zeros(len(thn))
    for i in range(len(thn)):
        e = np.zeros(len(thn)); e[i] = 1e-5
        a_, b_ = [np_laplace_pts(sum(np_joint_kernel(Z, Z, thn + sgn * e, m, D)), k)["logZ"] for sgn in (1, -1)]
        gnum[i] = -(a_ - b_) / 2e-5
    print(f"case {seed}: k={k} m={m} D={D} scale={scale} th={thv}: stationarity(np)={L['stat']:.1e}  |mean|err={e_mean:.2e} cov err={e_cov:.2e} diffvar err={np.abs(dv-dv_np).max():.2e} "
          f"a-diffvar err={np.abs(dva-dva_np).max():.2e} component err={e_comp:.2e}  logZ ours={logZ:.8f} np={L['logZ']:.8f}  max|grad-fd|={np.abs(gr.numpy()-gnum).max():.2e} (|grad| max {np.abs(gnum).max():.2f})")

print("=== B. log-prior: analytic check and gradient")
kern = LP.Kern("joint", m=3, D=4); th = kern.default_theta() + 0.3
s2, rho, ls = th[0].item(), th[1].item(), th[2:].numpy()
loc = np.r_[np.full(3, math.sqrt(2) + 0.5 * math.log(3)), np.full(4, math.sqrt(2) + 0.5 * math.log(4))]
ref = -0.5 * ((s2 - math.log(4)) / 1.5) ** 2 - 0.5 * (rho / 1.5) ** 2 + sum(-l - 0.5 * ((l - c) / math.sqrt(3)) ** 2 for l, c in zip(ls, loc))
print("log_prior ours", kern.log_prior(th).item(), "ref", ref, "| default ls (prior mode) joint m=3,D=4:", kern.default_theta()[2:].exp().numpy().round(4))
for dim in (4, 10, 20, 50):
    kp = LP.Kern("plain", dim=dim); kj = LP.Kern("joint", m=3, D=dim)
    bot = M.make_kernel(dim).base_kernel.lengthscale.detach().reshape(-1)[0].item()
    print(f"  D={dim}: plain default ls={kp.default_theta()[1].exp().item():.4f}  joint k_a default ls={kj.default_theta()[-1].exp().item():.4f}  BoTorch-kernel init ls={bot:.4f}  prior loc equal: {bool(torch.allclose(kp.ls_loc, kj.ls_loc[3:]))}")

print("=== C. BoTorch PairwiseGP at equal hyperparameters (plain kernel): posterior mean / covariance / difference variance; hyper-MAP objective")
for seed, (k, D, scale) in enumerate([(25, 3, 4.0), (40, 4, 10.0), (60, 6, 6.0)]):
    Zw, Zl = data(k, 2, D, seed, scale, joint=False)
    th = torch.tensor([math.log(6.0)] + [math.log(v) for v in np.linspace(0.4, 1.6, D)], dtype=torch.double)
    pm = LP.PairModel(LP.Kern("plain", dim=D), Zw, Zl, theta=th)
    kb = M.make_kernel(D); kb.outputscale = 6.0; kb.base_kernel.lengthscale = torch.tensor(np.linspace(0.4, 1.6, D))
    ref = M.fit_pairwise(torch.cat([Zw, Zl]), torch.stack([torch.arange(k), torch.arange(k) + k], -1), covar_module=kb, refit=False)
    Xt = torch.rand(30, D, dtype=torch.double, generator=torch.Generator().manual_seed(seed))
    with torch.no_grad():
        post = ref.posterior(Xt); mr, cr = post.mean.squeeze(-1), post.mvn.covariance_matrix
        e1 = (pm.mean(Xt) - mr).abs().max().item(); e2 = (pm.cov(Xt) - cr).abs().max().item()
        dvr = torch.stack([cr[i, i] + cr[15 + i, 15 + i] - 2 * cr[i, 15 + i] for i in range(15)])
        e3 = (pm.diff_var(Xt[:15], Xt[15:]) - dvr).abs().max().item()
    # evidence: ours vs BoTorch's OffsetLaplaceMLL (value at same hyperparameters, priors removed from ours / included in theirs?)
    pm.mean_d = pm._mean_d()
    ours = -(pm.neg_log_post(th) + pm.kern.log_prior(th)).item()
    mll = M.OffsetLaplaceMLL(ref.likelihood, ref); ref.train()
    try:
        out = mll(ref(ref.datapoints) if False else ref.posterior(ref.datapoints).mvn if False else ref(*ref.train_inputs), ref.train_targets)
        theirs = out.item()
    except Exception as e:
        theirs = f"ERR {type(e).__name__}: {e}"
    print(f"case {seed}: k={k} D={D}: mean err {e1:.2e} (|mean| max {mr.abs().max():.2f})  cov err {e2:.2e} (max var {cr.diagonal().max():.2f})  diff-var err {e3:.2e}   logZ ours(no prior)={ours:.5f}  BoTorch MLL(with priors)={theirs}")

print("=== D. Newton robustness at extreme hyperparameters: is the returned 'MAP' stationary?  (residual = max|delta - Kd (1 - p)|)")
for (k, D, scale, s2, ls) in [(60, 4, 10.0, 4.0, 0.4), (60, 4, 30.0, 1e3, 0.4), (150, 4, 30.0, 1e3, 0.025), (150, 20, 30.0, 1e3, 1e3), (150, 4, 30.0, 1e-2, 0.025), (150, 50, 10.0, 300.0, 5.0)]:
    Zw, Zl = data(k, 2, D, 7, scale, joint=False)
    th = torch.tensor([math.log(s2)] + [math.log(ls)] * D, dtype=torch.double)
    pm = LP.PairModel(LP.Kern("plain", dim=D), Zw, Zl, theta=th)
    Kd = pm._Kd(th); res = (pm.delta - Kd @ (1 - torch.sigmoid(pm.delta))).abs().max().item()
    print(f"k={k} D={D} s2={s2} ls={ls}: residual {res:.2e}, max|delta| {pm.delta.abs().max():.1f}, min sW {torch.sigmoid(pm.delta).mul(1-torch.sigmoid(pm.delta)).sqrt().min():.2e}")
