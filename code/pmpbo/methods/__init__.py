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


def run(method: str, problem_cfg, method_cfg, budget: int, seed: int) -> dict:
    return REGISTRY[method](problem_cfg, method_cfg, budget, seed)
