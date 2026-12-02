"""Ours with the JOINT additive pairwise model over (y, x, s): outcome comparisons are duels at s=0, design comparisons duels at (h_hat(x), x, s=1); g and a are learned together. Schedule: MethodConfig.schedule = 'two_phase' (default) or 'interleaved'; split = frac_outcome."""
from .core import run_engine


def run(problem_cfg, method_cfg, budget: int, seed: int) -> dict:
    return run_engine("ours_joint", problem_cfg, method_cfg, budget, seed)
