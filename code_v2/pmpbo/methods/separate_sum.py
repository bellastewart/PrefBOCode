"""Naive combination baseline: BOPE (on its outcome comparisons + simulations) and standard PBO (on its design comparisons) trained independently with the same schedule as ours_two_phase; recommends argmax of g_hat(h_hat(x)) + U_hat_PBO(x) (plain sum; g(h) is counted twice by construction)."""
from .core import run_engine


def run(problem_cfg, method_cfg, budget: int, seed: int) -> dict:
    return run_engine("separate_sum", problem_cfg, method_cfg, budget, seed)
