"""Shared engine for all preference-based methods.

Every method is a configuration of the same loop

    for t = 1..budget (human comparisons):
        ask ONE comparison (outcome 'O' or design 'D', per the schedule)
        every ``sim_every`` comparisons: run ONE simulation (if allowed)
        every ``checkpoint_every`` comparisons: recommend a design, score it

so that human budgets (N_O + N_D = budget) and simulation budgets
(N_S = n_init_sim + budget // sim_every) are identical across methods by
construction. What differs is which query types are allowed and which models
are used (see KINDS and the README).
"""
from __future__ import annotations

import warnings
from dataclasses import asdict, dataclass

import numpy as np
import torch
from botorch.acquisition.logei import qLogNoisyExpectedImprovement
from botorch.acquisition.objective import GenericMCObjective, LearnedObjective
from botorch.acquisition.preference import AnalyticExpectedUtilityOfBestOption
from botorch.models.deterministic import FixedSingleSampleModel, GenericDeterministicModel
from botorch.optim import optimize_acqf
from botorch.sampling.normal import SobolQMCNormalSampler
from scipy.optimize import minimize
from torch import Tensor

from .. import models as M
from ..human import Human
from ..problems import sobol
from ..scoring import Scorer
from ..task import Task, TaskConfig
from ..util import Timer, audit_fields, library_versions, seed_everything

KINDS = {
    # name: comparison types allowed, g representation, design-model representation, simulator access
    "bope": dict(types="O", joint=False, d=None, sim=True),
    "pbo_eubo": dict(types="D", joint=False, d="plain", sim=False),
    "ours_two_phase": dict(types="OD", joint=False, d="offset", sim=True),
    "separate_sum": dict(types="OD", joint=False, d="plain", sim=True),
    "sim_design_composite": dict(types="D", joint=True, d=None, sim=True),
    "ours_joint": dict(types="OD", joint=True, d=None, sim=True),
}


@dataclass
class MethodConfig:
    name: str = "ours_two_phase"
    n_init_sim: int | None = None  # initial Sobol simulations; default 2 * (D + 1)
    sim_every: int = 2  # one simulation after every `sim_every` human comparisons
    n_init_comp: int = 3  # random comparisons before EUBO takes over (per query type)
    frac_outcome: float = 0.5  # share of the human budget spent on outcome comparisons ('OD' methods)
    schedule: str = "two_phase"  # 'two_phase' (all O, then all D) or 'interleaved' (alternate)
    checkpoint_every: int = 5
    num_restarts: int = 4  # acquisition optimisation
    raw_samples: int = 128
    mc_samples: int = 64  # qLogNEI outcome samples for the simulation step
    pref_samples: int = 8  # LearnedObjective preference samples per outcome sample (BOPE simulation step)
    rec_raw: int = 1024  # recommendation optimisation
    rec_restarts: int = 6
    fix_a_hypers: bool = False  # offset a-model only: keep default kernel hyperparameters (no MLL fit)
    refit_every: int = 1  # refit kernel hyperparameters every k-th comparison (MAP is always redone)
    diagnostics: bool = True  # log model-quality diagnostics against ground truth (never used by the method)
    # ---- v2 engine only (methods/v2.py); ignored by the pilot engine
    select: str = "mv"  # pair rule: 'mv' (paper: max posterior variance of the difference within the plausible-optimal set),
    #                     'opt' (proposal: optimistic maximiser vs current best), 'eubo' (ablation: EUBO over the candidate set)
    act_rule: str = "reduction"  # three-action rule: 'reduction' (largest expected reduction, per unit cost, of the variance of
    #                     the utility differences between plausible-optimal designs and the current best) or
    #                     'max_sd' (the literal "largest uncertainty per unit cost")
    beta: float = 2.0  # confidence width multiplier of the plausible-optimal set (posterior sd units)
    c_S: float = 0.5  # query costs for the three-action rule (schedule='adaptive'); 0.5 mirrors the fixed
    c_O: float = 1.0  # schedules' exchange rate of one simulation per two comparisons
    c_D: float = 1.0
    n_cand: int = 256  # fresh Sobol candidates per round (plus all simulated / compared designs and local candidates)
    n_local: int = 64  # local candidates around the current best
    h_samples: int = 16  # outcome-GP draws for the simulation-uncertainty term
    hyp_outcomes: bool = False  # outcome duels may use hypothetical, mutually non-dominated outcome vectors
    exact_h: bool = False  # oracle-simulator ablation: the method reads the TRUE h(x) at any design (no outcome GP, no simulation
    #                         count); the upper limit of what more simulations could buy. Never a method, only a diagnostic.
    ka_prior: str = "dim_scaled"  # prior location of the design lengthscales of k_a: 'dim_scaled' | 'h_relevance'
    # ---- v3, constrained tasks only (notes/16); thresholds are module constants of pmpbo/constraints.py
    feas: str = "auto"  # 'auto': constraint GPs for methods with a simulator, nothing for methods without;
    #                     'oracle': TRUE feasibility indicator (ablation "PBO + feasibility oracle": a simulator-using method);
    #                     'none': a simulator method that ignores the constraints (ablation)
    verify_duels: bool = True  # simulate the incumbent when its PoF < TAU_REC (at most one such simulation per comparison)

    def to_dict(self) -> dict:
        return asdict(self)


def make_schedule(types: str, budget: int, frac_outcome: float, schedule: str) -> list[str]:
    if types in ("O", "D"):
        return [types] * budget
    n_o = int(round(frac_outcome * budget))
    if schedule == "two_phase":
        return ["O"] * n_o + ["D"] * (budget - n_o)
    if schedule == "interleaved":
        out, o = [], 0
        for t in range(budget):
            if o < n_o and o <= frac_outcome * t:
                out.append("O")
                o += 1
            else:
                out.append("D")
        return out
    raise ValueError(schedule)


def maximize_fn(fn, D: int, seed: int, extra: Tensor | None = None, raw: int = 1024, restarts: int = 6, maxiter: int = 60) -> Tensor:
    """Maximise a deterministic batched function fn: (n, D) -> (n,) over [0,1]^D:
    Sobol candidates (+ ``extra`` points) -> best ``restarts`` -> joint L-BFGS-B."""
    X = sobol(raw, D, seed)
    if extra is not None and len(extra):
        X = torch.cat([X, extra.to(torch.double)])
    with torch.no_grad():
        v = fn(X)
    top = X[v.topk(min(restarts, len(X))).indices]
    r = top.shape[0]

    def f(z):
        Z = torch.tensor(z, dtype=torch.double).view(r, D).requires_grad_(True)
        val = fn(Z).sum()
        (g,) = torch.autograd.grad(val, Z)
        return -val.item(), -g.reshape(-1).numpy()

    res = minimize(f, top.reshape(-1).numpy(), jac=True, method="L-BFGS-B", bounds=[(0.0, 1.0)] * (r * D), options={"maxiter": maxiter})
    Xf = torch.cat([torch.tensor(res.x, dtype=torch.double).view(r, D).clamp(0, 1), top])
    with torch.no_grad():
        vf = fn(Xf)
    vf = torch.nan_to_num(vf, nan=-float("inf"))
    return Xf[vf.argmax()].clone()


def _corr(a: Tensor, b: Tensor) -> float:
    a, b = a - a.mean(), b - b.mean()
    den = (a.norm() * b.norm()).item()
    return float((a @ b).item() / den) if den > 1e-12 else float("nan")


def _crmse(est: Tensor, tru: Tensor) -> float:
    """RMSE after removing the mean of each (comparisons identify utilities up to a constant)."""
    e = (est - est.mean()) - (tru - tru.mean())
    return float(e.pow(2).mean().sqrt())


class Engine:
    def __init__(self, kind: str, task_cfg: TaskConfig, mcfg: MethodConfig, budget: int, seed: int):
        self.kind, self.spec = kind, KINDS[kind]
        self.task, self.mcfg, self.budget, self.seed = Task(task_cfg), mcfg, budget, seed
        self.D, self.m = self.task.D, self.task.m
        self.scorer = Scorer(self.task)
        self.human = Human(self.task, seed)
        self.sim_rng = np.random.default_rng([int(seed), 104729])
        self.timer = Timer()
        self.bounds = torch.stack([torch.zeros(self.D), torch.ones(self.D)]).double()
        self.Xs = torch.empty(0, self.D, dtype=torch.double)
        self.Ys = torch.empty(0, self.m, dtype=torch.double)
        self.Yo = torch.empty(0, self.m, dtype=torch.double)  # outcome-comparison points
        self.co: list[list[int]] = []
        self.Xd = torch.empty(0, self.D, dtype=torch.double)  # design-comparison points
        self.cd: list[list[int]] = []
        self.hm = self.gm = self.dm = self.jm = None
        self.con = bool(self.task.constrained) and self.spec["sim"] and mcfg.feas != "none"
        self.cm = None  # constraint GPs (v3)
        self.Cs = torch.empty(0, 0, dtype=torch.double)
        if self.task.constrained and self.spec["sim"] and kind != "bope":
            raise NotImplementedError("pilot engine: constraints are implemented for 'bope' (and the simulator-free 'pbo_eubo') only")
        self.queries: list[dict] = []
        self.checkpoints: list[dict] = []
        self.n = {"S": 0, "O": 0, "D": 0}
        self.rec_prev: Tensor | None = None
        self._opt_calls = 0
        if mcfg.diagnostics:
            self.Xtest = sobol(512, self.D, 424242)
            with torch.no_grad():
                self.gh_test = self.task.g(self.task.h(self.Xtest))
                self.a_test = self.task.a(self.Xtest)

    # ---------------------------------------------------------------- models
    def _offset_fn(self):
        hm, gm = self.hm, self.gm
        return lambda X: M.pairwise_mean(gm, M.h_mean(hm, X))

    def build_h(self) -> None:
        with self.timer("fit"):
            self.hm = M.fit_outcome_model(self.Xs, self.Ys)
            if self.con:
                from ..constraints import fit_constraint_model

                self.cm = fit_constraint_model(self.Xs, self.Cs)
                # the same independent GPs as ONE batched model over (outcomes, constraints), for the constrained qLogNEI
                # (a ModelListGP of the two was >10x slower in the acquisition step)
                self.hcm = M.fit_outcome_model(self.Xs, torch.cat([self.Ys, self.Cs], -1))

    def build_g(self, refit: bool = True) -> None:
        with self.timer("fit"):
            self.gm = M.fit_pairwise(self.Yo, torch.tensor(self.co), prev=self.gm, refit=refit)

    def build_d(self, refit: bool = True) -> None:
        if not self.cd:
            return
        with self.timer("fit"):
            off = self._offset_fn() if self.spec["d"] == "offset" else None
            if self.mcfg.fix_a_hypers and off is not None:
                self.dm = M.fit_pairwise(self.Xd, torch.tensor(self.cd), offset=off, prev=None, refit=False)
            else:
                self.dm = M.fit_pairwise(self.Xd, torch.tensor(self.cd), offset=off, prev=self.dm, refit=refit)

    def build_j(self, refit: bool = True) -> None:
        if not (self.co or self.cd):
            return
        with self.timer("fit"):
            parts, comps = [], []
            if self.co:
                parts.append(M.aug_outcome(self.Yo, self.D))
                comps.append(torch.tensor(self.co))
            if self.cd:
                with torch.no_grad():
                    parts.append(M.aug_design(M.h_mean(self.hm, self.Xd), self.Xd))
                comps.append(torch.tensor(self.cd) + len(self.Yo))
            self.jm = M.fit_pairwise(torch.cat(parts), torch.cat(comps), covar_module=M.make_joint_kernel(self.m, self.D), prev=self.jm, refit=refit)

    # ----------------------------------------------- utility estimate pieces
    def gh_fn(self):
        """Estimate of g(h(x)) / s (None if the method has no such piece)."""
        if self.spec["joint"]:
            if self.jm is None:
                return None
            jm, hm, D = self.jm, self.hm, self.D
            return lambda X: M.pairwise_mean(jm, M.aug_outcome(M.h_mean(hm, X), D))
        if self.gm is None:
            return None
        return self._offset_fn()

    def utility_fn(self):
        """The method's estimate of U(x) / s (up to a constant) used for the recommendation."""
        if self.spec["joint"]:
            jm, hm = self.jm, self.hm
            return lambda X: M.pairwise_mean(jm, M.aug_design(M.h_mean(hm, X), X))
        dm, gh = self.dm, (self._offset_fn() if self.gm is not None else None)
        if self.spec["d"] is None or dm is None:
            return gh  # BOPE, or phase 1 of the two-phase methods
        if self.spec["d"] == "offset" or gh is None:
            return lambda X: M.pairwise_mean(dm, X)  # offset model: mean is already g_hat(h_hat) + a_hat; PBO: U_hat
        return lambda X: gh(X) + M.pairwise_mean(dm, X)  # separate_sum: naive sum of two independent fits

    # ------------------------------------------------------------ comparisons
    MIN_PAIR_DIST = 1e-3  # PairwiseGP merges points closer than 1e-4 and then crashes (review notes/12, item 1)

    def _separate(self, X2: Tensor) -> Tensor:
        """Jitter the second design of a pair until the two are at least MIN_PAIR_DIST apart."""
        g = torch.Generator().manual_seed(self.seed * 9973 + len(self.queries))
        while float((X2[0] - X2[1]).norm()) < self.MIN_PAIR_DIST:
            X2 = torch.stack([X2[0], (X2[0] + 0.01 * torch.randn(self.D, generator=g, dtype=torch.double)).clamp(0, 1)])
            self.n_jittered = getattr(self, "n_jittered", 0) + 1
        return X2

    def _optimize(self, acq, q: int) -> Tensor:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            cand, _ = optimize_acqf(acq, bounds=self.bounds, q=q, num_restarts=self.mcfg.num_restarts, raw_samples=self.mcfg.raw_samples,
                                    options={"maxiter": 50, "batch_limit": self.mcfg.num_restarts})
        return cand.detach()

    def outcome_comparison(self) -> None:
        pref = self.jm if self.spec["joint"] else self.gm
        if self.n["O"] < self.mcfg.n_init_comp or pref is None:
            i, j = torch.randperm(len(self.Xs))[:2].tolist()
            X2, Y2, how = self.Xs[[i, j]], self.Ys[[i, j]], "random_simulated"
        else:
            with self.timer("acq"):
                one = FixedSingleSampleModel(model=self.hm, dtype=torch.double)
                if self.spec["joint"]:
                    D = self.D
                    om = GenericDeterministicModel(lambda X: M.aug_outcome(one(X), D), num_outputs=self.m + D + 1)
                else:
                    om = one
                acq = AnalyticExpectedUtilityOfBestOption(pref_model=pref, outcome_model=om)
                X2 = self._separate(self._optimize(acq, 2))
                with torch.no_grad():
                    Y2 = one(X2)
                    if float((Y2[0] - Y2[1]).norm()) < self.MIN_PAIR_DIST:  # (nearly) identical outcome vectors: nothing to ask
                        Y2 = torch.stack([Y2[0], Y2[1] + 0.01 * torch.randn(self.m, dtype=torch.double)])
                how = "eubo_zeta"
        ans = self.human.compare_outcomes(Y2[0], Y2[1])
        base = len(self.Yo)
        self.Yo = torch.cat([self.Yo, Y2])
        self.co.append([base, base + 1] if ans["label"] == 1 else [base + 1, base])
        self.n["O"] += 1
        self.queries.append({"type": "O", "y1": Y2[0].tolist(), "y2": Y2[1].tolist(), "x1": X2[0].tolist(), "x2": X2[1].tolist(),
                             "label": ans["label"], "tie": ans["tie"], "how": how})
        refit = self.n["O"] % self.mcfg.refit_every == 0
        self.build_j(refit) if self.spec["joint"] else self.build_g(refit)

    def design_comparison(self) -> None:
        pref = self.jm if self.spec["joint"] else self.dm
        n_seen = (self.n["O"] + self.n["D"]) if self.spec["joint"] else self.n["D"]
        if n_seen < self.mcfg.n_init_comp or pref is None:
            X2, how = torch.rand(2, self.D, dtype=torch.double), "random"
        else:
            with self.timer("acq"):
                if self.spec["joint"]:
                    hm = self.hm
                    om = GenericDeterministicModel(lambda X: M.aug_design(M.h_mean(hm, X), X), num_outputs=self.m + self.D + 1)
                    acq = AnalyticExpectedUtilityOfBestOption(pref_model=pref, outcome_model=om)
                else:
                    acq = AnalyticExpectedUtilityOfBestOption(pref_model=pref)
                X2 = self._separate(self._optimize(acq, 2))
                how = "eubo"
        ans = self.human.compare_designs(X2[0], X2[1])
        base = len(self.Xd)
        self.Xd = torch.cat([self.Xd, X2])
        self.cd.append([base, base + 1] if ans["label"] == 1 else [base + 1, base])
        self.n["D"] += 1
        self.queries.append({"type": "D", "x1": X2[0].tolist(), "x2": X2[1].tolist(), "label": ans["label"], "tie": ans["tie"], "how": how})
        refit = self.n["D"] % self.mcfg.refit_every == 0
        self.build_j(refit) if self.spec["joint"] else self.build_d(refit)

    # ------------------------------------------------------------- simulation
    def _add_sims(self, X: Tensor, how: str) -> None:
        Y = self.task.simulate(X, self.sim_rng)
        self.Xs, self.Ys = torch.cat([self.Xs, X]), torch.cat([self.Ys, Y])
        if self.con:  # the simulator also returns the constraint values
            Cn = self.task.simulate_constraints(X)
            self.Cs = torch.cat([self.Cs.reshape(-1, Cn.shape[-1]), Cn])
        for x, y in zip(X, Y):
            self.queries.append({"type": "S", "x": x.tolist(), "y": y.tolist(), "how": how})
        self.n["S"] += len(X)

    def simulate_step(self) -> None:
        obj = None
        if self.spec["joint"] and self.jm is not None:
            jm = self.jm
            obj = GenericMCObjective(lambda Y, X=None: M.pairwise_mean(jm, M.aug_design(Y, X.expand(*Y.shape[:-1], X.shape[-1]))))
        elif self.spec["d"] == "offset" and self.dm is not None:
            gm, dm, off = self.gm, self.dm, self._offset_fn()
            # g_hat(y) for the sampled outcome + a_hat(x) = (offset-model mean - offset) at the design
            obj = GenericMCObjective(lambda Y, X=None: M.pairwise_mean(gm, Y) + (M.pairwise_mean(dm, X) - off(X)))
        elif not self.spec["joint"] and self.gm is not None:
            obj = LearnedObjective(pref_model=self.gm, sample_shape=torch.Size([self.mcfg.pref_samples]))  # BoTorch's BOPE experimentation stage
            if self.con:
                # constraints "the standard way": outcome and constraint GPs in one batched model, the learned objective on
                # the outcome block, qLogNEI's feasibility weighting on the constraint block (c <= 0 = satisfied)
                m_ = self.m

                class _Sliced(LearnedObjective):
                    def forward(self, samples, X=None):
                        if samples.dim() < 3:
                            # BoTorch's infeasible-cost estimate (used while NO simulated design is feasible) calls the
                            # objective on a (n, o) tensor; LearnedObjective needs a sample dimension. Found in the pilot
                            # (CRE32, 2.6 % feasible: crash at the first simulation step); fixed after the pilot batch.
                            return super().forward(samples[..., :m_].unsqueeze(0), X=X).mean(0)
                        return super().forward(samples[..., :m_], X=X)

                obj = _Sliced(pref_model=self.gm, sample_shape=torch.Size([self.mcfg.pref_samples]))
        if obj is None:
            x, how = torch.rand(1, self.D, dtype=torch.double), "random"
        else:
            with self.timer("acq"):
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore")
                    sampler = SobolQMCNormalSampler(sample_shape=torch.Size([self.mcfg.mc_samples]), seed=int(torch.randint(0, 2**31 - 1, (1,))))
                    if self.con and isinstance(obj, LearnedObjective):
                        k_ = self.Cs.shape[-1]
                        cons = [(lambda Z, X=None, j=j: Z[..., self.m + j]) for j in range(k_)]
                        acq = qLogNoisyExpectedImprovement(model=self.hcm, X_baseline=self.Xs, objective=obj, constraints=cons,
                                                           prune_baseline=False, sampler=sampler)  # BoTorch's pruning cannot combine a LearnedObjective (sample expansion) with constraints
                    else:
                        acq = qLogNoisyExpectedImprovement(model=self.hm, X_baseline=self.Xs, objective=obj, prune_baseline=True, sampler=sampler)
                x, how = self._optimize(acq, 1), "qLogNEI"
        self._add_sims(x, how)
        self.build_h()
        # models that contain h_hat must be re-MAPped under the new outcome model (hyperparameters kept)
        if self.spec["joint"]:
            self.build_j(refit=False)
        elif self.spec["d"] == "offset":
            self.build_d(refit=False)

    # ---------------------------------------------------------- recommendation
    def checkpoint(self) -> None:
        fn = self.utility_fn()
        with self.timer("rec"):
            extra = [self.Xs, self.Xd]
            if self.rec_prev is not None:
                extra.append(self.rec_prev.unsqueeze(0))
            self._opt_calls += 1
            if self.con and self.cm is not None:  # recommend a design that is feasible with probability >= TAU_REC
                from ..constraints import TAU_REC, constrained_argmax, log_pof

                cm, Xs_, Cs_ = self.cm, self.Xs, self.Cs
                x, self.rec_admissible = constrained_argmax(fn, lambda X: log_pof(cm, X, Xs_, Cs_), self.D, seed=self.seed * 1000 + self._opt_calls, tau=TAU_REC,
                                                            extra=torch.cat(extra), raw=self.mcfg.rec_raw, restarts=self.mcfg.rec_restarts)
            else:
                x = maximize_fn(fn, self.D, seed=self.seed * 1000 + self._opt_calls, extra=torch.cat(extra),
                                raw=self.mcfg.rec_raw, restarts=self.mcfg.rec_restarts)
        self.rec_prev = x
        cp = {"n_human": self.n["O"] + self.n["D"], "N_S": self.n["S"], "N_O": self.n["O"], "N_D": self.n["D"],
              "x_rec": x.tolist(), "U_rec": self.scorer.utility(x), "regret": self.scorer.regret(x),
              "wall_s": round(self.timer.total(), 3)}
        if self.mcfg.diagnostics:
            with self.timer("diag"), torch.no_grad():
                u_hat, gh = fn(self.Xtest), self.gh_fn()
                s_ = self.task.s
                U_true, a_true = (self.gh_test + self.a_test) / s_, self.a_test / s_  # latent (logit) scale
                diag = {"corr_U": _corr(u_hat, U_true), "rmse_U": _crmse(u_hat, U_true), "sd_U": float(U_true.std())}
                if gh is not None:
                    gh_hat = gh(self.Xtest)
                    diag["corr_gh"] = _corr(gh_hat, self.gh_test)
                    diag["rmse_gh"] = _crmse(gh_hat, self.gh_test / s_)
                    # amplitude of the estimate relative to truth/s (1 = right; <1 = shrunk towards the prior mean)
                    gt = self.gh_test / s_ - (self.gh_test / s_).mean()
                    diag["slope_gh"] = float(((gh_hat - gh_hat.mean()) @ gt).item() / max(gt.pow(2).sum().item(), 1e-12))
                    # reference "a = 0": the same method's g(h) piece alone as the estimate of U
                    diag["rmse_U_a0"] = _crmse(gh_hat, U_true)
                    if self.task.cfg.lam > 0 and (self.spec["joint"] or self.spec["d"] == "offset") and self.n["D"] > 0:
                        a_hat = u_hat - gh_hat
                        diag["corr_a"] = _corr(a_hat, a_true)
                        diag["rmse_a"] = _crmse(a_hat, a_true)
                        diag["rmse_a_a0"] = float(a_true.std(unbiased=False))  # centred RMSE of predicting a = 0
                with torch.no_grad():
                    hh = M.h_mean(self.hm, self.Xtest) if self.hm is not None else None
                if hh is not None:
                    diag["rmse_h"] = float((hh - self.task.h(self.Xtest)).pow(2).mean().sqrt())
                if self.spec["joint"] and self.jm is not None:
                    diag["rho"] = float(self.jm.covar_module.base_kernel.rho)
                cp["diag"] = diag
        cp["hyper"] = self._hyper()
        self.checkpoints.append(cp)

    def _hyper(self) -> dict:
        """Fitted kernel hyperparameters at this checkpoint (always logged, independent of ``diagnostics``)."""
        out = {}
        for name, mod in (("g", self.gm), ("design", self.dm), ("joint", self.jm)):
            if mod is None:
                continue
            k = mod.covar_module
            e = {"outputscale": float(k.outputscale)}
            if isinstance(k.base_kernel, M.JointKernel):
                e.update(rho=float(k.base_kernel.rho), ls_y=k.base_kernel.k_y.lengthscale.detach().reshape(-1).tolist(),
                         ls_a=k.base_kernel.k_a.lengthscale.detach().reshape(-1).tolist())
            else:
                e["lengthscale"] = k.base_kernel.lengthscale.detach().reshape(-1).tolist()
            out[name] = e
        if self.hm is not None:
            out["h_lengthscale"] = self.hm.covar_module.lengthscale.detach().reshape(-1, self.D).tolist()
        if self.cm is not None:
            out["c_lengthscale"] = self.cm.covar_module.lengthscale.detach().reshape(-1, self.D).tolist()
            out["rec_admissible"] = getattr(self, "rec_admissible", None)
        return out

    # -------------------------------------------------------------------- run
    def run(self) -> dict:
        seed_everything(self.seed)
        M.FIT_FAILURES.clear()
        M.FIT_FAILURES["count"] = 0
        mc = self.mcfg
        if self.spec["sim"]:
            n0 = mc.n_init_sim if mc.n_init_sim is not None else 2 * (self.D + 1)
            self._add_sims(sobol(n0, self.D, self.seed), "sobol_init")
            self.build_h()
        sched = make_schedule(self.spec["types"], self.budget, mc.frac_outcome, mc.schedule)
        for t, typ in enumerate(sched, start=1):
            self.outcome_comparison() if typ == "O" else self.design_comparison()
            if self.spec["sim"] and t % mc.sim_every == 0:
                self.simulate_step()
            if t % mc.checkpoint_every == 0 or t == self.budget:
                self.checkpoint()
        return {
            "task": self.task.cfg.to_dict(), "task_key": self.task.cfg.key(), "method": mc.to_dict(), "kind": self.kind,
            "budget": self.budget, "seed": self.seed, "schedule": "".join(sched),
            "u_opt": self.scorer.u_opt, "noise_scale_s": self.task.s, "std_g": self.task.std_g, "c_a": self.task.c_a,
            "counts": {"N_S": self.n["S"], "N_O": self.n["O"], "N_D": self.n["D"]},
            "final": {k: self.checkpoints[-1][k] for k in ("x_rec", "U_rec", "regret")},
            "checkpoints": self.checkpoints, "queries": self.queries,
            "timing": self.timer.summary(), "fit_failures": M.FIT_FAILURES["count"], "fit_status": dict(M.FIT_FAILURES), "versions": library_versions(),
            "refs": self.scorer.refs, "n_jittered_pairs": getattr(self, "n_jittered", 0), "engine": "pilot", **audit_fields(self.task, self.scorer),
        }


def run_engine(kind: str, problem_cfg, method_cfg, budget: int, seed: int) -> dict:
    if isinstance(problem_cfg, dict):
        problem_cfg = TaskConfig(**problem_cfg)
    if isinstance(method_cfg, dict):
        method_cfg = MethodConfig(**method_cfg)
    return Engine(kind, problem_cfg, method_cfg, budget, seed).run()
