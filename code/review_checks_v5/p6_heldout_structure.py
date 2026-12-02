"""METHOD-FREE reference levels for the frozen d=50 held-out cells (hidden functions + scipy only; no method, no human, no model):
is the measured part unimodal for a local optimiser, and is the task separable (x_S at its own optimum + rest = argmax g.h | x_S)?"""
import json, sys, numpy as np, torch
from scipy.optimize import minimize
sys.path.insert(0, "/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v5_R3")
from pmpbo.task import Task, TaskConfig
from pmpbo.scoring import Scorer
torch.set_num_threads(1); torch.manual_seed(0)
def opt(fn, X0, it=200):
    r, D = X0.shape
    def f(z):
        Z = torch.tensor(z, dtype=torch.double).view(r, D).requires_grad_(True); v = fn(Z).sum(); (g,) = torch.autograd.grad(v, Z)
        return -v.item(), -g.reshape(-1).numpy()
    res = minimize(f, X0.reshape(-1).numpy(), jac=True, method="L-BFGS-B", bounds=[(0, 1)] * (r * D), options={"maxiter": it})
    X = torch.tensor(res.x).view(r, D)
    with torch.no_grad(): v = fn(X)
    return X, v
fz = json.load(open("/global/u2/i/istewart/prefBO/results_v5/frozen_heldout.json"))
dev = dict(problem="RE37", g="chebyshev", a="bump", a_coords=[0, 1, 2], lam=3.12, lift_d=50)
for c in [dev] + [c for c in fz["heldout_cells"] if c["lift_d"] in (20, 50)]:
    T = Task(TaskConfig(problem=c["problem"], g=c["g"], a="bump", a_coords=tuple(c["a_coords"]), lam=c["lam"], lift_d=c["lift_d"], target_err=0.3)); sc = Scorer(T); s = T.s; D = T.D
    xo = sc.x_opt.reshape(1, -1).double(); gh = lambda X: T.g(T.h(X)); cc = torch.tensor([0.3, 0.7, 0.3], dtype=torch.double)
    with torch.no_grad(): Uo = float(T.U(xo)); gho = float(gh(xo))
    X0 = torch.cat([torch.rand(24, D, dtype=torch.double), (torch.rand(8, D) > 0.5).double()])
    Xg, vg = opt(gh, X0); dg = (vg.max() - vg) / s
    def ghS(X): return gh(torch.cat([cc.expand(len(X), 3), X[:, 3:]], 1))
    Xh, vh = opt(ghS, X0); xh = torch.cat([cc[None], Xh[int(vh.argmax()):int(vh.argmax()) + 1, 3:]], 1)
    with torch.no_grad():
        print(f"{c['problem']} d={c['lift_d']} m={T.m} lam={c['lam']}: local maximisers of g.h from 32 starts: share within 0.5 s of the best {float((dg < 0.5).double().mean()):.2f}, median deficit {float(dg.median()):.2f} s, worst {float(dg.max()):.2f} s; "
              f"best g.h - g.h(x*) = {(float(vg.max()) - gho)/s:+.2f} s; separable design regret {(Uo - float(T.U(xh)))/s:.3f} s; a-part of x*: {float(-( (xo[0,:3]-cc)**2).mean()*c['lam']*T.c_a/s):.3f} s", flush=True)
