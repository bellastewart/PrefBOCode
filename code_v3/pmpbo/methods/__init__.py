"""Method registry. Every method exposes ``run(problem_cfg, method_cfg, budget, seed) -> log``."""
from dataclasses import replace

from . import bope, oracle, ours_joint, ours_two_phase, pbo_eubo, separate_sum, sim_design_composite
from .core import MethodConfig


def _interleaved(problem_cfg, method_cfg, budget, seed):
    if isinstance(method_cfg, dict):
        method_cfg = MethodConfig(**method_cfg)
    return ours_joint.run(problem_cfg, replace(method_cfg, schedule="interleaved"), budget, seed)


def _fixed_hp(problem_cfg, method_cfg, budget, seed):
    """ours_two_phase with the a-model's kernel hyperparameters fixed at their defaults
    (lengthscales at the prior mode, output scale 1): no MLL fit of the offset model."""
    if isinstance(method_cfg, dict):
        method_cfg = MethodConfig(**method_cfg)
    return ours_two_phase.run(problem_cfg, replace(method_cfg, fix_a_hypers=True), budget, seed)


REGISTRY = {
    "oracle": oracle.run,
    "bope": bope.run,
    "pbo_eubo": pbo_eubo.run,
    "ours_two_phase": ours_two_phase.run,
    "ours_two_phase_fixedhp": _fixed_hp,
    "separate_sum": separate_sum.run,
    "sim_design_composite": sim_design_composite.run,
    "ours_joint": ours_joint.run,
    "ours_joint_interleaved": _interleaved,
}



def _v2(kind, **over):
    def f(problem_cfg, method_cfg, budget, seed):
        from .v2 import run_v2

        return run_v2(kind, problem_cfg, method_cfg, budget, seed, **over)

    return f


# v2 engine (methods/v2.py). Main methods use the three-action rule (schedule='adaptive') and the paper's
# max-variance pairs within the plausible-optimal set (select='mv'); everything else is an ablation.
REGISTRY.update({
    "ours_v2": _v2("ours_v2", schedule="adaptive"),
    "sim_design_composite_v2": _v2("sim_design_composite_v2", schedule="adaptive"),
    "pbo_v2": _v2("pbo_v2", schedule="adaptive"),
    "ours_v2_maxsd": _v2("ours_v2", schedule="adaptive", act_rule="max_sd"),
    "ours_v2_opt": _v2("ours_v2", schedule="adaptive", select="opt"),
    "ours_v2_eubo": _v2("ours_v2", schedule="adaptive", select="eubo"),
    "ours_v2_twophase": _v2("ours_v2", schedule="two_phase"),
    "ours_v2_interleaved": _v2("ours_v2", schedule="interleaved"),
    "ours_v2_offset": _v2("ours_v2_offset", schedule="two_phase"),
    "ours_v2_hyp": _v2("ours_v2", schedule="adaptive", hyp_outcomes=True),
    "ours_v2_hrel": _v2("ours_v2", schedule="adaptive", ka_prior="h_relevance"),
    "ours_v2_beta1": _v2("ours_v2", schedule="adaptive", beta=1.0),
    "ours_v2_beta05": _v2("ours_v2", schedule="adaptive", beta=0.5),
    "sim_design_composite_v2_beta1": _v2("sim_design_composite_v2", schedule="adaptive", beta=1.0),
    "sim_design_composite_v2_beta05": _v2("sim_design_composite_v2", schedule="adaptive", beta=0.5),
    "pbo_v2_beta1": _v2("pbo_v2", schedule="adaptive", beta=1.0),
    "pbo_v2_beta05": _v2("pbo_v2", schedule="adaptive", beta=0.5),
    "ours_v2_beta1_exacth": _v2("ours_v2", schedule="adaptive", beta=1.0, exact_h=True),
    "sim_design_composite_v2_beta1_exacth": _v2("sim_design_composite_v2", schedule="adaptive", beta=1.0, exact_h=True),
    "sim_design_composite_v2_opt": _v2("sim_design_composite_v2", schedule="adaptive", select="opt"),
    "pbo_v2_opt": _v2("pbo_v2", schedule="adaptive", select="opt"),
    "pbo_v2_eubo": _v2("pbo_v2", schedule="adaptive", select="eubo"),
})


# v3 (notes/16): constrained tasks. The simulator methods above handle constraints automatically (feas='auto');
# these are the ablations.
REGISTRY.update({
    # PBO given the TRUE feasibility indicator of any design: a simulator-using method, NOT a preference-only baseline
    "pbo_v2_beta1_feasoracle": _v2("pbo_v2", schedule="adaptive", beta=1.0, feas="oracle"),
    # ours without the simulations that resolve the feasibility of the incumbent
    "ours_v2_beta1_noverify": _v2("ours_v2", schedule="adaptive", beta=1.0, verify_duels=False),
    # ours ignoring the constraints altogether (what v2 would do on a constrained task)
    "ours_v2_beta1_nocon": _v2("ours_v2", schedule="adaptive", beta=1.0, feas="none"),
})


def run(method: str, problem_cfg, method_cfg, budget: int, seed: int) -> dict:
    log = REGISTRY[method](problem_cfg, method_cfg, budget, seed)
    if log["task"].get("constrained"):
        from ..constraints import annotate_log
        from ..scoring import Scorer
        from ..task import Task, TaskConfig

        task = Task(TaskConfig(**log["task"]))
        log = annotate_log(log, task, Scorer(task))
    return log
