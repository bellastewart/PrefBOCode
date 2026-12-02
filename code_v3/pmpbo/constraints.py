"""Constraint handling shared by every simulator-equipped method (v3, notes/16_constraints.md).

All settings here were fixed before any method was run on an evaluation task:

* Constraint model: independent GPs (BoTorch ``SingleTaskGP``, the same call as the outcome model) on the simulator's
  bilog-transformed, normalised constraints (``Task.simulate_constraints``); c <= 0 = satisfied.
* Probability of feasibility  PoF(x) = prod_j Phi(-mu_j(x) / sd_j(x)).
* ``TAU_DUEL = 0.5``: designs that may enter the plausible-optimal set (and hence a duel) are "probably feasible".
* ``TAU_REC = 0.95``: a recommendation, and a design shown to the human without having been simulated, must be
  feasible with probability 0.95 under the constraint model. A design that has been simulated has PoF 1 or 0 (its
  observed feasibility; the simulator is noise-free).
* The feasibility ORACLE (ablation ``pbo_v2_beta1_feasoracle`` only) replaces PoF by the true feasibility indicator.

Nothing in this module is tuned per task.
"""
from __future__ import annotations

import math

import torch
from torch import Tensor

from . import models as M
from .problems import sobol

TAU_DUEL = 0.5
TAU_REC = 0.95
CAND_POOL = 4096  # Sobol pool from which the admissible fresh candidates of a round are taken
PEN_K = 100.0  # weight of the log-PoF shortfall in the penalised posterior mean (latent units; only steers the local search)


def fit_constraint_model(X: Tensor, C: Tensor):
    """Independent GPs on the simulated (bilog) constraints; same model class and fit as the outcome model."""
    return M.fit_outcome_model(X, C)


KNOWN_BAD = -1e3  # "log PoF" of a design that was simulated and found infeasible


def log_pof(cm, X: Tensor, Xs: Tensor | None = None, Cs: Tensor | None = None) -> Tensor:
    """log PoF at designs X (n, D) under the constraint model; differentiable in X.

    If the simulated designs ``Xs`` and their constraint values ``Cs`` are given, a design that HAS been simulated gets
    its observed feasibility (log PoF = 0 if every constraint is satisfied, KNOWN_BAD otherwise) instead of the GP's
    value: the simulator is noise-free, while the GP (inferred noise) can leave PoF near 0.5 at a simulated design
    that lies close to the boundary."""
    post = cm.posterior(X.unsqueeze(-2))
    mu, sd = post.mean.squeeze(-2), post.variance.squeeze(-2).clamp_min(1e-18).sqrt()
    lp = torch.special.log_ndtr(-mu / sd).sum(-1)
    if Xs is not None and len(Xs):
        with torch.no_grad():
            dist, idx = torch.cdist(X.detach(), Xs, compute_mode="donot_use_mm_for_euclid_dist").min(-1)  # exact distances
            hit = dist < 1e-9
            known = torch.where((Cs[idx] <= 0).all(-1), torch.zeros_like(dist), torch.full_like(dist, KNOWN_BAD))
        lp = torch.where(hit, known, lp)
    return lp


def oracle_log_pof(task):
    """True feasibility as a 'log PoF' (0 if feasible, very negative and decreasing in the violation otherwise)."""

    def f(X: Tensor) -> Tensor:
        with torch.no_grad():
            feas, v = task.feasible(X), task.violation(X)
        return torch.where(feas, torch.zeros_like(v), -1e3 * (1.0 + v))

    return f


def constrained_argmax(fn, lp_fn, D: int, seed: int, tau: float, extra: Tensor | None = None, raw: int = 1024, restarts: int = 6,
                       maxiter: int = 60, grad: bool = True) -> tuple[Tensor, bool]:
    """argmax of fn over {x in [0,1]^D : log PoF(x) >= log tau}.

    Sobol candidates (+ ``extra``); L-BFGS-B on the penalised objective fn + PEN_K * min(0, logPoF - log tau) from the
    best candidates (skipped with ``grad=False``, e.g. for the non-smooth oracle indicator); hard filter; then a
    derivative-free polish (shrinking Gaussian perturbations of the incumbent, kept when admissible and better).
    Returns (x, admissible). If no candidate is admissible, the candidate with the largest PoF is returned with
    admissible = False."""
    from .methods.core import maximize_fn

    lt = math.log(tau)
    pool = sobol(raw, D, seed)
    if extra is not None and len(extra):
        pool = torch.cat([pool, extra.to(torch.double)])

    def pen(X: Tensor) -> Tensor:
        return fn(X) + PEN_K * (lp_fn(X) - lt).clamp(max=0.0)

    if grad:
        with torch.no_grad():
            ok0 = lp_fn(pool) >= lt
        starts = pool[ok0] if bool(ok0.any()) else pool
        x1 = maximize_fn(pen, D, seed=seed + 1, extra=starts, raw=8, restarts=restarts, maxiter=maxiter)
        pool = torch.cat([pool, x1.unsqueeze(0)])
    with torch.no_grad():
        lp, val = lp_fn(pool), torch.nan_to_num(fn(pool), nan=-float("inf"))
        ok = lp >= lt
        if not bool(ok.any()):
            return pool[lp.argmax()].clone(), False
        val = torch.where(ok, val, torch.full_like(val, -float("inf")))
        xb, vb = pool[val.argmax()].clone(), float(val.max())
        g = torch.Generator().manual_seed(seed + 2)
        for sd in (0.05, 0.02, 0.005, 0.001):
            P = (xb + sd * torch.randn(128, D, generator=g, dtype=torch.double)).clamp(0, 1)
            v = torch.where(lp_fn(P) >= lt, torch.nan_to_num(fn(P), nan=-float("inf")), torch.full((len(P),), -float("inf"), dtype=torch.double))
            if float(v.max()) > vb:
                xb, vb = P[v.argmax()].clone(), float(v.max())
    return xb, True


def annotate_log(log: dict, task, scorer) -> dict:
    """Audit fields for constrained tasks, added to EVERY method's log after the run (the methods never see them):
    feasibility and violation of every queried design and of every recommendation, the share of human comparisons
    that involved at least one infeasible design, and the feasible-regret of each recommendation."""
    if not getattr(task, "constrained", False):
        return log
    n_h = n_bad = n_d = n_d_bad = 0
    for q in log["queries"]:
        if q["type"] in ("S", "U"):
            q["feas"] = scorer.feasibility(q["x"])["feasible"]
            continue
        if q.get("x1") is None:  # hypothetical outcome vectors: no design behind them
            continue
        f1, f2 = scorer.feasibility(q["x1"]), scorer.feasibility(q["x2"])
        q["feas1"], q["feas2"], q["viol1"], q["viol2"] = f1["feasible"], f2["feasible"], f1["violation"], f2["violation"]
        bad = not (f1["feasible"] and f2["feasible"])
        n_h += 1
        n_bad += bad
        if q["type"] == "D":
            n_d += 1
            n_d_bad += bad
    for cp in log["checkpoints"]:
        f = scorer.feasibility(cp["x_rec"])
        cp["feasible"], cp["violation"] = f["feasible"], f["violation"]
        cp["regret_feas"] = (scorer.u_opt - f["U"]) if f["feasible"] else None  # regret among feasible recommendations
    last = log["checkpoints"][-1]
    log["final"].update({k: last[k] for k in ("feasible", "violation", "regret_feas")})
    sims = [q for q in log["queries"] if q["type"] in ("S", "U")]
    log["constraints"] = {
        "human": task.cfg.human, "pen_delta": task.pen_delta, "pen_margin": task.cfg.pen_margin, "v_med": task.stats["v_med"],
        "feasible_fraction": task.stats["feasible_fraction"], "con_scale": task.prob.con_scale.tolist(),
        "n_comparisons_with_designs": n_h, "n_comparisons_infeasible": int(n_bad), "share_infeasible_comparisons": n_bad / max(n_h, 1),
        "n_design_duels": n_d, "n_design_duels_infeasible": int(n_d_bad), "share_infeasible_design_duels": (n_d_bad / n_d) if n_d else None,
        "n_sims": len(sims), "n_sims_feasible": int(sum(q["feas"] for q in sims)),
        "regret_definition": "u_opt = feasible optimum of U; regret = u_opt - U_c(x_rec), U_c = U - pen_delta * (1 + v / (v + v_med)) for infeasible x_rec",
    }
    return log
