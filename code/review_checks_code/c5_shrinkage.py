"""Is slope(g_hat) ~ 0.24 shrinkage or a bug?  Refit g from logged BOPE outcome comparisons and from clean random pairs;
check hyperparameters, MLL gradient (autograd vs finite differences), MLL profile over the output scale, MAP convergence."""
import json, sys, numpy as np, torch, warnings
sys.path.insert(0, ".")
torch.set_num_threads(2)
import pmpbo
from pmpbo import models as M
from pmpbo.task import Task, TaskConfig
from pmpbo.problems import sobol
from botorch.models.pairwise_gp import PairwiseGP
from botorch.models.likelihoods.pairwise import PairwiseLogitLikelihood
warnings.simplefilter("ignore")
t = Task(TaskConfig(lam=0.0)); s = t.s
Xt = sobol(512, 4, 424242); Ht = t.h(Xt); gt = t.g(Ht) / s


def slope(m, Y=Ht, tr=gt):
    with torch.no_grad():
        e = M.pairwise_mean(m, Y)
    c = tr - tr.mean()
    return float(((e - e.mean()) @ c) / (c @ c)), float(torch.corrcoef(torch.stack([e, tr]))[0, 1])


def hyp(m):
    return f"outputscale={m.covar_module.outputscale.item():.3f} ls={np.round(m.covar_module.base_kernel.lengthscale.detach().flatten().numpy(), 3).tolist()}"


def mapres(m):
    g = m._grad_posterior_f(m.utility.detach(), m.datapoints, m.D, m.covar_chol)
    return float(torch.as_tensor(g).abs().max())


def fit(Y, c, label, **kw):
    torch.manual_seed(0); np.random.seed(0); M.FIT_FAILURES.clear(); M.FIT_FAILURES["count"] = 0
    m = M.fit_pairwise(Y, c, **kw)
    sl, co = slope(m)
    print(f"{label}: n_cmp={len(c)} {hyp(m)} slope={sl:.3f} corr={co:.3f} max|grad log-post at MAP|={mapres(m):.1e} max|f_map|={m.utility.abs().max():.2f} fit_status={dict(M.FIT_FAILURES)}", flush=True)
    return m


L = json.load(open("../results/pilot_re37/RE37_chebyshev_held_back_lam0_dnat_a4957b__bope__b60__s0.json"))
qs = [q for q in L["queries"] if q["type"] == "O"]
Y = torch.tensor([y for q in qs for y in (q["y1"], q["y2"])])
c = torch.tensor([[2 * i, 2 * i + 1] if q["label"] == 1 else [2 * i + 1, 2 * i] for i, q in enumerate(qs)])
print("true sd of g/s on test designs:", gt.std().item(), "; range of g/s among logged outcome points:", (t.g(Y) / s).min().item(), (t.g(Y) / s).max().item())
print("pilot diag at 60 (bope s0): slope_gh =", L["checkpoints"][-1]["diag"]["slope_gh"])
m30 = fit(Y[:60], c[:30], "A  logged BOPE pairs, first 30, cold start, 50 it")
m60 = fit(Y, c, "A  logged BOPE pairs, all 60, cold start, 50 it")
mf = fit(Y, c.flip(-1), "A' logged pairs with FLIPPED winner/loser (expect negative slope)")


def mll_at(model, vec=None):
    mll = M.OffsetLaplaceMLL(model.likelihood, model); mll.train()
    ps = [p for p in model.parameters()]
    if vec is not None:
        i = 0
        for p in ps:
            n = p.numel(); p.data.copy_(torch.as_tensor(vec[i:i + n]).view_as(p)); i += n
    for p in ps:
        p.requires_grad_(True)
    out = mll(model(*model.train_inputs), model.train_targets)
    return out, ps


def gradcheck(Y, c, label, init=None):
    torch.manual_seed(0); np.random.seed(0)
    model = PairwiseGP(Y, c, likelihood=PairwiseLogitLikelihood(), covar_module=M.make_kernel(Y.shape[-1]))
    if init is not None:
        model.covar_module.load_state_dict(init.covar_module.state_dict())
    out, ps = mll_at(model)
    g = torch.autograd.grad(out, ps, allow_unused=True)
    v0 = np.concatenate([p.detach().numpy().ravel() for p in ps])
    ga = np.concatenate([(gi if gi is not None else torch.zeros_like(p)).numpy().ravel() for gi, p in zip(g, ps)])
    names = [n for n, p in model.named_parameters() for _ in range(p.numel())]
    for h in (1e-3, 1e-5):
        num = []
        for i in range(len(v0)):
            vp, vm = v0.copy(), v0.copy(); vp[i] += h; vm[i] -= h
            fp = mll_at(model, vp)[0].item(); fm = mll_at(model, vm)[0].item(); num.append((fp - fm) / (2 * h))
        print(f"{label} h={h:g}: " + "; ".join(f"{n.split('.')[-1]}: autograd={a:+.4f} finite-diff={b:+.4f}" for n, a, b in zip(names, ga, num)))
    vals = [mll_at(model, v0 + 1e-9 * k)[0].item() for k in range(5)]
    print(f"{label}: MLL re-evaluated at (numerically) the same point: spread={max(vals) - min(vals):.2e}")


gradcheck(Y, c, "gradcheck @default init")
gradcheck(Y, c, "gradcheck @fitted", init=m60)
print("MLL profile over output scale (lengthscales at fitted values; includes hyperpriors):")
for osv in (0.3, 1, 3, 10, 30, 80, 150, 199):
    k = M.make_kernel(2); k.load_state_dict(m60.covar_module.state_dict()); k.outputscale = osv
    torch.manual_seed(0); np.random.seed(0)
    mm = M.fit_pairwise(Y, c, covar_module=k, refit=False)
    mm2 = PairwiseGP(Y, c, likelihood=PairwiseLogitLikelihood(), covar_module=k); mll = M.OffsetLaplaceMLL(mm2.likelihood, mm2); mll.train()
    with torch.no_grad():
        v = mll(mm2(*mm2.train_inputs), mm2.train_targets).item()
    sl, co = slope(mm)
    print(f"  outputscale={osv:6.1f}: MLL={v:9.3f} slope={sl:.3f} corr={co:.3f}")
gen = torch.Generator().manual_seed(1)
for n_cmp, mode in ((60, "random"), (300, "random"), (300, "near")):
    Xr = torch.rand(2 * n_cmp, 4, generator=gen, dtype=torch.double); Yr = t.h(Xr); gr = t.g(Yr) / s
    if mode == "near":
        o = gr.argsort(); idx = torch.stack([o[0::2], o[1::2]], -1)
    else:
        idx = torch.arange(2 * n_cmp).view(-1, 2)
    win = torch.rand(n_cmp, generator=gen, dtype=torch.double) < torch.sigmoid(gr[idx[:, 0]] - gr[idx[:, 1]])
    cc = torch.where(win.unsqueeze(-1), idx, idx.flip(-1))
    fit(Yr, cc, f"B  clean {mode} pairs of true outcomes (median |gap|/s={(gr[idx[:,0]]-gr[idx[:,1]]).abs().median():.1f})")
