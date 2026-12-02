"""Re-optimise the lowest HeSBO floors (d_e = 10) with a heavier search to test whether the frozen floors are near-global."""
import sys, numpy as np, torch
from scipy.optimize import minimize
sys.path.insert(0, '/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v7_embed'); sys.dont_write_bytecode = True
from pmpbo.problems import sobol
from pmpbo.task import Task, TaskConfig
torch.set_num_threads(4)
U_OPT = {'RE61': -0.120747, 'RE35': -0.028964}
for prob, lam, seed in (('RE61', 1.79, 5), ('RE61', 1.79, 0), ('RE35', 0.893, 1)):
    task = Task(TaskConfig(problem=prob, g='chebyshev', a='bump', a_coords=(0, 1, 2), lam=lam, lift_d=50, target_err=0.3)); D, d_e = 50, 10
    gen = torch.Generator().manual_seed(9_000_000 + 1000 * d_e + seed)
    b = torch.randint(0, d_e, (D,), generator=gen); sg = torch.randint(0, 2, (D,), generator=gen).double()
    xmap = lambda Y: sg * Y[..., b] + (1 - sg) * (1 - Y[..., b])
    Ys = torch.cat([sobol(2**16, d_e, 777), torch.rand(2**14, d_e, generator=torch.Generator().manual_seed(1), dtype=torch.double)])
    with torch.no_grad(): Us = task.U(xmap(Ys))
    starts = Ys[Us.topk(64).indices]
    def fun(z):
        y = torch.tensor(z, dtype=torch.double, requires_grad=True); u = task.U(xmap(y).unsqueeze(0)).squeeze(0)
        (g,) = torch.autograd.grad(u, y); return -u.item(), -g.numpy()
    best = float(Us.max())
    for y0 in starts:
        r = minimize(fun, y0.numpy(), jac=True, method='L-BFGS-B', bounds=[(0, 1)] * d_e, options={'maxiter': 2000, 'ftol': 1e-15, 'gtol': 1e-12})
        with torch.no_grad(): best = max(best, float(task.U(xmap(torch.tensor(np.clip(r.x, 0, 1))).unsqueeze(0))))
    print(prob, seed, 'heavier-search floor', round((U_OPT[prob] - best) / task.s, 3), flush=True)
