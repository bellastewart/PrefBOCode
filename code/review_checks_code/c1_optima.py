"""Try to beat every cached optimum in pmpbo/data/optima.json with an independent optimizer."""
import json, sys, time, re
import numpy as np, torch
sys.path.insert(0, ".")
torch.set_num_threads(2)
import pmpbo
from pmpbo.task import Task, TaskConfig
from pmpbo.scoring import _native_U
from scipy.optimize import differential_evolution, minimize
from torch.quasirandom import SobolEngine
opt = json.load(open("pmpbo/data/optima.json"))
only = sys.argv[1:] 
for key, e in opt.items():
    hid, lam, pad = re.match(r"(.*)\|lam=(.*)\|pad=(.*)", key).groups()
    hd = json.loads(hid)
    if only and hd["problem"] not in only: continue
    if not only and hd["problem"] == "CTS1": continue
    cfg = TaskConfig(problem=hd["problem"], g=hd["g"], g_params=hd["g_params"], a=hd["a"], held_back=hd["held_back"], a_coords=tuple(hd["a_coords"]), a_K=hd["a_K"], lam=float(lam), pad_d=None if pad == "None" else int(pad))
    assert cfg.key() == key, (cfg.key(), key)
    t = Task(cfg); d = t.d_native; t0 = time.time()
    xo = torch.tensor(e["x_opt_native"]).unsqueeze(0)
    with torch.no_grad(): u_cached = _native_U(t, xo).item()
    def f(z):
        with torch.no_grad(): return -_native_U(t, torch.tensor(np.atleast_2d(z))).numpy()
    def fg(z):
        x = torch.tensor(z, requires_grad=True); u = _native_U(t, x.unsqueeze(0)).squeeze(0); (g,) = torch.autograd.grad(u, x); return -u.item(), -g.numpy()
    best = -np.inf; bx = None
    X = SobolEngine(d, scramble=True, seed=987).draw(2**18, dtype=torch.double)
    with torch.no_grad(): U = torch.cat([_native_U(t, c) for c in X.split(16384)])
    # corners too
    if d <= 12:
        C = torch.tensor(np.array(np.meshgrid(*[[0., 1.]] * d)).reshape(d, -1).T)
        with torch.no_grad(): UC = _native_U(t, C)
        X = torch.cat([X, C]); U = torch.cat([U, UC])
    print("sobol done", time.time()-t0, flush=True)
    for i in U.argsort(descending=True)[:32]:
        r = minimize(fg, X[i].numpy(), jac=True, method="L-BFGS-B", bounds=[(0, 1)] * d, options={"maxiter": 1000, "ftol": 1e-15, "gtol": 1e-12})
        if -r.fun > best: best, bx = -r.fun, r.x
    print("lbfgs done", time.time()-t0, flush=True)
    r = differential_evolution(lambda Z: f(Z.T), [(0, 1)] * d, seed=1, popsize=40, maxiter=300, tol=1e-12, polish=False, vectorized=True, updating="deferred")
    r2 = minimize(fg, r.x, jac=True, method="L-BFGS-B", bounds=[(0, 1)] * d, options={"maxiter": 1000, "ftol": 1e-15, "gtol": 1e-12})
    if -r2.fun > best: best, bx = -r2.fun, r2.x
    print(f"{hd['problem']:5s} g={hd['g']:15s} a={hd['a']:9s} lam={lam} pad={pad}: cached={e['u_opt']:.10f} recomputed_at_cached_x={u_cached:.10f} mine={best:.10f} improvement={best - e['u_opt']:.3e} (in units of s: {(best - e['u_opt']) / t.s:.3e}) x_mine={np.round(bx, 4).tolist()} [{time.time() - t0:.0f}s]", flush=True)
