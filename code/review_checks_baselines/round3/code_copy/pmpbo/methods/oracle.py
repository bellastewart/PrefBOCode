"""Oracle: BO directly on the true utility U (noise-free values of U, no human).

SingleTaskGP on (x, U(x)) + LogEI. It gets the same initial Sobol designs as
the simulator-based methods and then ONE evaluation of U per human-comparison
slot, so its curve can be drawn on the same x-axis (as the "True Utility"
curve of the BOPE paper). Recommendation = best evaluated design.
Evaluations are logged as type 'U' and counted in N_S.
"""
from __future__ import annotations

import warnings

import torch
from botorch.acquisition.analytic import LogExpectedImprovement
from botorch.fit import fit_gpytorch_mll
from botorch.models import SingleTaskGP
from botorch.models.transforms import Standardize
from botorch.optim import optimize_acqf
from gpytorch.mlls import ExactMarginalLogLikelihood

from ..problems import sobol
from ..scoring import Scorer
from ..task import Task, TaskConfig
from ..util import Timer, library_versions, seed_everything
from ..util import audit_fields
from .core import MethodConfig


def run(problem_cfg, method_cfg, budget: int, seed: int) -> dict:
    if isinstance(problem_cfg, dict):
        problem_cfg = TaskConfig(**problem_cfg)
    if isinstance(method_cfg, dict):
        method_cfg = MethodConfig(**method_cfg)
    mc = method_cfg
    task = Task(problem_cfg)
    scorer, timer, D = Scorer(task), Timer(), task.D
    seed_everything(seed)
    bounds = torch.stack([torch.zeros(D), torch.ones(D)]).double()
    n0 = mc.n_init_sim if mc.n_init_sim is not None else 2 * (D + 1)
    X = sobol(n0, D, seed)
    with torch.no_grad():
        U = task.U(X)
    queries = [{"type": "U", "x": x.tolist(), "u": float(u), "how": "sobol_init"} for x, u in zip(X, U)]
    checkpoints = []
    for t in range(1, budget + 1):
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            with timer("fit"):
                model = SingleTaskGP(X, U.unsqueeze(-1), outcome_transform=Standardize(m=1))
                try:
                    fit_gpytorch_mll(ExactMarginalLogLikelihood(model.likelihood, model))
                except Exception:  # noqa: BLE001
                    pass
            with timer("acq"):
                acq = LogExpectedImprovement(model, best_f=U.max())
                x, _ = optimize_acqf(acq, bounds=bounds, q=1, num_restarts=mc.num_restarts, raw_samples=mc.raw_samples)
        x = x.detach()
        with torch.no_grad():
            u = task.U(x)
        X, U = torch.cat([X, x]), torch.cat([U, u])
        queries.append({"type": "U", "x": x[0].tolist(), "u": float(u), "how": "LogEI"})
        if t % mc.checkpoint_every == 0 or t == budget:
            xr = X[U.argmax()]
            checkpoints.append({"n_human": t, "N_S": len(X), "N_O": 0, "N_D": 0, "x_rec": xr.tolist(),
                                "U_rec": scorer.utility(xr), "regret": scorer.regret(xr), "wall_s": round(timer.total(), 3)})
    return {
        "task": task.cfg.to_dict(), "task_key": task.cfg.key(), "method": mc.to_dict(), "kind": "oracle", "budget": budget, "seed": seed,
        "schedule": "U" * budget, "u_opt": scorer.u_opt, "noise_scale_s": task.s, "std_g": task.std_g, "c_a": task.c_a,
        "counts": {"N_S": len(X), "N_O": 0, "N_D": 0, "note": "N_S counts direct evaluations of U; n_human on the checkpoints is the evaluation index"},
        "final": {k: checkpoints[-1][k] for k in ("x_rec", "U_rec", "regret")},
        "checkpoints": checkpoints, "queries": queries, "timing": timer.summary(), "fit_failures": 0, "versions": library_versions(),
        "refs": scorer.refs, "engine": "oracle", **audit_fields(task, scorer),
    }
