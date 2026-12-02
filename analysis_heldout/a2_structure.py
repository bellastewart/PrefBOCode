"""a2: METHOD-FREE per-cell structure (pre-flight reviewer's method, code/review_checks_v5/p6_heldout_structure.py, extended
from the d = 20/50 cells to all 23 frozen held-out cells; same 32 starts: 24 uniform + 8
random corners, torch seed 0, L-BFGS-B 200 iterations). Unimodal := share of local maximisers of g.h within 0.5 s of the best
found >= 0.9. Separable design := x_S at the bump centre, the other coordinates maximising g.h given x_S; its regret vs x*."""
import json, sys, csv, numpy as np, torch
from scipy.optimize import minimize
sys.path.insert(0, "/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v5_R3")
from pmpbo.task import Task, TaskConfig
torch.set_num_threads(1)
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
uopt = {}  # x_opt from the K1 logs (same as the scorer cache)
import glob
for c in fz["heldout_cells"]:
    f = sorted(glob.glob(f"/pscratch/sd/i/istewart/prefbo_runs/v5_heldout_knownS/{c['short']}__pbo_v3__b100__s0.json"))[0]
    j = json.load(open(f)); uopt[c['short']] = (j['u_opt'], j['x_opt'])
rows = []
for c in fz["heldout_cells"]:
    torch.manual_seed(0)
    T = Task(TaskConfig(problem=c["problem"], g=c["g"], a="bump", a_coords=tuple(c["a_coords"]), lam=c["lam"], lift_d=c["lift_d"], target_err=0.3))
    s = T.s; D = T.D; u_o, x_o = uopt[c['short']]; xo = torch.tensor(x_o).double()[None]
    gh = lambda X: T.g(T.h(X)); cc = torch.tensor([0.3, 0.7, 0.3], dtype=torch.double)
    with torch.no_grad(): Uo = float(T.U(xo)); gho = float(gh(xo))
    X0 = torch.cat([torch.rand(24, D, dtype=torch.double), (torch.rand(8, D) > 0.5).double()])
    Xg, vg = opt(gh, X0); dg = (vg.max() - vg) / s
    if D > 3:
        def ghS(X): return gh(torch.cat([cc.expand(len(X), 3), X[:, 3:]], 1))
        Xh, vh = opt(ghS, X0); xh = torch.cat([cc[None], Xh[int(vh.argmax()):int(vh.argmax()) + 1, 3:]], 1)
    else: xh = cc[None]
    with torch.no_grad(): sep = (Uo - float(T.U(xh))) / s
    share = float((dg < 0.5).double().mean())
    r = dict(cell=c['short'], problem=c['problem'], d=D, m=T.m, lam=c['lam'], share_within_0p5s=share, median_deficit_s=float(dg.median()),
             worst_deficit_s=float(dg.max()), best_gh_minus_gh_xopt_s=(float(vg.max()) - gho) / s, separable_regret_s=sep,
             unimodal=share >= 0.9, separable=abs(sep) <= 0.1, centre_s=c['centre_s'], corner_s=c['corner_s'], cost_s=c['cost_s'],
             cost_min_s=c['cost_min_s'], sdU_s=c['sdU_s'], uopt_check_s=c['uopt_check_s'], u_opt=u_o, U_xopt_check=(Uo - u_o) / s)
    rows.append(r); print(r, flush=True)
with open("/global/u2/i/istewart/prefBO/analysis_heldout/cell_structure.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
