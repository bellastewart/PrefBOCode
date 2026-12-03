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


def find_optimum_lifted(task: Task, n_starts: int = OPT_STARTS) -> dict:
    """Optimum of a lifted task over all D variables.

    Starts: (a) the native optimum z* and the best native Sobol points, embedded as x = "every variable of
    group j equals z_j" (then A x = z and x_{1..d0} = z, so U_lift(x) = U_native(z): the lifted optimum is at
    least the native one); (b) the best of 16,384 Sobol points in [0,1]^D. Then L-BFGS-B over all D variables
    (the a-variables x_{1..d0} can move away from z while the rest of their group compensates).
    Checks stored with the result: ``u_native`` (lower bound), ``u_upper`` = max g(h0) + max a (upper bound;
    equality with u_opt at lambda = 0 because the lift is onto)."""
    from dataclasses import replace

    nat = Task(replace(task.cfg, lift_d=None))
    nat_opt = get_optimum(nat)
    d0, D = task.d_native, task.D
    grp = (task.A > 0).double().argmax(0)  # variable -> group
    Zs = sobol(4096, d0, OPT_SEED)
    with torch.no_grad():
        top = Zs[nat.U(Zs).topk(n_starts // 2).indices]
    starts = [torch.tensor(nat_opt["x_opt_native"], dtype=torch.double)[grp]] + [z[grp] for z in top]
    Xs = sobol(2**14, D, OPT_SEED)
    with torch.no_grad():
        Us = task.U(Xs)
    starts += list(Xs[Us.topk(n_starts // 2).indices])

    def fun(z):
        x = torch.tensor(z, dtype=torch.double, requires_grad=True)
        u = task.U(x.unsqueeze(0)).squeeze(0)
        (g,) = torch.autograd.grad(u, x)
        return -u.item(), -g.numpy()

    best_x, best_u = None, -float("inf")
    for x0 in starts:
        res = minimize(fun, x0.numpy(), jac=True, method="L-BFGS-B", bounds=[(0.0, 1.0)] * D, options={"maxiter": 1000, "ftol": 1e-14, "gtol": 1e-10})
        xr = np.clip(res.x, 0.0, 1.0)
        with torch.no_grad():
            ur = task.U(torch.tensor(xr).unsqueeze(0)).item()
        if ur > best_u:
            best_x, best_u = xr, ur
    nat0 = get_optimum(Task(replace(task.cfg, lift_d=None, lam=0.0)))["u_opt"]
    Xa = sobol(2**12, d0, OPT_SEED)
    with torch.no_grad():
        a_max = float(nat.a(Xa).max())
        xa0 = Xa[nat.a(Xa).topk(8).indices]

    def fa(z):
        x = torch.tensor(z, dtype=torch.double, requires_grad=True)
        v = nat.a(x.unsqueeze(0)).squeeze(0)
        (g,) = torch.autograd.grad(v, x)
        return -v.item(), -g.numpy()

    if task.cfg.lam > 0:
        for x0 in xa0:
            a_max = max(a_max, -minimize(fa, x0.numpy(), jac=True, method="L-BFGS-B", bounds=[(0.0, 1.0)] * d0).fun)
    return {"u_opt": best_u, "x_opt_native": best_x.tolist(), "u_native": nat_opt["u_opt"], "u_upper": nat0 + a_max,
            "n_starts": len(starts), "seed": OPT_SEED, "gradients": "autograd", "lifted": True}


def find_optimum(task: Task, n_sobol: int | None = None, n_starts: int = OPT_STARTS) -> dict:
    if task.A is not None:
        return find_optimum_lifted(task, n_starts)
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


REF_FILE = Path(__file__).parent / "data" / "refs.json"


def find_refs(task: Task) -> dict:
    """Reference regrets of two trivial strategies (review notes/12, items 4 and 5).

    best_corner_regret: regret of the best vertex of the design cube. Exact (all 2^d vertices) for native and padded
        tasks (padding is inactive) and for lifted tasks with D <= 16; otherwise the best of 32,768 random vertices
        followed by greedy single-coordinate flips from the best 8 (an UPPER bound on the best-corner regret).
    bope_floor: regret, under this task's U, of the maximiser of g(h(x)) alone (the lambda = 0 optimum), i.e. what a
        method that ignores the unmeasured part converges to. For lifted tasks the maximiser of g(h) is a set; the
        group-constant representative is used.
    """
    from dataclasses import replace
    from itertools import product

    u_opt = get_optimum(task)["u_opt"]
    D, d0 = task.D, task.d_native
    x0 = torch.tensor(get_optimum(Task(replace(task.cfg, lam=0.0)))["x_opt_native"], dtype=torch.double)
    with torch.no_grad():
        if (task.A is None and d0 <= 20) or (task.A is not None and D <= 16):  # notes/33: native d > 20 -> bound below
            n = d0 if task.A is None else D
            V = torch.tensor(list(product([0.0, 1.0], repeat=n)), dtype=torch.double)
            if task.A is None and D > d0:
                V = torch.cat([V, torch.full((len(V), D - d0), 0.5, dtype=torch.double)], -1)
            uc, exact = float(task.U(V).max()), True
        else:
            g = torch.Generator().manual_seed(OPT_SEED)
            V = (torch.rand(2**15, D, generator=g) < 0.5).double()
            U = task.U(V)
            best = V[U.topk(8).indices].clone()
            bu = task.U(best)
            for _ in range(20):
                improved = False
                for j in range(D):
                    W = best.clone()
                    W[:, j] = 1 - W[:, j]
                    wu = task.U(W)
                    better = wu > bu
                    if bool(better.any()):
                        best[better], bu[better], improved = W[better], wu[better], True
                if not improved:
                    break
            uc, exact = float(bu.max()), False
        if task.A is None:
            x0 = torch.cat([x0, torch.full((D - d0,), 0.5, dtype=torch.double)])
        floor = u_opt - float(task.U(x0.unsqueeze(0)))
    return {"best_corner_regret": u_opt - uc, "best_corner_exact": exact, "bope_floor": floor, "s": task.s,
            "sd_latent": float(torch.as_tensor(task.std_g) * (1 + task.cfg.lam**2) ** 0.5 / task.s)}


def get_refs(task: Task) -> dict:
    key = task.cfg.key()
    cache = read_json(REF_FILE)
    if key not in cache:
        cache = locked_json_update(REF_FILE, {key: find_refs(task)})
    return cache[key]


class Scorer:
    def __init__(self, task: Task):
        self.task = task
        opt = get_optimum(task)
        self.u_opt = opt["u_opt"]
        self.refs = get_refs(task)
        xo = torch.tensor(opt["x_opt_native"], dtype=torch.double)
        self.x_opt = xo if task.A is not None else torch.cat([xo, torch.full((task.D - task.d_native,), 0.5, dtype=torch.double)])

    def utility(self, x: Tensor) -> float:
        with torch.no_grad():
            return float(self.task.U(x.reshape(1, -1).to(torch.double)))

    def regret(self, x: Tensor) -> float:
        """Simple regret U(x*) - U(x) in raw U units. Not clamped: a negative
        value would mean the cached optimum is not the optimum (it is logged
        as is so that such a failure is visible)."""
        return self.u_opt - self.utility(x)

    def parts(self, x: Tensor) -> dict:
        """Regret split (raw U units): measured part g(h(x*)) - g(h(x)) and unmeasured part a(x*) - a(x), x* the cached
        optimum of U. They sum to the regret exactly. Used for logging only (never by a method)."""
        if not hasattr(self, "_opt_parts"):
            with torch.no_grad():
                xo = self.x_opt.reshape(1, -1).to(torch.double)
                self._opt_parts = (float(self.task.g(self.task.h(xo))), float(self.task.a(xo)))
        with torch.no_grad():
            xx = x.reshape(1, -1).to(torch.double)
            gh, a = float(self.task.g(self.task.h(xx))), float(self.task.a(xx))
        return {"regret_gh": self._opt_parts[0] - gh, "regret_a": self._opt_parts[1] - a}


def prepare(cfg: TaskConfig) -> dict:
    """Compute and cache ranges, stats and optimum for a task (call once in
    the parent process before fanning out workers)."""
    task = Task(cfg)
    opt = get_optimum(task)
    return {"key": cfg.key(), "u_opt": opt["u_opt"], "s": task.s, "std_g": task.std_g, "c_a": task.c_a, **get_refs(task)}
