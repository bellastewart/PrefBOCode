#!/usr/bin/env python
"""Second pass over reference_numbers.json (hidden functions only; no method run). Replaces two columns whose first
version had an artefact, and re-renders the tables.

Artefact of the first pass: the cached optimiser x* of U was a member of the dense pool. (a) In a finite sample a point
is "non-dominated" unless a SAMPLE point dominates it, so x* was counted as on the front whenever the sample was too
sparse to contain a dominating design (r1 = 0.0 on six m = 3 tasks). (b) In d = 6-7 a pool of 2^17 points is sparse, so
the polished x* out-ranked every pool design further than the separation from the maximiser of g(h) and entered the
"top-k" (r2 = 0.0 on four RE42 tasks). The first-pass values are kept in the JSON as r1_true_2e15/2e17 and r2_firstpass_*.

r1_eps  Pareto floor with a dominance TEST instead of a sample filter. A design x0 is called eps-dominated when some
        design improves EVERY measured outcome by more than eps (normalised outcome units; eps = 0.005 = half a percent
        of the outcome range; 0.02 as sensitivity). The test maximises min_j (h_j(x) - h_j(x0)) from x0 itself and from
        the best dense-sample points (L-BFGS-B on a soft minimum). Candidates are the sample-non-dominated designs (2^15
        Sobol, x* first), tried in decreasing U; r1_eps is the regret of the first candidate that is not eps-dominated
        (at most CAP candidates are tried; r1_capped marks a task where none passed, the value is then a LOWER bound).
r2      top-k floor from the pool that bope_then_pick builds (the maximiser of g(h) in the place of the BOPE
        recommendation; 8,192 Sobol designs; 8,192 Sobol designs in a box of half-width 0.25 around it), WITHOUT x*.
        Also the loss in g(h) of the k-th candidate (in s), i.e. how much measured utility the screening gives up.
"""
import json, os, sys, warnings

warnings.filterwarnings("ignore")
import reference_numbers as R  # sets the path / environment
import numpy as np, torch
from dataclasses import replace
from scipy.optimize import minimize
from botorch.utils.multi_objective.pareto import is_non_dominated
from pmpbo.problems import sobol
from pmpbo.scoring import get_optimum
from pmpbo.task import Task, TaskConfig

CAP, TAU = 40, 0.002


def dom_margin(task, x0, Xd, Hd, grad):
    """max over x of min_j (h_j(x) - h_j(x0)): > eps means x0 is eps-dominated."""
    with torch.no_grad():
        h0 = task.h(x0[None])[0]
        marg = (Hd - h0).min(-1).values
    starts = [x0] + [Xd[i] for i in marg.topk(2).indices]
    best = float(marg.max())
    if not grad:
        return best

    def f(z):
        x = torch.tensor(z, dtype=torch.double, requires_grad=True)
        dlt = task.h(x[None])[0] - h0
        v = -TAU * torch.logsumexp(-dlt / TAU, 0)
        (g,) = torch.autograd.grad(v, x)
        return -v.item(), -g.numpy()

    for s in starts:
        res = minimize(f, s.numpy(), jac=True, method="L-BFGS-B", bounds=[(0, 1)] * task.D, options={"maxiter": 60})
        with torch.no_grad():
            best = max(best, float((task.h(torch.tensor(np.clip(res.x, 0, 1))[None])[0] - h0).min()))
    return best


def refine(row, t):
    cfg = TaskConfig(problem=t["problem"], g=t["g"], a=t["a"], a_coords=tuple(t["a_coords"] or (0, 1)), lam=t["lam"])
    task = Task(cfg)
    D, s = task.D, task.s
    u_opt = get_optimum(task)["u_opt"]
    x_opt = torch.tensor(get_optimum(task)["x_opt_native"], dtype=torch.double)
    x_g = torch.tensor(get_optimum(Task(replace(cfg, lam=0.0)))["x_opt_native"], dtype=torch.double)
    reg = lambda U: (u_opt - float(U)) / s  # noqa: E731
    grad = task.prob.differentiable
    # ---- r1 with a dominance test
    Xd = sobol(2**15, D, R.DENSE_SEED)
    with torch.no_grad():
        Hd, Ud = task.h(Xd), task.U(Xd)
    nd = is_non_dominated(Hd)
    order = nd.nonzero().squeeze(-1)[Ud[nd].argsort(descending=True)]
    cands = [x_opt] + [Xd[i] for i in order[: CAP - 1]]
    for eps in (0.005, 0.02):
        val, capped, n_tried = None, True, 0
        for x0 in cands:
            n_tried += 1
            if dom_margin(task, x0, Xd, Hd, grad) <= eps:
                with torch.no_grad():
                    val, capped = reg(task.U(x0[None])), False
                break
        if capped:
            with torch.no_grad():
                val = reg(task.U(cands[-1][None]))
        row[f"r1_eps{eps:g}"], row[f"r1_eps{eps:g}_capped"], row[f"r1_eps{eps:g}_tried"] = val, capped, n_tried
    row["xopt_dom_margin"] = dom_margin(task, x_opt, Xd, Hd, grad)
    # ---- r2 from the pool of bope_then_pick
    for k_ in [k for k in list(row) if k.startswith("r2_k") and "firstpass" not in k]:
        row["r2_firstpass_" + k_[3:]] = row.pop(k_)
    gl = sobol(8192, D, 7919 + 1)
    loc = (x_g + 0.5 * (sobol(8192, D, 7919 + 2) - 0.5)).clamp(0, 1)
    pool = torch.cat([x_g[None], gl, loc])
    with torch.no_grad():
        G, U = task.g(task.h(pool)), task.U(pool)
    for sep in (0.05, 0.1, 0.2):
        idx = R.greedy_topk(G, pool, 20, sep)
        for k in (5, 10, 20):
            row[f"r2_k{k}_sep{sep:g}"] = reg(U[idx[:k]].max())
            row[f"r2_gloss_k{k}_sep{sep:g}"] = float(G[idx[0]] - G[idx[k - 1]]) / s
    row["r2_k1"] = reg(U[0])
    return row


def project(row, t, n_top=20):
    """r1_proj: regret of the best design ON the front found by projecting x* and the n_top best sampled designs (by U)
    onto the front (from x0, maximise the smallest outcome improvement min_j (h_j(x) - h_j(x0)); the maximiser weakly
    dominates x0 and is locally Pareto-optimal). An UPPER bound on the true-front floor: other front designs may be better."""
    cfg = TaskConfig(problem=t["problem"], g=t["g"], a=t["a"], a_coords=tuple(t["a_coords"] or (0, 1)), lam=t["lam"])
    task = Task(cfg)
    D, s = task.D, task.s
    u_opt = get_optimum(task)["u_opt"]
    x_opt = torch.tensor(get_optimum(task)["x_opt_native"], dtype=torch.double)
    Xd = sobol(2**15, D, R.DENSE_SEED)
    with torch.no_grad():
        Ud = task.U(Xd)
    best, moved = -float("inf"), None
    for x0 in [x_opt] + [Xd[i] for i in Ud.topk(n_top).indices]:
        with torch.no_grad():
            h0 = task.h(x0[None])[0]

        def f(z):
            x = torch.tensor(z, dtype=torch.double, requires_grad=True)
            dlt = task.h(x[None])[0] - h0
            v = -TAU * torch.logsumexp(-dlt / TAU, 0)
            (g,) = torch.autograd.grad(v, x)
            return -v.item(), -g.numpy()

        x1 = x0
        if task.prob.differentiable:
            for _ in range(2):  # second pass from the first result (the soft minimum's maximiser can still be improvable)
                res = minimize(f, x1.numpy(), jac=True, method="L-BFGS-B", bounds=[(0, 1)] * D, options={"maxiter": 100})
                x1 = torch.tensor(np.clip(res.x, 0, 1), dtype=torch.double)
        with torch.no_grad():
            u1 = float(task.U(x1[None]))
        if moved is None:
            moved = float((x1 - x0).abs().max())  # how far x* is moved by the projection (sup norm)
            row["r1_proj_xopt"] = (u_opt - u1) / s
        best = max(best, u1)
    row["r1_proj"], row["xopt_proj_move"] = (u_opt - best) / s, moved
    return row


def main():
    path = os.path.join(R.HERE, "reference_numbers.json")
    rows = json.load(open(path))
    tasks = json.load(open(R.FROZEN))["tasks"]
    only = sys.argv[1:]  # optional: problems to (re)compute
    for row, t in zip(rows, tasks):
        assert row["short"] == t["short"]
        if "r1_eps0.005" in row and not (only and t["problem"] in only):
            continue
        refine(row, t)
        print(t["short"], {k: (round(v, 2) if isinstance(v, float) else v) for k, v in row.items() if k.startswith("r1_eps") or k in ("xopt_dom_margin", "r2_k10_sep0.1", "r2_gloss_k10_sep0.1")}, flush=True)
        json.dump(rows, open(path, "w"), indent=1)
    for row, t in zip(rows, tasks):
        if "r1_proj" not in row or (only and t["problem"] in only):
            project(row, t)
            print(t["short"], "r1_proj", round(row["r1_proj"], 2), "from x*", round(row["r1_proj_xopt"], 2), "x* margin", round(row["xopt_dom_margin"], 3), flush=True)
            json.dump(rows, open(path, "w"), indent=1)
    R.attach_stage1(rows)
    R.render(rows)


if __name__ == "__main__":
    main()
