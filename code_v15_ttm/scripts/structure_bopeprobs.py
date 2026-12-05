#!/usr/bin/env python
"""Method-free structure of the screened truss cells (notes/28 section 5 notions), notes/33.
  unimodality: share of 32 L-BFGS starts (random + 8 corners) on g(h(x)) that reach the best value (within 0.05 s);
  separability: regret (s) of the design 'x_S at the bump centre, all other coordinates maximising g(h)' under U;
  boundary share of x*; regret of the lambda = 0 optimum (= BOPE floor, from the cache).
    python scripts/structure_bopeprobs.py out.json
"""
import json, os, sys, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import numpy as np, torch
torch.set_num_threads(1)
from scipy.optimize import minimize
from pmpbo.scoring import get_optimum
from pmpbo.task import Task, TaskConfig

CELLS = [("TRUSS25g", (0, 1, 2), 0.496), ("TRUSS25", (0, 1, 5), 0.891), ("TRUSS72g", (0, 1, 2), 0.323),
         ("TRUSS72", (0, 4, 12), 0.747), ("TRUSS120", (0, 1, 2), 3.58)]


def lbfgs(f, x0, D, fixed=None):
    free = [i for i in range(D) if not fixed or i not in fixed]
    base = torch.tensor(x0, dtype=torch.double)

    def fun(z):
        x = base.clone(); xf = torch.tensor(z, dtype=torch.double, requires_grad=True)
        x = x.index_put((torch.tensor(free),), xf)
        u = f(x.unsqueeze(0)).squeeze(0)
        (g,) = torch.autograd.grad(u, xf)
        return -u.item(), -g.numpy()
    r = minimize(fun, base[free].numpy(), jac=True, method="L-BFGS-B", bounds=[(0, 1)] * len(free), options={"maxiter": 500})
    x = base.clone(); x[free] = torch.tensor(np.clip(r.x, 0, 1))
    return x, -r.fun


rows = []
for p, S, lam in CELLS:
    t = Task(TaskConfig(problem=p, g="chebyshev", a="bump", a_coords=S, held_back=None, lam=lam))
    t0 = Task(TaskConfig(problem=p, g="chebyshev", a="bump", a_coords=S, held_back=None, lam=0.0))
    o, s, D = get_optimum(t), t.s, t.D
    xo = torch.tensor(o["x_opt_native"], dtype=torch.double)
    gh = lambda X: t.g(t.h(X))  # noqa: E731
    g = torch.Generator().manual_seed(3)
    starts = [torch.rand(D, generator=g, dtype=torch.double) for _ in range(24)] + [(torch.rand(D, generator=g) < 0.5).double() for _ in range(8)]
    vals = [lbfgs(gh, x0.tolist(), D)[1] for x0 in starts]
    best = max(vals + [float(gh(xo.unsqueeze(0)))])
    share = float(np.mean([v >= best - 0.05 * s for v in vals]))
    # separability: S at the bump centre, the rest maximising g(h) (started from x*)
    c = [0.3 if k % 2 == 0 else 0.7 for k in range(len(S))]
    x0 = xo.clone(); x0[list(S)] = torch.tensor(c, dtype=torch.double)
    xsep, _ = lbfgs(gh, x0.tolist(), D, fixed=set(S))
    with torch.no_grad():
        sep = (o["u_opt"] - float(t.U(xsep.unsqueeze(0)))) / s
    rows.append(dict(problem=p, d=D, unimodal_share=share, median_deficit_s=float(np.median([(best - v) / s for v in vals])),
                     separable_regret_s=sep, boundary_share=float(((xo < 1e-3) | (xo > 1 - 1e-3)).double().mean()),
                     n_coords_moved_by_a=int(((xo - get_optimum_x0).abs() > 1e-3).sum()) if (get_optimum_x0 := torch.tensor(get_optimum(t0)["x_opt_native"])) is not None else None))
    print(json.dumps(rows[-1]), flush=True)
json.dump(rows, open(sys.argv[1], "w"), indent=1)
