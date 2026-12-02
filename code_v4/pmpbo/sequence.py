"""v4: a SEQUENCE of related design problems answered by one person (notes/17).

    U_k(x) = g(h_k(x)) + lambda * a_k(x),   k = 1..K

* g (the trade-off between the measured outcomes) and the noise scale s belong to the person: identical for all k.
* h_k: ONE BOCoDe simulator under K design envelopes (sub-boxes of its native cube, ``TaskConfig.box_lo/box_hi``);
  outcome meaning and normalisation are those of the simulator and identical for all k.
* a_k: interior bump with a problem-specific centre, rescaled per problem (sd(a_k) = sd(g o h_k) at lambda = 1).

One run = one method on the whole sequence with one seed (stateful: what is carried from problem k to k+1 is
defined by the method, see SEQ_METHODS). Human comparisons are budgeted PER PROBLEM.

Bump centres were fixed by a rule before any method was run: for problem k take the first centre of CENTERS,
starting at index k - 1, for which the task passes the screening rule of notes/13 section 7 (BOPE floor >= 3 s,
best-corner regret >= 3 s, 2 <= sd(U)/s <= 30). ``scripts/transfer_tasks.py`` re-derives and checks this.
"""
from __future__ import annotations

from dataclasses import replace

import torch

from .task import Task, TaskConfig

CENTERS = [(0.3, 0.7, 0.3, 0.7), (0.7, 0.3, 0.7, 0.3), (0.3, 0.3, 0.7, 0.7), (0.7, 0.7, 0.3, 0.3), (0.5, 0.5, 0.5, 0.5)]
INVEST_FRAC = 0.3  # 'invest' variant: this share of problem 1's comparisons is spent on hypothetical outcome duels


def _fam(problem: str, boxes: list, centers: list, lam: float = 1.0) -> list[dict]:
    return [dict(problem=problem, g="chebyshev", a="bump", held_back=None, a_coords=(0, 1, 2, 3), a_center=c, lam=lam,
                 box_lo=lo, box_hi=hi) for (lo, hi), c in zip(boxes, centers)]


def _b(lo, hi):
    return (tuple(lo), tuple(hi))


SEQUENCES: dict[str, list[dict]] = {
    # low overlap of the achievable outcome sets: half-width envelopes in different corners of the native cube
    "RE33_far": _fam("RE33", [_b([0, 0, 0, 0], [.5, .5, .5, .5]), _b([0, .5, 0, .5], [.5, 1, .5, 1]), _b([.5, .5, .5, .5], [1, 1, 1, 1])],
                     [CENTERS[0], CENTERS[1], CENTERS[2]]),
    # high overlap: envelopes of width 0.6 shifted by 0.2
    "RE33_shift": _fam("RE33", [_b([0] * 4, [.6] * 4), _b([.2] * 4, [.8] * 4), _b([.4] * 4, [1.] * 4)],
                       [CENTERS[0], CENTERS[1], CENTERS[2]]),
    # second simulator, low overlap
    "RE37_far": _fam("RE37", [_b([0, 0, 0, 0], [.5, .5, .5, .5]), _b([.5, 0, .5, 0], [1, .5, 1, .5]), _b([.5, .5, .5, .5], [1, 1, 1, 1])],
                     [CENTERS[4], CENTERS[2], CENTERS[4]]),
    "RE37_shift": _fam("RE37", [_b([0] * 4, [.6] * 4), _b([.2] * 4, [.8] * 4), _b([.4] * 4, [1.] * 4)],
                       [CENTERS[2], CENTERS[1], CENTERS[4]]),
}

# name -> how the method treats a sequence. Any name of the single-problem registry is run FROM SCRATCH on every problem.
SEQ_METHODS = {
    "ours_v2_beta1_tr": dict(kind="ours_v2", label="ours, g carried over, default action rule"),
    "ours_v2_beta1_tr_mult": dict(kind="ours_v2", mult=True, label="ours, g carried over, outcome-duel value x problems remaining"),
    "ours_v2_beta1_tr_invest": dict(kind="ours_v2", invest=True, label="ours, g carried over, fixed outcome-duel investment in problem 1"),
    # POST-HOC (added after the development results, notes/17 section 0.1): carry ONLY what was learned explicitly about g --
    # the outcome duels and the k_y lengthscales. Earlier problems' design duels and the pooled amplitude are dropped.
    "ours_v2_beta1_tr_invest_oo": dict(kind="ours_v2", invest=True, outcome_only=True, label="ours, ONLY outcome duels carried over, fixed investment in problem 1 (post hoc)"),
    "sim_design_composite_v2_beta1_tr": dict(kind="sim_design_composite_v2", label="simulator + design duels, joint model's g-part carried over"),
    "pbo_v2_beta1_tr": dict(kind="pbo_tr_v2", label="PBO with a shared component over the physical design carried over"),
    "bope_tr": dict(kind="bope", label="BOPE, outcome comparisons (its g model) carried over"),
}


def sequence_tasks(name: str) -> list[TaskConfig]:
    return [TaskConfig(**kw) for kw in SEQUENCES[name]]


def problem_seed(seed: int, k: int) -> int:
    """Seed of problem k (0-based) in the run with sequence seed ``seed``; identical for every method (paired)."""
    return 1000 * int(seed) + k


def _coverage(task: Task, x_opt: torch.Tensor, pts: torch.Tensor) -> dict:
    """DIAGNOSTIC (ground truth; computed after the hand-over, never given to a method): how far the outcome vector
    of this problem's true optimum is from the outcome-space points carried in."""
    with torch.no_grad():
        y = task.h(x_opt.reshape(1, -1))
    if len(pts) == 0:
        return {"n_points": 0, "dist_opt_to_nearest": None, "n_within_0.1": 0}
    d = torch.cdist(y, pts).squeeze(0)
    return {"n_points": len(pts), "dist_opt_to_nearest": float(d.min()), "n_within_0.1": int((d < 0.1).sum())}


def run_sequence(name: str, method: str, mcfg, budget: int, seed: int) -> dict:
    from .methods import REGISTRY
    from .methods.core import MethodConfig, run_engine
    from .methods.v2 import run_v2
    from .util import code_version

    if isinstance(mcfg, dict):
        mcfg = MethodConfig(**mcfg)
    tasks = sequence_tasks(name)
    K = len(tasks)
    spec = SEQ_METHODS.get(method)
    if spec is None and method not in REGISTRY:
        raise KeyError(method)
    logs, carry, carry_log = [], None, []
    for k, tcfg in enumerate(tasks):
        sk = problem_seed(seed, k)
        if spec is None:  # from scratch on every problem
            log = REGISTRY[method](tcfg, mcfg, budget, sk)
            cov = None
        elif spec["kind"] == "bope":
            log, eng = run_engine("bope", tcfg, replace(mcfg, name=method), budget, sk, carry=carry, return_engine=True)
            cov = _coverage(eng.task, eng.scorer.x_opt, torch.tensor(carry["Yo"], dtype=torch.double).reshape(-1, eng.m)) if carry else None
            carry = {"Yo": eng.Yo.tolist(), "co": [list(map(int, c)) for c in eng.co]}
        else:
            over = dict(schedule="adaptive", beta=1.0, name=method)
            if spec.get("mult"):
                over["o_gain_mult"] = float(K - k)  # problems the answer serves: this one and the remaining ones
            if spec.get("invest") and k == 0:
                over["n_invest"] = int(round(INVEST_FRAC * budget))
            log, eng = run_v2(spec["kind"], tcfg, mcfg, budget, sk, carry=carry, return_engine=True, **over)
            cov = None
            if carry is not None and not eng.zfeat:
                pts = [eng.Yw[: eng.n_carried["O"]], eng.Yl[: eng.n_carried["O"]], eng.Pw[:, : eng.m], eng.Pl[:, : eng.m]]
                cov = _coverage(eng.task, eng.scorer.x_opt, torch.cat(pts))
            carry = eng.export_carry()
            if spec.get("outcome_only"):
                from .laplace import S2_PRIOR

                carry["past"], carry["shared_theta"]["log_s2"] = [], S2_PRIOR[0]
            # hand over a JSON round trip of the state: no object of problem k can survive into problem k + 1
            import json

            carry = json.loads(json.dumps(carry))
        log["problem_index"], log["problem_seed"], log["carried_coverage_diag"] = k, sk, cov
        carry_log.append(log.get("carried_in"))
        logs.append(log)
    return {"sequence": name, "task_key": "sequence:" + name, "K": K, "method_name": method, "transfer": spec is not None,
            "method_label": spec["label"] if spec else method + " from scratch on every problem", "seed": seed, "budget": budget,
            "problems": logs, "carried_in": carry_log, "final_regret": [l["final"]["regret"] for l in logs],
            "noise_scale_s": logs[0]["noise_scale_s"], "code_version": code_version(), "invest_frac": INVEST_FRAC}
