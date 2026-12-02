"""Method-free structure of the development task (RE37 lifted): where is x*, is the g.h optimum a vertex, reference levels."""
import json, sys, glob, numpy as np, torch
from scipy.optimize import minimize
sys.path.insert(0, "/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v5_R3")
from pmpbo.task import Task, TaskConfig
from pmpbo.scoring import Scorer
torch.set_num_threads(1); torch.manual_seed(0)
def opt(fn, X0, it=300):
    r, D = X0.shape
    def f(z):
        Z = torch.tensor(z, dtype=torch.double).view(r, D).requires_grad_(True); v = fn(Z).sum(); (g,) = torch.autograd.grad(v, Z)
        return -v.item(), -g.reshape(-1).numpy()
    res = minimize(f, X0.reshape(-1).numpy(), jac=True, method="L-BFGS-B", bounds=[(0, 1)] * (r * D), options={"maxiter": it})
    X = torch.tensor(res.x).view(r, D)
    with torch.no_grad(): v = fn(X)
    return X, v
for lam, L in ((3.14, 20), (3.12, 50)):
    T = Task(TaskConfig(problem="RE37", g="chebyshev", a="bump", a_coords=(0, 1, 2), lam=lam, lift_d=L, target_err=0.3)); sc = Scorer(T); s = T.s; D = T.D
    xo = sc.x_opt.reshape(1, -1).double(); Uo = float(T.U(xo))
    gh = lambda X: T.g(T.h(X))
    print(f"--- d={L}: u_opt cached {sc.u_opt:.6f}; x*_S = {xo[0,:3].numpy().round(3)}; share of non-S coords of x* at a bound: {float(((xo[0,3:]<1e-6)|(xo[0,3:]>1-1e-6)).double().mean()):.2f}; z*=Ax* = {(xo@T.A.T)[0].numpy().round(3)}")
    # hand check of the a part and of the lift
    c = torch.tensor([0.3, 0.7, 0.3], dtype=torch.double)
    X = torch.rand(64, D, dtype=torch.double)
    a_hand = lam * T.c_a * (-((X[:, :3] - c) ** 2).mean(-1)); print("   hand a(x) vs task a(x): max diff", float((a_hand - T.a(X)).abs().max()), "; A row sums", T.A.sum(1).numpy().round(6), "; group sizes", (T.A > 0).sum(1).tolist(), "; weight of x_j in own group j<3:", T.A[[0,1,2],[0,1,2]].numpy().round(3))
    starts = torch.cat([torch.rand(48, D, dtype=torch.double), (torch.rand(48, D) > 0.5).double(), (xo + 0.2 * torch.randn(32, D, dtype=torch.double)).clamp(0, 1)])
    Xu, vu = opt(T.U, starts); print(f"   independent optimum check: best U from {len(starts)} L-BFGS starts minus cached u_opt = {(float(vu.max()) - Uo)/s:+.4f} s")
    Xg, vg = opt(gh, starts); ib = int(vg.argmax()); xg = Xg[ib:ib+1]
    bnd = ((xg < 1e-6) | (xg > 1 - 1e-6)).double()
    with torch.no_grad():
        print(f"   argmax g.h: share of ALL coords at a bound {float(bnd.mean()):.2f} (vertex if 1.00); z = {(xg@T.A.T)[0].numpy().round(3)}; g.h(argmax) - g.h(x*) = {(float(gh(xg)) - float(gh(xo)))/s:+.2f} s; U-regret of argmax g.h (ignoring a) = {(Uo - float(T.U(xg)))/s:.2f} s")
        print(f"   spread of U-regret over the 128 local maximisers of g.h: min {float(((Uo - T.U(Xg))/s).min()):.2f} median {float(((Uo - T.U(Xg))/s).median()):.2f}; their g.h deficit vs best: median {float(((vg.max()-vg)/s).median()):.2f} s, share within 0.5 s: {float(((vg.max()-vg)/s < 0.5).double().mean()):.2f}")
        cen = torch.full((1, D), 0.5, dtype=torch.double); print(f"   cube centre: regret {(Uo - float(T.U(cen)))/s:.2f} s (g.h part {(float(gh(xo)) - float(gh(cen)))/s:.2f})")
        C = (torch.rand(20000, D) > 0.5).double(); rc = (Uo - T.U(C)) / s; print(f"   best of 20000 random corners: regret {float(rc.min()):.2f} s; best corner on g.h alone: g.h part {float(((gh(xo) - gh(C))/s).min()):.2f} s")
        # separability: x_S at the bump centre, other coords from argmax g.h re-optimised with x_S fixed
    def gh_fixS(X):
        X = torch.cat([c.expand(len(X), 3), X[:, 3:]], 1); return gh(X)
    Xh, vh = opt(gh_fixS, starts); xh = torch.cat([c[None], Xh[int(vh.argmax()):int(vh.argmax())+1, 3:]], 1)
    with torch.no_grad(): print(f"   separable design (x_S = bump centre, rest = argmax g.h given x_S): regret {(Uo - float(T.U(xh)))/s:.3f} s  -> the task is {'(nearly) separable' if (Uo - float(T.U(xh)))/s < 0.3 else 'not separable'}")
    # a Sobol-start local search on TRUE g.h: how easy is the measured part for any simulator method?
    with torch.no_grad(): print(f"   g.h deficit of local maximisers from 48 uniform random starts: median {float(((float(gh(xo)) - vg[:48])/s).median()):.2f} s, max {float(((float(gh(xo)) - vg[:48])/s).max()):.2f} s")
for f in sorted(glob.glob("/global/u2/i/istewart/prefBO/results_v5/dev_bope_rescored/*.json"))[:5]:
    B = json.load(open(f)); cp = [c for c in B["checkpoints"] if c["n_human"] == 100][0]; s = B["noise_scale_s"]
    print("BOPE rescored", B["seed"], "N_S@100", cp.get("N_S"), "regret", round(cp["regret"]/s, 2), "gh", round(cp.get("regret_gh", float('nan'))/s, 2), "share non-S of x_rec at bound", round(float(np.mean([(v < 1e-6) or (v > 1-1e-6) for v in cp["x_rec"][3:]])), 2))
