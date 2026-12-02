#!/usr/bin/env python
"""S5 (notes/62): HeSBO subspace-floor check. Ground truth only, no preference queries, no method.

For each d = 50 held-out cell (RE34, RE35, RE41, RE42, RE61; K1 lambda), each seed 0-9 and each d_e in {10 (primary), 5, 20}:
draw a HeSBO count-sketch embedding (Nayebi, Munteanu & Poloczek 2019): every design variable v gets a bucket b(v) uniform in
{0..d_e-1} and a sign sigma(v) in {+1,-1} (torch.Generator seeded 9_000_000 + 1000*d_e + seed; same sketch for every cell);
x_v(y) = y_b(v) if sigma(v) = +1 else 1 - y_b(v), y in [0,1]^d_e (the [-1,1] map x = sigma*y_b rescaled to [0,1]).
Maximise the TRUE U(x(y)) over y with the procedure of scoring.find_optimum: best 24 of 2^14 Sobol points (seed 20261202)
-> L-BFGS-B (autograd, maxiter 1000, ftol 1e-14, gtol 1e-10). floor = (u_opt - max_y U(x(y))) / s, u_opt from the frozen cache.
This floor is a LOWER bound on the regret of any method whose search is restricted to that subspace.
Output: hesbo_floor.csv (cell, d_e, seed, floor_s, floor_gh_s, floor_a_s). Nothing is printed except progress counts."""
import csv
import sys
import time

import numpy as np
import torch
from scipy.optimize import minimize

sys.path.insert(0, sys.argv[1])  # frozen working copy
from pmpbo.problems import sobol  # noqa: E402
from pmpbo.scoring import Scorer  # noqa: E402
from pmpbo.task import Task, TaskConfig  # noqa: E402

torch.set_num_threads(int(sys.argv[3]) if len(sys.argv) > 3 else 4)
CELLS = [("RE34", "chebyshev", 2.72), ("RE35", "chebyshev", 0.893), ("RE41", "chebyshev", 4.15), ("RE42", "target_then_min", 1.13),
         ("RE61", "chebyshev", 1.79)]
TEST = len(sys.argv) > 4 and sys.argv[4] == "devtest"  # functional test on the DEV task only (RE37 L50), 1 seed, d_e = 10
if TEST:
    CELLS = [("RE37", "chebyshev", 3.12)]
DES, SEEDS = ((10,), range(1)) if TEST else ((10, 5, 20), range(10))
out = open(sys.argv[2], "w", newline="")
w = csv.writer(out)
w.writerow(["problem", "g", "lam", "d_e", "seed", "floor_s", "floor_gh_s", "floor_a_s", "u_opt", "u_best"])
t0, n = time.time(), 0
for prob, g, lam in CELLS:
    task = Task(TaskConfig(problem=prob, g=g, a="bump", a_coords=(0, 1, 2), lam=lam, lift_d=50, target_err=0.3))
    sc = Scorer(task)
    D = task.D
    for d_e in DES:
        for seed in SEEDS:
            gen = torch.Generator().manual_seed(9_000_000 + 1000 * d_e + seed)
            b = torch.randint(0, d_e, (D,), generator=gen)
            sg = torch.randint(0, 2, (D,), generator=gen).double()  # 1 -> +1, 0 -> -1

            def xmap(Y):
                Yb = Y[..., b]
                return sg * Yb + (1 - sg) * (1 - Yb)

            Ys = sobol(2**14, d_e, 20261202)
            with torch.no_grad():
                Us = task.U(xmap(Ys))
            starts = Ys[Us.topk(24).indices]

            def fun(z):
                y = torch.tensor(z, dtype=torch.double, requires_grad=True)
                u = task.U(xmap(y).unsqueeze(0)).squeeze(0)
                (gr,) = torch.autograd.grad(u, y)
                return -u.item(), -gr.numpy()

            best_y, best_u = Ys[Us.argmax()].numpy(), float(Us.max())
            for y0 in starts:
                res = minimize(fun, y0.numpy(), jac=True, method="L-BFGS-B", bounds=[(0.0, 1.0)] * d_e,
                               options={"maxiter": 1000, "ftol": 1e-14, "gtol": 1e-10})
                yr = np.clip(res.x, 0.0, 1.0)
                with torch.no_grad():
                    ur = task.U(xmap(torch.tensor(yr)).unsqueeze(0)).item()
                if ur > best_u:
                    best_y, best_u = yr, ur
            x = xmap(torch.tensor(best_y))
            p = sc.parts(x)
            s = task.s
            w.writerow([prob, g, lam, d_e, seed, (sc.u_opt - best_u) / s, p["regret_gh"] / s, p["regret_a"] / s, sc.u_opt, best_u])
            out.flush()
            n += 1
    print(f"{prob} done, {n} optimisations, {time.time() - t0:.0f}s", flush=True)
out.close()
