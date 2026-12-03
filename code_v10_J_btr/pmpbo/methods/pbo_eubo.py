"""Standard PBO on whole designs: logit PairwiseGP on [0,1]^D + EUBO (analytic q=2 form of qEUBO; identical objective). DESIGN comparisons only, no simulator. Recommends argmax of the posterior mean."""
from .core import run_engine


def run(problem_cfg, method_cfg, budget: int, seed: int) -> dict:
    return run_engine("pbo_eubo", problem_cfg, method_cfg, budget, seed)
