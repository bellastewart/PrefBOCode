"""Exact scoring: optimum of the true U and simple regret.

The optimum is found once per task key (problem, g, a, lambda, padding) by a
dense fixed-seed Sobol sample followed by multistart L-BFGS-B from the best
Sobol points, and cached in ``data/optima.json``. Padding coordinates are
inactive, so the search runs over the native coordinates and the cached
optimizer is embedded in the padded cube with padding set to 0.5 (any value
is optimal there).

Regret is reported in raw units of U (NOT divided by the noise scale s).
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import torch
from scipy.optimize import minimize
from torch import Tensor

from .problems import sobol
from .task import Task, TaskConfig
from .util import locked_json_update, read_json

OPT_FILE = Path(__file__).parent / "data" / "optima.json"
OPT_SEED = 20261202
OPT_N = 2**16
OPT_N_OVERRIDE = {"CTS1": 2**11}
OPT_STARTS = 24


def _native_U(task: Task, xn: Tensor) -> Tensor:
    if task.D > task.d_native:
        pad = torch.full((*xn.shape[:-1], task.D - task.d_native), 0.5, dtype=xn.dtype)
        xn = torch.cat([xn, pad], -1)
    return task.U(xn)


def find_optimum(task: Task, n_sobol: int | None = None, n_starts: int = OPT_STARTS) -> dict:
    n = n_sobol or OPT_N_OVERRIDE.get(task.cfg.problem, OPT_N)
    X = sobol(n, task.d_native, OPT_SEED)
    with torch.no_grad():
        U = torch.cat([_native_U(task, c) for c in X.split(8192)])
    order = U.argsort(descending=True)
    best_x, best_u = X[order[0]].numpy().copy(), U[order[0]].item()
    sobol_best = best_u
    use_grad = task.prob.differentiable

    def fun(z):
        x = torch.tensor(z, dtype=torch.double, requires_grad=use_grad)
        u = _native_U(task, x.unsqueeze(0)).squeeze(0)
        if use_grad:
            (g,) = torch.autograd.grad(u, x)
            return -u.item(), -g.numpy()
        return -u.item()

    starts = order[:n_starts] if use_grad else order[: max(2, n_starts // 8)]
    for i in starts:
        res = minimize(fun, X[i].numpy(), jac=use_grad, method="L-BFGS-B", bounds=[(0.0, 1.0)] * task.d_native,
                       options={"maxiter": 500 if use_grad else 60, "ftol": 1e-14, "gtol": 1e-10})
        xr = np.clip(res.x, 0.0, 1.0)
        with torch.no_grad():
            ur = _native_U(task, torch.tensor(xr).unsqueeze(0)).item()
        if ur > best_u:
            best_x, best_u = xr, ur
    return {"u_opt": best_u, "x_opt_native": best_x.tolist(), "sobol_best": sobol_best, "n_sobol": n,
            "n_starts": int(len(starts)), "seed": OPT_SEED, "gradients": "autograd" if use_grad else "finite differences"}


def get_optimum(task: Task) -> dict:
    key = task.cfg.key()
    cache = read_json(OPT_FILE)
    if key not in cache:
        cache = locked_json_update(OPT_FILE, {key: find_optimum(task)})
    return cache[key]


class Scorer:
    def __init__(self, task: Task):
        self.task = task
        opt = get_optimum(task)
        self.u_opt = opt["u_opt"]
        xo = torch.tensor(opt["x_opt_native"], dtype=torch.double)
        self.x_opt = torch.cat([xo, torch.full((task.D - task.d_native,), 0.5, dtype=torch.double)])

    def utility(self, x: Tensor) -> float:
        with torch.no_grad():
            return float(self.task.U(x.reshape(1, -1).to(torch.double)))

    def regret(self, x: Tensor) -> float:
        """Simple regret U(x*) - U(x) in raw U units. Not clamped: a negative
        value would mean the cached optimum is not the optimum (it is logged
        as is so that such a failure is visible)."""
        return self.u_opt - self.utility(x)


def prepare(cfg: TaskConfig) -> dict:
    """Compute and cache ranges, stats and optimum for a task (call once in
    the parent process before fanning out workers)."""
    task = Task(cfg)
    opt = get_optimum(task)
    return {"key": cfg.key(), "u_opt": opt["u_opt"], "s": task.s, "std_g": task.std_g, "c_a": task.c_a}
