"""Composite-aware baseline (the N_O = 0 special case of ours_joint): simulations + DESIGN comparisons only, joint additive pairwise model k_y(h_hat(x), h_hat(x')) + rho k_a(x, x'). No outcome comparisons."""
from .core import run_engine


def run(problem_cfg, method_cfg, budget: int, seed: int) -> dict:
    return run_engine("sim_design_composite", problem_cfg, method_cfg, budget, seed)
