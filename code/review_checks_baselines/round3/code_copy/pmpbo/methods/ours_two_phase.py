"""Ours, two-phase with FIXED OFFSET. Phase 1 = BOPE (simulations + outcome comparisons). Phase 2 = design comparisons chosen by EUBO under a PairwiseGP on designs whose prior mean is the offset g_hat(h_hat(x)); simulations continue (qLogNEI on g_hat(y) + a_hat(x)). Recommends argmax of the offset-model posterior mean = g_hat(h_hat(x)) + a_hat(x). Phase split: MethodConfig.frac_outcome."""
from .core import run_engine


def run(problem_cfg, method_cfg, budget: int, seed: int) -> dict:
    return run_engine("ours_two_phase", problem_cfg, method_cfg, budget, seed)
