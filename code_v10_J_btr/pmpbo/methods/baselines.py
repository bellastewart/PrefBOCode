"""Additional baselines (notes/21_baselines.md). New module: nothing in the existing engines is changed.

All methods here are OUR implementations / adaptations (no third-party code), with the same simulated human, the same
human budget, the same checkpoints and the same scoring as every other method.

Families
--------
``then_pick`` (B1 ``mobo_then_pick*``, R1 ``random_then_pick*``)
    Stage 1 (no human): N_S simulations. B1: 2(D+1) Sobol designs, then multi-objective BO on the outcome GPs
    (BoTorch qLogNEHVI for m = 2, 3; qLogNParEGO for m >= 4; qLogNEI for m = 1). R1: N_S Sobol designs.
    Stage 2: the engineer chooses among a FINITE candidate set by design comparisons. B1: the non-dominated simulated
    designs (measured outcomes); R1: all simulated designs. The comparison model is the matched Laplace duel GP
    (``laplace.PairModel``, plain ARD kernel on the designs, the priors of ``pbo_v2``), the pair rule is the matched
    rule of the v2 methods restricted to the candidate set (plausible-optimal set with beta = 1, max posterior variance
    of the difference inside it), the recommendation is the candidate with the largest posterior mean.
``bope_then_pick`` (B2)
    Stage 1: BoTorch BOPE exactly as the ``bope`` method (pilot engine, kind 'bope') for ``frac_outcome * budget``
    outcome comparisons; at the hand-over the unused simulation allowance is spent with BOPE's own rule. Stage 2: the
    k designs with the highest posterior mean of g_hat(h_hat(x)), made diverse by a minimum sup-norm separation, are
    screened by design comparisons with the same finite-set picker.
``residual_two_phase`` (B3; adaptation of Theiner et al., arXiv 2603.24138 (AR1 variant), with the learned proxy
    weight of Cercola et al., arXiv 2511.04751)
    Phase 1 (no human): all N_S simulations (80 % space-filling, 20 % expected improvement on the proxy, as in the
    paper's 80/20 split). Phase 2: design duels only; latent utility = c * p(h_hat(x)) + delta(x) with p a GIVEN
    scalar proxy of the measured outcomes, c > 0 a learned scale and delta a zero-mean GP residual.
``fixed_weight_mobo`` (R2)
    No human at all: BO on a fixed equal-weight scalarisation of the outcomes; recommends the incumbent.
"""
from __future__ import annotations

import math
import warnings
from dataclasses import replace

import numpy as np
import torch
from botorch.acquisition.logei import qLogNoisyExpectedImprovement
from botorch.acquisition.multi_objective.logei import qLogNoisyExpectedHypervolumeImprovement
from botorch.acquisition.multi_objective.parego import qLogNParEGO
from botorch.acquisition.objective import GenericMCObjective
from botorch.optim import optimize_acqf
from botorch.sampling.normal import SobolQMCNormalSampler
from botorch.utils.multi_objective.hypervolume import infer_reference_point
from botorch.utils.multi_objective.pareto import is_non_dominated
from scipy.optimize import minimize
from torch import Tensor

from .. import laplace as LP
from .. import models as M
from ..human import Human
from ..problems import sobol
from ..scoring import Scorer
from ..task import Task, TaskConfig
from ..util import Timer, audit_fields, library_versions, seed_everything
from .core import Engine, MethodConfig, _corr, _crmse, maximize_fn
from .v2 import MIN_PAIR_DIST, V2Engine, eubo_matrix, max_var_pair, pair_var, plausible_set

BETA = 1.0  # confidence width of the plausible-optimal set: the value fixed for all v2 methods (notes/13, 0.1.3)
GENEROUS = 4  # generous simulation budget = GENEROUS x default; spent in rounds of q = GENEROUS (same number of model refits)
TOPK, TOPK_SEP = 10, 0.1  # bope_then_pick: number of screened candidates, minimum sup-norm separation (10 % of a variable's range)
NEHVI_MAX_M = 3  # stage 1 of mobo_then_pick: qLogNEHVI up to this number of measured outcomes, qLogNParEGO above (the hypervolume
#                  partitioning with m = 5 did not finish 50 rounds in 6 CPU-minutes at N_def and is unsafe in memory at N_gen)
UNSTICK_AFTER = 3  # round-2 picker: a pair asked this often inside a two-member plausible set gives way to an excluded challenger
EXPLORE_SHARE = 0.8  # residual_two_phase, phase 1: share of space-filling simulations (Theiner et al.: 80 of 100)


# ------------------------------------------------------------------ public scalarisations (no hidden information)
def p_linear(Y: Tensor) -> Tensor:
    """Equal-weight linear scalarisation of the normalised, larger-is-better outcomes."""
    return Y.mean(-1)


def p_chebyshev(Y: Tensor, rho: float = 0.05) -> Tensor:
    """Equal-weight augmented Chebyshev scalarisation with ideal point 1 on the normalised outcomes (ParEGO's form)."""
    wl = (1.0 - Y) / Y.shape[-1]
    return -(wl.max(-1).values + rho * wl.sum(-1))


PROXIES = {"lin": p_linear, "cheb": p_chebyshev}


def n_sims_default(D: int, budget: int, mc: MethodConfig) -> tuple[int, int]:
    """(initial Sobol simulations, total simulations) of the common schedule: 2(D+1) + budget // sim_every."""
    n0 = mc.n_init_sim if mc.n_init_sim is not None else 2 * (D + 1)
    return n0, n0 + budget // mc.sim_every


def greedy_topk(score: Tensor, X: Tensor, k: int, sep: float) -> list[int]:
    """Indices of the k best rows by ``score`` such that accepted rows are pairwise >= sep apart in sup norm."""
    order = score.argsort(descending=True)
    alive = torch.ones(len(X), dtype=torch.bool)
    out: list[int] = []
    for i in order.tolist():
        if not alive[i]:
            continue
        out.append(i)
        if len(out) == k:
            break
        alive &= (X - X[i]).abs().max(-1).values >= sep
    return out


# ------------------------------------------------------------------ finite-set picker
class FinitePicker:
    """Design duels over a finite candidate set F with the matched duel GP (plain ARD kernel on designs, v2 priors).

    Pair rule = the v2 rule restricted to F: plausible-optimal set {x in F: mu(x) - mu(x_hat) + beta sd(x, x_hat) >= 0},
    then the pair of that set with the largest posterior variance of the utility difference. Recommendation = argmax
    of the posterior mean over F. With no duel yet the recommendation is F[0] (callers order F accordingly)."""

    def __init__(self, D: int, beta: float = BETA, rule: str = "mv", unstick: bool = False):
        """rule: 'mv' (round 1; the v2 max-variance pair) | 'challenger' (optimistic challenger against the current best).
        unstick (round 2, 'mv' only): when the plausible set has shrunk to at most two designs and their pair has already
        been asked UNSTICK_AFTER times, ask instead the excluded candidate with the largest upper bound against the
        current best, so that no candidate stays excluded for good on the strength of early answers (notes/27, issue 4).
        The defaults reproduce the round-1 picker exactly."""
        self.D, self.beta, self.rule, self.unstick = D, beta, rule, unstick
        self.asked: dict = {}
        self.n_unstuck = 0
        self.Xw = torch.empty(0, D, dtype=torch.double)
        self.Xl = torch.empty(0, D, dtype=torch.double)
        self.F = torch.empty(0, D, dtype=torch.double)
        self.pm = LP.PairModel(LP.Kern("plain", dim=D), self.Xw, self.Xl)
        self.last = {}

    def set_candidates(self, F: Tensor) -> None:
        self.F = F.double()

    def build(self, refit: bool = True) -> None:
        self.pm = LP.PairModel(LP.Kern("plain", dim=self.D), self.Xw, self.Xl, theta=self.pm.theta)
        if refit:
            self.pm.fit()

    def next_pair(self) -> tuple[int, int] | None:
        F = self.F
        if len(F) < 2:
            return None
        with torch.no_grad():
            mu, cov = self.pm.mean(F), self.pm.cov(F)
        vt = pair_var(cov)
        far = torch.cdist(F, F) >= MIN_PAIR_DIST
        mask, ihat, it = plausible_set(mu, vt, torch.zeros(len(F), dtype=torch.double), self.beta, dup=~far)
        if self.rule == "challenger":
            i, j, v = it, ihat, float(vt[it, ihat])
            self.last = {"n_plausible": int(mask.sum()), "n_cand": len(F), "u_D": math.sqrt(max(v, 0.0)), "rule": "challenger"}
            return (i, j) if i != j else None
        i, j, v = max_var_pair(vt, mask, allowed=far)
        if v < 0 or i == j:  # no admissible pair inside the set (all near-duplicates): challenger against the best
            i, j = it, ihat
        self.last = {"n_plausible": int(mask.sum()), "n_cand": len(F), "u_D": math.sqrt(max(v, 0.0))}
        if self.unstick and int(mask.sum()) <= 2 and i != j and self.asked.get(self._key(F[i], F[j]), 0) >= UNSTICK_AFTER:
            ucb = mu - mu[ihat] + self.beta * vt[:, ihat].sqrt()
            ucb[[i, j, ihat]] = -float("inf")
            ucb[~far[:, ihat]] = -float("inf")
            if bool(torch.isfinite(ucb.max())):
                i, j = int(ucb.argmax()), ihat
                self.n_unstuck += 1
                self.last["unstuck"] = True
        return (i, j) if i != j else None

    @staticmethod
    def _key(a: Tensor, b: Tensor) -> frozenset:
        return frozenset((tuple(a.tolist()), tuple(b.tolist())))

    def add(self, winner: Tensor, loser: Tensor) -> None:
        k = self._key(winner, loser)
        self.asked[k] = self.asked.get(k, 0) + 1
        self.Xw, self.Xl = torch.cat([self.Xw, winner[None]]), torch.cat([self.Xl, loser[None]])
        self.build()

    def recommend(self) -> Tensor:
        with torch.no_grad():
            return self.F[int(self.pm.mean(self.F).argmax())].clone()

    def hyper(self) -> dict:
        th = self.pm.theta.exp().tolist()
        return {"outputscale": th[0], "lengthscale": th[1:], "n_duels": self.pm.k, "n_candidates": len(self.F)}


# ------------------------------------------------------------------ shared runner pieces
class _Runner:
    """Bookkeeping shared by the new methods: task, human, scorer, simulations, checkpoints, the common log schema."""

    engine_name = "baselines"

    def __init__(self, kind: str, task_cfg, mcfg, budget: int, seed: int):
        if isinstance(task_cfg, dict):
            task_cfg = TaskConfig(**task_cfg)
        if isinstance(mcfg, dict):
            mcfg = MethodConfig(**mcfg)
        mcfg = replace(mcfg, beta=BETA)  # the logged method configuration carries the width the finite-set picker uses
        self.kind, self.task, self.mcfg, self.budget, self.seed = kind, Task(task_cfg), mcfg, budget, seed
        self.D, self.m = self.task.D, self.task.m
        self.scorer = Scorer(self.task)
        self.human = Human(self.task, seed)
        self.sim_rng = np.random.default_rng([int(seed), 104729])
        self.timer = Timer()
        self.bounds = torch.stack([torch.zeros(self.D), torch.ones(self.D)]).double()
        self.Xs = torch.empty(0, self.D, dtype=torch.double)
        self.Ys = torch.empty(0, self.m, dtype=torch.double)
        self.hm = None
        self.queries, self.checkpoints, self.rounds, self.actions = [], [], [], []
        self.n = {"S": 0, "O": 0, "D": 0}
        self.settings: dict = {}
        if mcfg.diagnostics:
            self.Xtest = sobol(512, self.D, 424242)
            with torch.no_grad():
                self.gh_test = self.task.g(self.task.h(self.Xtest))
                self.a_test = self.task.a(self.Xtest)

    def start(self) -> None:
        seed_everything(self.seed)
        LP.FIT_STATUS.clear()
        M.FIT_FAILURES.clear()
        M.FIT_FAILURES["count"] = 0

    # ---- simulations
    def add_sims(self, X: Tensor, how: str, fit: bool = True) -> None:
        Y = self.task.simulate(X, self.sim_rng)
        self.Xs, self.Ys = torch.cat([self.Xs, X]), torch.cat([self.Ys, Y])
        for x, y in zip(X, Y):
            self.queries.append({"type": "S", "x": x.tolist(), "y": y.tolist(), "how": how})
        self.n["S"] += len(X)
        self.actions += ["S"] * len(X)
        if fit:
            with self.timer("fit"):
                self.hm = M.fit_outcome_model(self.Xs, self.Ys)

    def _optimize(self, acq, q: int) -> Tensor:
        mc = self.mcfg
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            cand, _ = optimize_acqf(acq, bounds=self.bounds, q=q, num_restarts=mc.num_restarts, raw_samples=mc.raw_samples,
                                    options={"maxiter": 50, "batch_limit": mc.num_restarts}, sequential=q > 1)
        return cand.detach()

    def _sampler(self) -> SobolQMCNormalSampler:
        return SobolQMCNormalSampler(sample_shape=torch.Size([self.mcfg.mc_samples]), seed=int(torch.randint(0, 2**31 - 1, (1,))))

    def acquire(self, q: int, scalar=None) -> tuple[Tensor, str]:
        """Next q simulations from the outcome GP: qLogNEHVI on all outcomes (scalar=None, m >= 2), or qLogNEI on a
        scalar objective of the outcomes (``scalar``; for m = 1 and scalar=None the single outcome itself)."""
        with self.timer("acq"), warnings.catch_warnings():
            warnings.simplefilter("ignore")
            try:
                if scalar is None and self.m >= NEHVI_MAX_M + 1:
                    # many objectives: ParEGO (a fresh random Chebyshev scalarisation per simulation), see NEHVI_MAX_M
                    pend = torch.empty(0, self.D, dtype=torch.double)
                    for _ in range(q):
                        acq = qLogNParEGO(model=self.hm, X_baseline=self.Xs, sampler=self._sampler(), prune_baseline=True,
                                          X_pending=pend if len(pend) else None)
                        pend = torch.cat([pend, self._optimize(acq, 1)])
                    return pend, "qLogNParEGO"
                if scalar is None and self.m >= 2:
                    nd = is_non_dominated(self.Ys)
                    ref = infer_reference_point(self.Ys[nd])
                    acq = qLogNoisyExpectedHypervolumeImprovement(model=self.hm, ref_point=ref, X_baseline=self.Xs, prune_baseline=True,
                                                                  sampler=self._sampler())
                    how = "qLogNEHVI"
                else:
                    f = scalar if scalar is not None else (lambda Y: Y[..., 0])
                    acq = qLogNoisyExpectedImprovement(model=self.hm, X_baseline=self.Xs, objective=GenericMCObjective(lambda Y, X=None: f(Y)),
                                                       prune_baseline=True, sampler=self._sampler())
                    how = "qLogNEI"
                X = self._optimize(acq, q)
            except Exception as e:  # noqa: BLE001  never lose a run to an acquisition failure: fall back to random designs, counted
                self.settings["acq_failures"] = self.settings.get("acq_failures", 0) + 1
                self.settings["acq_last_error"] = f"{type(e).__name__}: {str(e)[:120]}"
                X, how = torch.rand(q, self.D, dtype=torch.double), "random_fallback"
        return X, how

    # ---- human
    def duel(self, x1: Tensor, x2: Tensor, how: str) -> tuple[Tensor, Tensor]:
        ans = self.human.compare_designs(x1, x2)
        self.n["D"] += 1
        self.actions.append("D")
        self.queries.append({"type": "D", "x1": x1.tolist(), "x2": x2.tolist(), "label": ans["label"], "tie": ans["tie"], "how": how})
        return (x1, x2) if ans["label"] == 1 else (x2, x1)

    # ---- checkpoints / log
    def checkpoint(self, slot: int, x: Tensor, util_fn=None, hyper: dict | None = None, extra: dict | None = None) -> None:
        """``slot`` = position on the human-comparison axis (equals N_O + N_D whenever the method can spend its budget)."""
        cp = {"n_human": slot, "N_S": self.n["S"], "N_O": self.n["O"], "N_D": self.n["D"], "x_rec": x.tolist(),
              "U_rec": self.scorer.utility(x), "regret": self.scorer.regret(x), "wall_s": round(self.timer.total(), 3)}
        if self.mcfg.diagnostics:
            with self.timer("diag"), torch.no_grad():
                diag = {}
                s_ = self.task.s
                U_true = (self.gh_test + self.a_test) / s_
                if util_fn is not None:
                    u_hat = util_fn(self.Xtest)
                    diag.update(corr_U=_corr(u_hat, U_true), rmse_U=_crmse(u_hat, U_true), sd_U=float(U_true.std()))
                if self.hm is not None:
                    diag["rmse_h"] = float((M.h_mean(self.hm, self.Xtest) - self.task.h(self.Xtest)).pow(2).mean().sqrt())
                cp["diag"] = diag
        h = dict(hyper or {})
        if self.hm is not None:
            h["h_lengthscale"] = self.hm.covar_module.lengthscale.detach().reshape(-1, self.D).tolist()
        cp["hyper"] = h
        if extra:
            cp.update(extra)
        self.checkpoints.append(cp)

    def log(self) -> dict:
        fit_status = {"count": LP.FIT_STATUS.get("exception", 0) + M.FIT_FAILURES["count"], **{k: v for k, v in LP.FIT_STATUS.items()},
                      **{f"botorch_{k}": v for k, v in M.FIT_FAILURES.items() if k != "count"}}
        mc = self.mcfg
        return {
            "task": self.task.cfg.to_dict(), "task_key": self.task.cfg.key(), "method": mc.to_dict(), "kind": self.kind,
            "budget": self.budget, "seed": self.seed, "schedule": "".join(self.actions),
            "u_opt": self.scorer.u_opt, "noise_scale_s": self.task.s, "std_g": self.task.std_g, "c_a": self.task.c_a,
            "counts": {"N_S": self.n["S"], "N_O": self.n["O"], "N_D": self.n["D"]},
            "final": {k: self.checkpoints[-1][k] for k in ("x_rec", "U_rec", "regret")},
            "checkpoints": self.checkpoints, "queries": self.queries, "rounds": self.rounds,
            "action_split": {a: self.actions.count(a) for a in "SOD"}, "engine": self.engine_name, "refs": self.scorer.refs,
            **audit_fields(self.task, self.scorer),
            "timing": self.timer.summary(), "fit_failures": fit_status["count"], "fit_status": fit_status, "versions": library_versions(),
            "baseline_settings": self.settings,
        }


def _front(Xs: Tensor, Ys: Tensor) -> Tensor:
    """Non-dominated simulated designs (measured outcomes, larger is better), in simulation order."""
    return Xs[is_non_dominated(Ys)]


# ------------------------------------------------------------------ B1 / R1
class ThenPick(_Runner):
    """mobo_then_pick / random_then_pick (see module docstring).

    source:    'mobo'  (candidates = non-dominated simulated designs) | 'random' (candidates = all simulated designs)
    generous:  simulation budget GENEROUS x default, spent in rounds of q = GENEROUS
    sims:      'upfront' (all simulations before the first comparison; the main arm: stage 1 uses no human
               information, so nothing is gained by waiting, and the engineer chooses from the finished front) |
               'schedule' (sensitivity arm: the common schedule of the other simulator methods -- 2(D+1) initial
               simulations, then one after every ``sim_every`` comparisons; the candidate set is refreshed after each)"""

    def __init__(self, source: str, generous: bool, sims: str, *args, rule: str = "mv", unstick: bool = False):
        super().__init__(f"{source}_then_pick", *args)
        self.source, self.generous, self.sims = source, generous, sims
        self.rule, self.unstick = rule, unstick
        n0, total = n_sims_default(self.D, self.budget, self.mcfg)
        self.q = GENEROUS if generous else 1
        self.n0, self.total = n0 * self.q, total * self.q
        self.picker = FinitePicker(self.D, rule=rule, unstick=unstick)
        self.settings.update(source=source, generous=generous, sims=sims, N_S_planned=self.total, n_init=self.n0, q=self.q, beta=BETA)
        if rule != "mv" or unstick:  # round-1 arms keep their round-1 log content
            self.settings.update(pair_rule=rule, unstick=unstick)

    def _sim_round(self) -> None:
        q = min(self.q, self.total - self.n["S"])
        if q <= 0:
            return
        X, how = self.acquire(q)
        self.add_sims(X, how)

    def _refresh(self) -> None:
        F = _front(self.Xs, self.Ys) if self.source == "mobo" else self.Xs
        self.picker.set_candidates(F)

    def run(self) -> dict:
        self.start()
        if self.source == "random":
            self.add_sims(sobol(self.total, self.D, self.seed), "sobol", fit=False)  # outcomes are simulated and counted but unused
        else:
            self.add_sims(sobol(self.n0, self.D, self.seed), "sobol_init")
            if self.sims == "upfront":
                while self.n["S"] < self.total:
                    self._sim_round()
        self._refresh()
        self.settings["n_candidates_start"] = len(self.picker.F)
        mc = self.mcfg
        if self.source == "mobo" and self.sims == "schedule":
            return self._run_schedule()
        for t in range(1, self.budget + 1):
            with self.timer("acq"):
                pair = self.picker.next_pair()
            if pair is not None:
                F = self.picker.F
                w, l = self.duel(F[pair[0]], F[pair[1]], "mv_finite")
                self.rounds.append({"n_human": t - 1, "action": "D", **self.picker.last})
                with self.timer("fit"):
                    self.picker.add(w, l)
            if self.source == "mobo" and self.sims == "schedule" and t % mc.sim_every == 0:
                self._sim_round()
                self._refresh()
            if t % mc.checkpoint_every == 0 or t == self.budget:
                pm = self.picker.pm
                with torch.no_grad():  # diagnostic only (ground truth, never fed back): the best the candidate set allows
                    floor = self.scorer.u_opt - float(self.task.U(self.picker.F).max())
                self.checkpoint(t, self.picker.recommend(), util_fn=(lambda X: pm.mean(X)) if pm.k else None, hyper={"pref": self.picker.hyper()},
                                extra={"n_candidates": len(self.picker.F), "candidate_floor": floor})
        self.settings["n_candidates_end"] = len(self.picker.F)
        if self.unstick:
            self.settings["n_unstuck"] = self.picker.n_unstuck
        return self.log()

    def _checkpoint(self, slot: int) -> None:
        pm = self.picker.pm
        with torch.no_grad():  # diagnostic only (ground truth, never fed back)
            floor = self.scorer.u_opt - float(self.task.U(self.picker.F).max())
        self.checkpoint(slot, self.picker.recommend(), util_fn=(lambda X: pm.mean(X)) if pm.k else None, hyper={"pref": self.picker.hyper()},
                        extra={"n_candidates": len(self.picker.F), "candidate_floor": floor, "n_asked": self.n["D"]})

    def _run_schedule(self) -> dict:
        """Schedule arm, round 2 (fixes notes/27 issue 3: round 1 spent a comparison slot without asking whenever the
        front had fewer than two designs). A comparison is counted only when it is asked. While the front has fewer
        than two designs the next simulations of the SAME total allowance are run early instead; if the allowance is
        used up and there is still nothing to ask, the run stops asking and the log says how many were asked."""
        mc, t, early = self.mcfg, 0, 0
        while t < self.budget:
            with self.timer("acq"):
                pair = self.picker.next_pair()
            if pair is None:
                if self.n["S"] >= self.total:
                    break
                self._sim_round()
                self._refresh()
                early += 1
                continue
            F = self.picker.F
            w, l = self.duel(F[pair[0]], F[pair[1]], "mv_finite")
            self.rounds.append({"n_human": t, "action": "D", **self.picker.last})
            with self.timer("fit"):
                self.picker.add(w, l)
            t += 1
            if t % mc.sim_every == 0:
                self._sim_round()
                self._refresh()
            if t % mc.checkpoint_every == 0 or t == self.budget:
                self._checkpoint(t)
        if t < self.budget:  # nothing left to ask: the remaining slots repeat the recommendation, labelled with what was asked
            for slot in range(t + 1, self.budget + 1):
                if (slot % mc.checkpoint_every == 0 or slot == self.budget) and not any(c["n_human"] == slot for c in self.checkpoints):
                    self._checkpoint(slot)
        self.settings.update(n_candidates_end=len(self.picker.F), early_simulations=early, comparisons_asked=t, human_budget_unspent=self.budget - t,
                             n_unstuck=self.picker.n_unstuck)
        return self.log()


# ------------------------------------------------------------------ R2
class FixedWeight(_Runner):
    """fixed_weight_mobo: BO (qLogNEI on the outcome GPs) of a fixed equal-weight scalarisation; no human. Recommends
    the best simulated design under the scalarisation; reported as a flat reference at every checkpoint."""

    def __init__(self, proxy: str, generous: bool, *args):
        super().__init__("fixed_weight_mobo", *args)
        self.p = PROXIES[proxy]
        n0, total = n_sims_default(self.D, self.budget, self.mcfg)
        self.q = GENEROUS if generous else 1
        self.n0, self.total = n0 * self.q, total * self.q
        self.settings.update(proxy=proxy, generous=generous, N_S_planned=self.total, n_init=self.n0, q=self.q)

    def run(self) -> dict:
        self.start()
        self.add_sims(sobol(self.n0, self.D, self.seed), "sobol_init")
        while self.n["S"] < self.total:
            X, how = self.acquire(min(self.q, self.total - self.n["S"]), scalar=self.p)
            self.add_sims(X, how)
        x = self.Xs[int(self.p(self.Ys).argmax())]
        mc = self.mcfg
        for t in range(1, self.budget + 1):
            if t % mc.checkpoint_every == 0 or t == self.budget:
                self.checkpoint(t, x)
        out = self.log()
        out["counts"]["note"] = "no human comparison is asked; n_human on the checkpoints is the slot on the common axis (flat reference)"
        return out


# ------------------------------------------------------------------ B2
def run_bope_then_pick(task_cfg, mcfg, budget: int, seed: int, frac_outcome: float = 0.5, k: int = TOPK, sep: float = TOPK_SEP,
                       rule: str = "mv") -> dict:
    if isinstance(task_cfg, dict):
        task_cfg = TaskConfig(**task_cfg)
    if isinstance(mcfg, dict):
        mcfg = MethodConfig(**mcfg)
    mc = replace(mcfg, beta=BETA, frac_outcome=frac_outcome)  # logged as used (the pilot engine ignores beta; BOPE has no schedule split)
    eng = Engine("bope", task_cfg, mc, budget, seed)  # the unchanged pilot engine: stage 1 IS the `bope` method
    seed_everything(seed)
    LP.FIT_STATUS.clear()
    M.FIT_FAILURES.clear()
    M.FIT_FAILURES["count"] = 0
    D = eng.D
    n0 = mc.n_init_sim if mc.n_init_sim is not None else 2 * (D + 1)
    eng._add_sims(sobol(n0, D, seed), "sobol_init")
    eng.build_h()
    n_O = int(round(frac_outcome * budget))
    sched = ["S"] * n0  # as everywhere in this module, the schedule string lists every simulation
    for t in range(1, n_O + 1):  # identical to Engine.run for the first n_O comparisons
        eng.outcome_comparison()
        sched.append("O")
        if t % mc.sim_every == 0:
            eng.simulate_step()
            sched.append("S")
        if t % mc.checkpoint_every == 0:
            eng.checkpoint()
    # hand-over: spend the rest of the common simulation allowance with BOPE's own rule (same total N_S as `bope`)
    for _ in range(budget // mc.sim_every - n_O // mc.sim_every):
        eng.simulate_step()
        sched.append("S")
    fn = eng.utility_fn()  # posterior mean of g_hat(h_hat(x))
    with eng.timer("rec"):
        eng._opt_calls += 1
        extra = [eng.Xs] + ([eng.rec_prev.unsqueeze(0)] if eng.rec_prev is not None else [])
        xhat = maximize_fn(fn, D, seed=seed * 1000 + eng._opt_calls, extra=torch.cat(extra), raw=mc.rec_raw, restarts=mc.rec_restarts)
        # candidate pool: global Sobol + a local Sobol box around the BOPE recommendation + simulated designs
        gl = sobol(8192, D, seed * 7919 + 1)
        loc = (xhat + 0.5 * (sobol(8192, D, seed * 7919 + 2) - 0.5)).clamp(0, 1)  # box of half-width 0.25
        pool = torch.cat([xhat[None], gl, loc, eng.Xs])
        with torch.no_grad():
            score = torch.cat([fn(c) for c in pool.split(2048)])
        score = torch.nan_to_num(score, nan=-float("inf"))
        idx = greedy_topk(score, pool, k, sep)
        F = pool[idx]  # F[0] = the BOPE recommendation
    picker = FinitePicker(D, rule=rule)
    picker.set_candidates(F)
    S = Scorer(eng.task)
    rounds = []
    for t in range(n_O + 1, budget + 1):
        with eng.timer("acq"):
            pair = picker.next_pair()
        if pair is not None:
            x1, x2 = F[pair[0]], F[pair[1]]
            ans = eng.human.compare_designs(x1, x2)
            eng.n["D"] += 1
            sched.append("D")
            eng.queries.append({"type": "D", "x1": x1.tolist(), "x2": x2.tolist(), "label": ans["label"], "tie": ans["tie"],
                                "how": "mv_finite" if rule == "mv" else f"{rule}_finite"})
            rounds.append({"n_human": t - 1, "action": "D", **picker.last})
            with eng.timer("fit"):
                picker.add(*((x1, x2) if ans["label"] == 1 else (x2, x1)))
        if t % mc.checkpoint_every == 0 or t == budget:
            x = picker.recommend()
            with torch.no_grad():  # diagnostic only (ground truth, never fed back)
                floor = S.u_opt - float(eng.task.U(F).max())
            cp = {"n_human": t, "N_S": eng.n["S"], "N_O": eng.n["O"], "N_D": eng.n["D"], "x_rec": x.tolist(), "U_rec": S.utility(x),
                  "regret": S.regret(x), "wall_s": round(eng.timer.total(), 3), "stage": 2, "n_candidates": len(F), "candidate_floor": floor}
            hy = eng._hyper()
            hy["pref"] = picker.hyper()
            cp["hyper"] = hy
            eng.checkpoints.append(cp)
    with torch.no_grad():
        cand_regret = [S.regret(x) for x in F]
    fit_status = {"count": LP.FIT_STATUS.get("exception", 0) + M.FIT_FAILURES["count"], **{k_: v for k_, v in LP.FIT_STATUS.items()},
                  **{f"botorch_{k_}": v for k_, v in M.FIT_FAILURES.items() if k_ != "count"}}
    return {
        "task": eng.task.cfg.to_dict(), "task_key": eng.task.cfg.key(), "method": mc.to_dict(), "kind": "bope_then_pick",
        "budget": budget, "seed": seed, "schedule": "".join(sched),
        "u_opt": eng.scorer.u_opt, "noise_scale_s": eng.task.s, "std_g": eng.task.std_g, "c_a": eng.task.c_a,
        "counts": {"N_S": eng.n["S"], "N_O": eng.n["O"], "N_D": eng.n["D"]},
        "final": {k_: eng.checkpoints[-1][k_] for k_ in ("x_rec", "U_rec", "regret")},
        "checkpoints": eng.checkpoints, "queries": eng.queries, "rounds": rounds,
        "action_split": {a: sched.count(a) for a in "SOD"}, "engine": "baselines", "refs": eng.scorer.refs, **audit_fields(eng.task, eng.scorer),
        "timing": eng.timer.summary(), "fit_failures": fit_status["count"], "fit_status": fit_status, "versions": library_versions(),
        "n_jittered_pairs": getattr(eng, "n_jittered", 0),
        "baseline_settings": {"frac_outcome": frac_outcome, "n_outcome": n_O, "k": k, "sep": sep, "beta": BETA, "candidates": F.tolist(),
                              **({"pair_rule": rule} if rule != "mv" else {}),
                              # diagnostic only (uses ground truth, never fed back): regret of each screened candidate
                              "candidate_regret": cand_regret},
    }


# ------------------------------------------------------------------ B3
class ScaledProxyPairModel(LP.PairModel):
    """Laplace duel GP with latent  f(x) = c * proxy(x) + delta(x):  proxy given, c > 0 learned (log c is fitted
    together with the kernel hyperparameters of delta on the Laplace evidence), delta ~ GP(0, s2 * RBF_ARD).

    c_prior = (loc, sd) of a Gaussian prior on log c."""

    def __init__(self, kern: LP.Kern, Zw: Tensor, Zl: Tensor, proxy, c_prior: tuple, theta: Tensor | None = None, log_c: float | None = None):
        self.proxy, self.c_prior = proxy, c_prior
        self.log_c = float(c_prior[0] if log_c is None else log_c)
        with torch.no_grad():
            self.pd = (proxy(Zw.double()) - proxy(Zl.double())).double() if len(Zw) else torch.zeros(0, dtype=torch.double)
        super().__init__(kern, Zw, Zl, theta=theta, prior_mean=None)
        self.prior_mean = lambda Z: math.exp(self.log_c) * self.proxy(Z)

    @property
    def c(self) -> float:
        return math.exp(self.log_c)

    def _mean_d(self) -> Tensor:
        return math.exp(self.log_c) * self.pd

    def _nlp(self, th: Tensor, lc: Tensor) -> Tensor:
        """-(Laplace log evidence + log priors) as a function of the kernel parameters and log c (same construction as
        ``PairModel.neg_log_post``: one differentiable Newton step from the converged MAP)."""
        Kd = self._Kd(th)
        md = lc.exp() * self.pd
        with torch.no_grad():
            d0, _, _, _ = LP._newton(Kd, md)
        p = torch.sigmoid(d0 + md)
        W, t = p * (1 - p), 1 - p
        sW = W.sqrt()
        eye = torch.eye(self.k, dtype=torch.double)
        L = torch.linalg.cholesky(eye + sW[:, None] * Kd * sW[None, :])
        b = W * d0 + t
        a = b - sW * torch.cholesky_solve((sW * (Kd @ b)).unsqueeze(-1), L).squeeze(-1)
        d1 = Kd @ a
        p1 = torch.sigmoid(d1 + md)
        sW1 = (p1 * (1 - p1)).clamp_min(1e-300).sqrt()
        L1 = torch.linalg.cholesky(eye + sW1[:, None] * Kd * sW1[None, :])
        logz = -0.5 * (a @ d1) + torch.nn.functional.logsigmoid(d1 + md).sum() - torch.log(torch.diagonal(L1)).sum()
        return -(logz + self.kern.log_prior(th) - 0.5 * ((lc - self.c_prior[0]) / self.c_prior[1]) ** 2)

    def fit(self, extra_starts: int = 1, maxiter: int = 60) -> "ScaledProxyPairModel":
        if self.k == 0:
            return self
        kb = self.kern.bounds() + [(self.c_prior[0] - 8.0, self.c_prior[0] + 8.0)]
        lo, hi = np.array([b[0] for b in kb]), np.array([b[1] for b in kb])

        def fun(x):
            z = torch.tensor(x, dtype=torch.double, requires_grad=True)
            v = self._nlp(z[:-1], z[-1])
            (g,) = torch.autograd.grad(v, z)
            return v.item(), g.numpy()

        starts = [np.append(self.theta.numpy(), self.log_c)]
        if extra_starts:
            starts.append(np.append(self.kern.default_theta().numpy(), self.c_prior[0]))
        best = None
        for x0 in starts:
            try:
                res = minimize(fun, np.clip(x0, lo, hi), jac=True, method="L-BFGS-B", bounds=kb, options={"maxiter": maxiter})
            except Exception:  # noqa: BLE001
                LP.FIT_STATUS["exception"] = LP.FIT_STATUS.get("exception", 0) + 1
                continue
            msg = res.message if isinstance(res.message, str) else res.message.decode()
            key = "ok" if res.success else "not_converged: " + msg[:40]
            LP.FIT_STATUS[key] = LP.FIT_STATUS.get(key, 0) + 1
            if np.isfinite(res.fun) and (best is None or res.fun < best.fun):
                best = res
        keep = (self.theta.clone(), self.log_c)
        if best is not None:
            self.theta, self.log_c = torch.tensor(best.x[:-1], dtype=torch.double), float(best.x[-1])
        try:
            self._refresh()
        except Exception:  # noqa: BLE001
            LP.FIT_STATUS["refresh_failed"] = LP.FIT_STATUS.get("refresh_failed", 0) + 1
            self.theta, self.log_c = keep
            self._refresh()
        return self


class ResidualEngine(V2Engine):
    """residual_two_phase: the v2 engine's candidate sets, plausible set, pair rules, recommendation and diagnostics
    with (i) a GIVEN proxy p of the outcomes instead of a g learned from outcome duels, (ii) a learned scale c,
    (iii) all simulations before the first comparison, (iv) design duels only.

    proxy: 'lin' | 'cheb' (public equal-weight scalarisations) | 'trueg' (the task's TRUE g: oracle information,
    the arm most favourable to this baseline)."""

    def __init__(self, proxy: str, task_cfg, mcfg, budget: int, seed: int):
        super().__init__("pbo_v2", task_cfg, mcfg, budget, seed)
        self.kind, self.spec = "residual_two_phase", dict(types="D", model="resid", sim=True)
        self.proxy_name = proxy
        self.p = self.task.g if proxy == "trueg" else PROXIES.get(proxy)  # None: set by a subclass (learned proxies, round 2)
        self.c_prior = (0.0, 0.75)

    def _proxy(self, X: Tensor) -> Tensor:
        return self.p(self.hmean(X))

    def build(self, refit: bool = True) -> None:
        with self.timer("fit"):
            prev = self.pm
            self.pm = ScaledProxyPairModel(LP.Kern("plain", dim=self.D), self.Xw, self.Xl, self._proxy, self.c_prior,
                                           theta=prev.theta if prev is not None else None, log_c=prev.log_c if prev is not None else None)
            if refit:
                self.pm.fit()

    def gh_fn(self):
        return lambda X: self.pm.c * self._proxy(X)

    def g_mean_y(self, Y: Tensor) -> Tensor | None:
        return self.pm.c * self.p(Y)

    def _hyper(self) -> dict:
        out = super()._hyper()
        out["pref"]["proxy_scale"] = self.pm.c
        return out

    sims = "upfront"  # 'upfront' (round 1: all simulations before the first comparison) | 'matched' (round 2, see _phase2)

    def _reset(self) -> None:
        seed_everything(self.seed)
        LP.FIT_STATUS.clear()
        M.FIT_FAILURES.clear()
        M.FIT_FAILURES["count"] = 0
        self.acq_failures = 0

    def _phase1(self) -> int:
        """Simulations before the first comparison; returns the number of space-filling designs.
        'upfront': all N_def -- 80 % Sobol (the first 2(D+1) are the designs every simulator method starts from), 20 %
        expected improvement on the proxy. 'matched': only the common 2(D+1) Sobol designs."""
        mc = self.mcfg
        n0, total = n_sims_default(self.D, self.budget, mc)
        if self.sims != "upfront":
            self._add_sims(sobol(n0, self.D, self.seed), "sobol_init")
            return n0
        n_explore = max(n0, int(round(EXPLORE_SHARE * total)))
        self._add_sims(sobol(n_explore, self.D, self.seed), "sobol_explore")
        bounds = torch.stack([torch.zeros(self.D), torch.ones(self.D)]).double()
        while self.n["S"] < total:
            with self.timer("acq"), warnings.catch_warnings():
                warnings.simplefilter("ignore")
                try:
                    sampler = SobolQMCNormalSampler(sample_shape=torch.Size([mc.mc_samples]), seed=int(torch.randint(0, 2**31 - 1, (1,))))
                    acq = qLogNoisyExpectedImprovement(model=self.hm, X_baseline=self.Xs, objective=GenericMCObjective(lambda Y, X=None: self.p(Y)),
                                                       prune_baseline=True, sampler=sampler)
                    x, _ = optimize_acqf(acq, bounds=bounds, q=1, num_restarts=mc.num_restarts, raw_samples=mc.raw_samples,
                                         options={"maxiter": 50, "batch_limit": mc.num_restarts})
                    x, how = x.detach(), "qLogNEI_proxy"
                except Exception:  # noqa: BLE001
                    self.acq_failures += 1
                    x, how = torch.rand(1, self.D, dtype=torch.double), "random_fallback"
            self._add_sims(x, how)
        return n_explore

    def _set_prior(self) -> None:
        # scale prior: the proxy component gets the amplitude prior of every other latent component (laplace.S2_PRIOR on
        # the variance): (c * sd_p)^2 ~ LogNormal(log 4, 1.5), sd_p = sd of the proxy over the method's own simulations
        with torch.no_grad():
            sd_p = float(self.p(self.Ys).std().clamp_min(1e-9))
        self.c_prior = (0.5 * LP.S2_PRIOR[0] - math.log(sd_p), 0.5 * LP.S2_PRIOR[1])

    def _phase2(self, actions: list) -> None:
        """Design duels. 'matched' schedule (round 2): before each duel the engine's own three-action rule (without
        outcome duels) decides between simulating and asking, exactly as `sim_design_composite_v2` does -- expected
        reduction per unit cost, c_S = 0.5, at most N_def simulations in total -- so the simulation count and timing
        follow the rule of ours instead of being spent before the first comparison."""
        mc = self.mcfg
        total = n_sims_default(self.D, self.budget, mc)[1]
        while self.n["D"] < self.budget:
            t = self.n["D"]
            plan = self.plan()
            u = plan["u"]
            act = "D"
            if self.sims == "matched" and self.n["S"] < total and plan["gain"].get("S", 0.0) / mc.c_S > plan["gain"]["D"] / mc.c_D:
                act = "S"
            self.rounds.append({"n_human": t, "action": act, "u_S": u.get("S", 0.0), "u_O": 0.0, "u_D": u["D"], "n_plausible": plan["n_plausible"],
                                "n_cand": plan["n_cand"], "gain": {k: round(v, 6) for k, v in plan.get("gain", {}).items()}})
            if act == "S":
                self.do_sim(plan)
                actions.append("S")
                continue
            self.do_design(plan)
            actions.append("D")
            t += 1
            if t % mc.checkpoint_every == 0 or t == self.budget:
                self.checkpoint()

    def _scale(self):
        return self.pm.c

    def _log(self, actions: list, n_explore: int, **extra) -> dict:
        mc = self.mcfg
        fit_status = {"count": LP.FIT_STATUS.get("exception", 0) + M.FIT_FAILURES["count"], **{k: v for k, v in LP.FIT_STATUS.items()}}
        return {
            "task": self.task.cfg.to_dict(), "task_key": self.task.cfg.key(), "method": mc.to_dict(), "kind": self.kind,
            "budget": self.budget, "seed": self.seed, "schedule": "".join(actions),
            "u_opt": self.scorer.u_opt, "noise_scale_s": self.task.s, "std_g": self.task.std_g, "c_a": self.task.c_a,
            "counts": {"N_S": self.n["S"], "N_O": self.n["O"], "N_D": self.n["D"]},
            "final": {k: self.checkpoints[-1][k] for k in ("x_rec", "U_rec", "regret", "regret_gh", "regret_a") if k in self.checkpoints[-1]},
            "checkpoints": self.checkpoints, "queries": self.queries, "rounds": self.rounds,
            "action_split": {a: actions.count(a) for a in "SOD"}, "engine": "baselines", "refs": self.scorer.refs, **audit_fields(self.task, self.scorer),
            "timing": self.timer.summary(), "fit_failures": fit_status["count"], "fit_status": fit_status, "versions": library_versions(),
            "baseline_settings": {"proxy": self.proxy_name, "proxy_uses_true_g": self.proxy_name == "trueg", "select": mc.select, "beta": mc.beta,
                                  "explore_share": EXPLORE_SHARE, "n_explore": n_explore, "c_prior": list(self.c_prior), "proxy_scale_final": self._scale(),
                                  "acq_failures": self.acq_failures, **({"sims": self.sims} if self.sims != "upfront" else {}), **extra},
        }

    def run(self) -> dict:
        self._reset()
        n_explore = self._phase1()
        self._set_prior()
        self.build()
        actions = ["S"] * self.n["S"]
        self._phase2(actions)
        return self._log(actions, n_explore)


# ------------------------------------------------------------------ registry entries
def _cfg(method_cfg) -> MethodConfig:
    return MethodConfig(**method_cfg) if isinstance(method_cfg, dict) else method_cfg


def _then_pick(source: str, generous: bool = False, sims: str = "upfront", **kw):
    def f(problem_cfg, method_cfg, budget, seed):
        return ThenPick(source, generous, sims, problem_cfg, method_cfg, budget, seed, **kw).run()

    return f


def _fixed(proxy: str, generous: bool = False):
    def f(problem_cfg, method_cfg, budget, seed):
        return FixedWeight(proxy, generous, problem_cfg, method_cfg, budget, seed).run()

    return f


def _bope_pick(frac_outcome: float, **kw):
    def f(problem_cfg, method_cfg, budget, seed):
        return run_bope_then_pick(problem_cfg, method_cfg, budget, seed, frac_outcome=frac_outcome, **kw)

    return f


def _residual(proxy: str, select: str = "mv", sims: str = "upfront", cls=None):
    def f(problem_cfg, method_cfg, budget, seed):
        if isinstance(problem_cfg, dict):
            problem_cfg = TaskConfig(**problem_cfg)
        eng = (cls or ResidualEngine)(proxy, problem_cfg, replace(_cfg(method_cfg), beta=BETA, select=select, schedule="two_phase"), budget, seed)
        eng.sims = sims
        return eng.run()

    return f


BASELINES = {
    # B1
    "mobo_then_pick": _then_pick("mobo"),
    "mobo_then_pick_gen": _then_pick("mobo", generous=True),
    # sensitivity: simulations on the common schedule. Round 2: budget bug fixed (ThenPick._run_schedule), picker cannot stay stuck
    "mobo_then_pick_sched": _then_pick("mobo", sims="schedule", unstick=True),
    # R1
    "random_then_pick": _then_pick("random"),
    "random_then_pick_gen": _then_pick("random", generous=True),
    # B2
    # ported into the v5 code base (round 3): v5 already has its own `bope_then_pick` (K = 16), so round 1's is `bope_then_pick_k10` here
    "bope_then_pick_k10": _bope_pick(0.5),
    "bope_then_pick_o20": _bope_pick(0.2),  # sensitivity: 20 outcome comparisons, 80 design comparisons
    # B3
    "residual_two_phase_lin": _residual("lin"),
    "residual_two_phase_trueg": _residual("trueg"),
    "residual_two_phase_cheb": _residual("cheb"),  # sensitivity: Chebyshev guess (the true g on the chebyshev tasks, up to smoothing)
    "residual_two_phase_lin_eubo": _residual("lin", select="eubo"),  # sensitivity: the papers' EUBO pairs
    "residual_two_phase_trueg_eubo": _residual("trueg", select="eubo"),
    # R2
    "fixed_weight_mobo": _fixed("cheb"),
    "fixed_weight_mobo_lin": _fixed("lin"),
    "fixed_weight_mobo_gen": _fixed("cheb", generous=True),
}
