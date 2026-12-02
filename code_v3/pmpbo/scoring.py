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
N_SPREAD = 16  # constrained optimum: additional SLSQP starts spread over the feasible region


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


def find_optimum_constrained(task: Task, n_starts: int = OPT_STARTS) -> dict:
    """Feasible optimum of U (v3, notes/16) and the box optimum.

    Box optimum: ``find_optimum`` on the same task without constraints. Feasible optimum: the best feasible point of
    2^18 Sobol designs, then SLSQP (autograd gradients of U and of the normalised constraints when available) from the
    best feasible Sobol points and from the best points under a quadratic-free exact penalty, accepted only when
    feasible within FEAS_TOL; then a derivative-free polish (shrinking Gaussian perturbations, feasible and better).
    Stored checks: ``sobol_best`` (lower bound), ``n_agree`` (SLSQP starts ending within 1e-6 of the best value),
    ``polish_gain`` (what the derivative-free polish still found), ``active`` (constraints within 1e-4 of zero at the
    optimum), ``max_infeasible_Uc`` is checked in ``find_refs``."""
    from dataclasses import replace

    from .problems import FEAS_TOL

    box = _find_optimum_box(task)  # same U (same c_a, s) as the constrained task, constraints ignored
    d = task.d_native
    X = sobol(2**18, d, OPT_SEED)
    with torch.no_grad():
        U = torch.cat([task.U(c) for c in X.split(16384)])
        C = torch.cat([task.constraints(c) for c in X.split(16384)])
    feas = (C <= FEAS_TOL).all(-1)
    if not bool(feas.any()):
        raise ValueError(f"{task.cfg.problem}: no feasible Sobol design")
    v = C.clamp_min(0).sum(-1)
    Uf = torch.where(feas, U, torch.full_like(U, -float("inf")))
    best_x, best_u = X[Uf.argmax()].numpy().copy(), float(Uf.max())
    sobol_best = best_u
    use_grad = task.prob.differentiable
    starts = list(X[Uf.topk(min(n_starts, int(feas.sum()))).indices]) + list(X[(U - 10.0 * U.std() * v).topk(n_starts // 2).indices])
    # v3 fix (notes/16, section 4): the best feasible Sobol points can all lie in one basin (CRE24: 32 of 36 starts agreed
    # on a LOCAL optimum, exposed by a negative regret in the pilot). Add starts spread over the whole feasible region:
    # farthest-point sampling among the feasible Sobol designs.
    Xf = X[feas][:20000]
    far_idx = [int(Uf[feas][:20000].argmax())]
    dmin = torch.cdist(Xf, Xf[far_idx]).squeeze(-1)
    for _ in range(min(N_SPREAD, len(Xf)) - 1):
        j = int(dmin.argmax())
        far_idx.append(j)
        dmin = torch.minimum(dmin, torch.cdist(Xf, Xf[j : j + 1]).squeeze(-1))
    starts += list(Xf[far_idx])
    # ... and a global stage that does not rely on SLSQP at all: differential evolution on an exact-penalty objective
    # (two seeds, vectorised); its end points are polished by SLSQP like every other start. On CRE24 79 of 84 SLSQP
    # starts agreed on a point that is 1.2 noise scales below the optimum, so SLSQP agreement alone validates nothing.
    from scipy.optimize import differential_evolution

    def de_obj(Z):
        with torch.no_grad():
            Xz = torch.tensor(Z.T)
            return (-(task.U(Xz) - 1e3 * task.s * task.constraints(Xz).clamp_min(0).sum(-1))).numpy()

    de_vals = []
    for de_seed in (0, 1):
        r = differential_evolution(de_obj, [(0.0, 1.0)] * d, popsize=40, maxiter=400, tol=1e-12, seed=de_seed, vectorized=True, updating="deferred", polish=False)
        starts.append(torch.tensor(r.x))
        de_vals.append(float(-r.fun))

    def fun(z):
        x = torch.tensor(z, dtype=torch.double, requires_grad=use_grad)
        u = task.U(x.unsqueeze(0)).squeeze(0)
        if use_grad:
            (g,) = torch.autograd.grad(u, x)
            return -u.item(), -g.numpy()
        return -u.item()

    def con(z):
        with torch.no_grad():
            return -task.constraints(torch.tensor(z, dtype=torch.double).unsqueeze(0)).squeeze(0).numpy()

    def con_jac(z):
        x = torch.tensor(z, dtype=torch.double, requires_grad=True)
        return -torch.autograd.functional.jacobian(lambda t: task.constraints(t.unsqueeze(0)).squeeze(0), x).numpy()

    cons = [{"type": "ineq", "fun": con, **({"jac": con_jac} if use_grad else {})}]
    finals = []
    for x0 in starts:
        try:
            res = minimize(fun, x0.numpy(), jac=use_grad, method="SLSQP", bounds=[(0.0, 1.0)] * d, constraints=cons, options={"maxiter": 150, "ftol": 1e-13})
        except Exception:  # noqa: BLE001
            continue
        xr = torch.tensor(np.clip(res.x, 0.0, 1.0))
        with torch.no_grad():
            ok, ur = bool(task.feasible(xr.unsqueeze(0))), float(task.U(xr.unsqueeze(0)))
        if ok and np.isfinite(ur):
            finals.append(ur)
            if ur > best_u:
                best_x, best_u = xr.numpy().copy(), ur
    before = best_u
    gen = torch.Generator().manual_seed(OPT_SEED)
    xb = torch.tensor(best_x)
    for sd in (1e-1, 3e-2, 1e-2, 3e-3, 1e-3, 3e-4, 1e-4, 1e-5):
        for _ in range(6):
            P = (xb + sd * torch.randn(2048, d, generator=gen, dtype=torch.double)).clamp(0, 1)
            with torch.no_grad():
                up = torch.where(task.feasible(P), task.U(P), torch.full((len(P),), -float("inf"), dtype=torch.double))
            if float(up.max()) > best_u:
                xb, best_u = P[up.argmax()].clone(), float(up.max())
        try:  # re-run SLSQP from the polished point
            res = minimize(fun, xb.numpy(), jac=use_grad, method="SLSQP", bounds=[(0.0, 1.0)] * d, constraints=cons, options={"maxiter": 300, "ftol": 1e-13})
            xr = torch.tensor(np.clip(res.x, 0.0, 1.0))
            with torch.no_grad():
                if bool(task.feasible(xr.unsqueeze(0))) and float(task.U(xr.unsqueeze(0))) > best_u:
                    xb, best_u = xr.clone(), float(task.U(xr.unsqueeze(0)))
        except Exception:  # noqa: BLE001
            pass
    with torch.no_grad():
        cb = task.constraints(xb.unsqueeze(0)).squeeze(0)
        xbox = torch.tensor(box["x_opt_native"]).unsqueeze(0)
        box_feasible = bool(task.feasible(xbox))
    return {"u_opt": best_u, "x_opt_native": xb.tolist(), "u_box": max(box["u_opt"], best_u), "x_box": box["x_opt_native"],
            "box_optimum_feasible": box_feasible, "sobol_best": sobol_best, "n_sobol": len(X), "n_feasible_sobol": int(feas.sum()),
            "n_starts": len(starts), "n_slsqp_feasible": len(finals), "n_agree": int(sum(abs(f - before) < 1e-6 for f in finals)),
            "polish_gain": best_u - before, "de_penalised_values": de_vals, "active": [int(j) for j in (cb.abs() < 1e-4).nonzero().flatten()], "seed": OPT_SEED,
            "gradients": "autograd" if use_grad else "finite differences", "constrained": True}


def find_optimum(task: Task, n_sobol: int | None = None, n_starts: int = OPT_STARTS) -> dict:
    if getattr(task, "constrained", False):
        return find_optimum_constrained(task, n_starts)
    return _find_optimum_box(task, n_sobol, n_starts)


def _find_optimum_box(task: Task, n_sobol: int | None = None, n_starts: int = OPT_STARTS) -> dict:
    """Optimum of U over the whole cube (constraints, if any, ignored)."""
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

    if getattr(task, "constrained", False):
        return find_refs_constrained(task)
    u_opt = get_optimum(task)["u_opt"]
    D, d0 = task.D, task.d_native
    x0 = torch.tensor(get_optimum(Task(replace(task.cfg, lam=0.0)))["x_opt_native"], dtype=torch.double)
    with torch.no_grad():
        if task.A is None or D <= 16:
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


def find_refs_constrained(task: Task) -> dict:
    """Reference levels of a constrained task, all as regret under the penalised utility U_c (notes/16).

    bope_floor: the FEASIBLE maximiser of g(h(x)) alone (what a constraint-aware method that ignores a converges to).
    best_feasible_corner_regret: best feasible vertex of the cube (None if no vertex is feasible);
    best_corner_regret: best vertex under U_c (infeasible vertices penalised).
    random_feasible_60: expected regret of the best of 60 uniformly random FEASIBLE designs;
    random_120: expected regret (under U_c) of the best of 120 uniformly random designs (a 60-duel PBO run shows 120).
    constraint_gain: max_box U - max_feasible U (> 0 iff the constraints are active at the optimum of U).
    max_infeasible_Uc_gap: u_opt - max over infeasible Sobol designs of U_c (>= pen_margin * s by construction)."""
    from dataclasses import replace
    from itertools import product

    o = get_optimum(task)
    u_opt, d = o["u_opt"], task.d_native
    x0 = torch.tensor(get_optimum(Task(replace(task.cfg, lam=0.0)))["x_opt_native"], dtype=torch.double)
    X = sobol(2**16, d, OPT_SEED + 1)
    with torch.no_grad():
        V = torch.tensor(list(product([0.0, 1.0], repeat=d)), dtype=torch.double)
        fv, ucv, uv = task.feasible(V), task.U_c(V), task.U(V)
        floor = u_opt - float(task.U_c(x0.unsqueeze(0)))
        Uc, feas, U = task.U_c(X), task.feasible(X), task.U(X)

    def best_of(vals: Tensor, n: int) -> float:  # E[max of n iid draws] from the empirical distribution
        s = vals.sort().values
        k = torch.arange(1, len(s) + 1, dtype=torch.double) / len(s)
        w = k**n - (k - 1.0 / len(s)) ** n
        return float((w * s).sum())

    return {"best_corner_regret": u_opt - float(ucv.max()), "best_corner_exact": True,
            "best_feasible_corner_regret": (u_opt - float(uv[fv].max())) if bool(fv.any()) else None, "n_feasible_corners": int(fv.sum()),
            "bope_floor": floor, "s": task.s, "pen_delta": task.pen_delta, "constraint_gain": o["u_box"] - u_opt,
            "feasible_fraction": float(feas.double().mean()),
            "random_feasible_60": u_opt - best_of(U[feas], 60) if int(feas.sum()) >= 60 else None,
            "random_120": u_opt - best_of(Uc, 120),
            "max_infeasible_Uc_gap": u_opt - float(Uc[~feas].max()) if bool((~feas).any()) else None,
            "sd_latent": float(U[feas].std() / task.s), "sd_latent_Uc": float(Uc.std() / task.s)}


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
        """True utility of a recommendation; constrained tasks: the penalised utility U_c (the same for every method)."""
        with torch.no_grad():
            return float(self.task.U_c(x.reshape(1, -1).to(torch.double)))

    def feasibility(self, x: Tensor) -> dict:
        """Audit record of one design: feasible?, total normalised violation, unpenalised U."""
        x = torch.as_tensor(x, dtype=torch.double).reshape(1, -1)
        with torch.no_grad():
            return {"feasible": bool(self.task.feasible(x)), "violation": float(self.task.violation(x)), "U": float(self.task.U(x))}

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
    return {"key": cfg.key(), "u_opt": opt["u_opt"], "s": task.s, "std_g": task.std_g, "c_a": task.c_a, **get_refs(task)}
