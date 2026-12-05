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


def _v3(kind, **over):
    def f(problem_cfg, method_cfg, budget, seed):
        from .v3 import run_v3

        return run_v3(kind, problem_cfg, method_cfg, budget, seed, **{"schedule": "adaptive", "beta": 1.0, **over})

    return f


def _btp(problem_cfg, method_cfg, budget, seed):
    from .bope_then_pick import run as r

    return r(problem_cfg, method_cfg, budget, seed)


# v3 engine (methods/v3.py, notes/26). beta = 1 as in the v2 main methods. Everything after the first three is an ablation.
REGISTRY.update({
    "ours_v3": _v3("ours_v3"),
    "sim_design_composite_v3": _v3("sim_design_composite_v3"),
    "pbo_v3": _v3("pbo_v3"),
    "ours_v3_pool": _v3("ours_v3", cont=False),  # ablation of change 1 (v2 candidate set)
    "pbo_v3_pool": _v3("pbo_v3", cont=False),  # = pbo_v2_beta1 run through the v3 loop (check)
    "ours_v3_costaware": _v3("ours_v3", act3="reduction"),  # ablation of change 2 (v2's cost-aware three-action rule)
    "ours_v3_nosim": _v3("ours_v3", sim3="none"),  # ablation of change 3 (initial simulations only)
    "ours_v3_O30": _v3("ours_v3", n_O_fixed=30),  # fixed-share control: 30 outcome duels, then design duels
    "bope_then_pick": _btp,
    # round 3 (notes/26 section 9). *_sparse: SAAS prior on the design lengthscales. *_knownS: a DIFFERENT INFORMATION
    # SETTING — the method is told which design coordinates the unmeasured part depends on.
    "ours_v3_sparse": _v3("ours_v3", ka_saas=True),
    "sim_design_composite_v3_sparse": _v3("sim_design_composite_v3", ka_saas=True),
    "pbo_v3_sparse": _v3("pbo_v3", ka_saas=True),
    "ours_v3_knownS": _v3("ours_v3", ka_known_S=True),
    "sim_design_composite_v3_knownS": _v3("sim_design_composite_v3", ka_known_S=True),
    "pbo_v3_knownS": _v3("pbo_v3", ka_known_S=True),
    # v16 (review baseline): simulator-informed PBO. Same simulations, schedule and acquisition as
    # sim_design_composite_v3; the preference GP has ONE ARD kernel on z = [x, h_hat(x)] (no g / a split).
    # knownS: k_all(z, z') + rho k_S(x_S, x_S'), as pbo_v3_knownS.
    "sipbo_v3": _v3("sipbo_v3"),
    "sipbo_v3_knownS": _v3("sipbo_v3", ka_known_S=True),
    # v16b: separate lengthscale priors: design dims LogNormal(loc(D)), predicted-outcome dims LogNormal(loc(m)) as in
    # the trade-off part of MOCHI's joint kernel (otherwise identical to sipbo_v3).
    "sipbo_sp_v3": _v3("sipbo_sp_v3"),
    "sipbo_sp_v3_knownS": _v3("sipbo_sp_v3", ka_known_S=True),
})


def run(method: str, problem_cfg, method_cfg, budget: int, seed: int) -> dict:
    return REGISTRY[method](problem_cfg, method_cfg, budget, seed)
