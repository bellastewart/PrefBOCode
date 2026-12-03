"""BOPE (Lin et al. 2022) via BoTorch: simulations + OUTCOME comparisons only. Outcome GP for h, logit PairwiseGP for g on outcome space, EUBO-zeta pair selection, qLogNEI + LearnedObjective for simulations. Recommends argmax of posterior-mean g(h_hat(x)). Ignores a entirely."""
from .core import run_engine


def run(problem_cfg, method_cfg, budget: int, seed: int) -> dict:
    return run_engine("bope", problem_cfg, method_cfg, budget, seed)
