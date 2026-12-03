"""Round-2 baselines (notes/21, round-2 section; notes/27): the strongest good-faith variant of each approach.

Round 1 (`baselines.py`) froze a finite candidate set before the first comparison, so its result was the floor of
that set. Here every approach may keep using the engineer after its pick:

``mobo_pick_refine``   multi-objective BO on the outcomes, the engineer picks among the front for N_PICK comparisons
                       (challenger against the current best),
                       then the SAME duel GP (all duels, warm hyperparameters) continues as preference BO with the v2
                       candidate sets and a continuous recommendation.
``bope_then_pick_k30`` round-1 B2 with k = 30 candidates, separation 0.2 and the challenger-against-incumbent pair.
``bope_then_refine``   BOPE for 20 outcome comparisons, then the residual engine with BOPE's g_hat as the proxy: latent
                       = c * g_hat(h_hat(x)) + delta(x), c learned, design duels only.
``residual_two_phase_wlin``  proxy = sum_j w_j h_hat_j(x) with non-negative weights LEARNED with the residual (the
                       hypothesis of Cercola et al.); ``*_sched`` arms: simulations decided by the engine's own
                       simulate-or-ask rule (as sim_design_composite_v2) instead of all up front.
``random_then_pick_chal``    round-1 R1 with the challenger pair rule.
``*_simsfirst``        OUR methods, unchanged, with the simulation budget of B3 (N_def designs before the first comparison,
                       none later), by configuration only.

All are our implementations. Nothing here changes a round-1 or an earlier method.
"""
from __future__ import annotations

import math
from dataclasses import replace

import numpy as np
import torch
from botorch.utils.multi_objective.pareto import is_non_dominated
from scipy.optimize import minimize
from torch import Tensor

from .. import laplace as LP
from .. import models as M
from ..problems import sobol
from ..task import Task, TaskConfig
from ..util import seed_everything
from .baselines import BETA, ResidualEngine, ThenPick, _bope_pick, _cfg, _residual, _then_pick, n_sims_default
from .core import Engine, MethodConfig
from .v2 import V2Engine

N_PICK = 20  # mobo_pick_refine: comparisons spent on the front before refinement (prototype of notes/27: 30; DEV_LEDGER entry 9: 20)
PICK_RULE = "opt"  # pair rule of the pick phase: 'opt' (challenger against the best) | 'mv' (v2 rule on the front, the prototype); DEV_LEDGER entry 2b
K30, SEP30 = 30, 0.2  # bope_then_pick_k30 (fixed by the manager after notes/27)
FRAC_O_REFINE = 0.2  # bope_then_refine: share of outcome comparisons (20 of 100)
W_PRIOR_SD = 0.75  # log-weight prior sd of the learned-weights proxy (= the sd of the round-1 scale prior)
W_PRIOR_KIND = "standardised"  # prior centre of the weights: 'standardised' | 'equal_raw' (see WeightedResidualEngine); DEV_LEDGER entry 10


# ------------------------------------------------------------------ B1 strongest
class PickRefine(V2Engine):
    """mobo_pick_refine. Stage 1 = stage 1 of `mobo_then_pick` (N_def simulations, front first). Pick phase: the first
    ``n_pick`` design duels are between front designs (pair = optimistic challenger against the current best, or the v2
    max-variance pair with pick_rule='mv'; recommendation = best front design).
    Refine phase: the same duel model continues with the standard v2 candidate sets (fresh Sobol designs, every compared
    design, the continuous maximiser, local perturbations), max-variance pair in the plausible set, continuous
    recommendation. The duel model is the plain design kernel of `pbo_v2`; the outcomes are used by stage 1 only.
    ``stage1``: optional (Xs, Ys) of an identical stage 1 computed elsewhere (development runs only)."""

    def __init__(self, task_cfg, mcfg, budget: int, seed: int, n_pick: int = N_PICK, pick_rule: str = PICK_RULE, stage1=None):
        if isinstance(task_cfg, dict):
            task_cfg = TaskConfig(**task_cfg)
        self._task_cfg, self._mcfg_in = task_cfg, _cfg(mcfg)
        super().__init__("pbo_v2", task_cfg, replace(self._mcfg_in, schedule="adaptive", beta=BETA, select="mv"), budget, seed)
        self.n_pick, self.pick_rule, self._stage1 = n_pick, pick_rule, stage1
        self.F = torch.empty(0, self.D, dtype=torch.double)

    def _in_pick(self) -> bool:
        return self.n["D"] < self.n_pick

    def candidates(self) -> Tensor:
        if self._in_pick():
            self._calls += 1
            return self.F
        return super().candidates()

    def plan(self) -> dict:
        if self._in_pick() and self.pick_rule == "opt":
            keep = self.mcfg
            self.mcfg = replace(keep, select="opt")
            try:
                return super().plan()
            finally:
                self.mcfg = keep
        return super().plan()

    def do_design(self, plan: dict) -> None:
        tag = f"pick_{self.pick_rule}" if self._in_pick() else "refine_mv"
        super().do_design(plan)
        self.queries[-1]["how"] = tag

    def checkpoint(self) -> None:
        if self.n_pick and self.n["D"] <= self.n_pick:
            with torch.no_grad():
                x = self.F[int(self.pm.mean(self.F).argmax())].clone()
                floor = self.scorer.u_opt - float(self.task.U(self.F).max())  # diagnostic only, never fed back
            cp = {"n_human": self.n["O"] + self.n["D"], "N_S": self.n["S"], "N_O": self.n["O"], "N_D": self.n["D"], "x_rec": x.tolist(),
                  "U_rec": self.scorer.utility(x), "regret": self.scorer.regret(x), "wall_s": round(self.timer.total(), 3), "stage": "pick",
                  **self.scorer.parts(x),  # the regret split the v5 log requires (port fix, DEV_LEDGER entry 18)
                  "n_candidates": len(self.F), "candidate_floor": floor, "hyper": self._hyper()}
            self.checkpoints.append(cp)
            return
        super().checkpoint()
        self.checkpoints[-1]["stage"] = "refine"

    def run(self) -> dict:
        if self._stage1 is None:
            r = ThenPick("mobo", False, "upfront", self._task_cfg, self._mcfg_in, self.budget, self.seed)
            r.start()
            r.add_sims(sobol(r.n0, r.D, self.seed), "sobol_init")
            while r.n["S"] < r.total:
                r._sim_round()
            Xs, Ys, sq, fails = r.Xs, r.Ys, r.queries, r.settings.get("acq_failures", 0) + M.FIT_FAILURES["count"]
        else:
            Xs, Ys = self._stage1
            sq, fails = [{"type": "S", "x": x.tolist(), "y": y.tolist(), "how": "stage1_cached"} for x, y in zip(Xs, Ys)], 0
        t_stage1 = self.timer.total()
        self.F = Xs[is_non_dominated(Ys)]
        n_pick_planned = self.n_pick
        if len(self.F) < 2:  # one measured outcome: nothing to pick from; the single front design is a standing candidate of the refinement
            self.n_pick = 0
            self.Xs = self.F.clone()
        self.queries = list(sq)
        self.n["S"] = len(Xs)
        L = super().run()  # reseeds; spec['sim'] is False, so the v2 loop asks design duels only and uses no outcome model
        ns = len(Xs)
        L.update(kind="mobo_pick_refine", engine="baselines", schedule="S" * ns + L["schedule"])
        L["action_split"]["S"] = ns
        L["baseline_settings"] = {"n_pick": self.n_pick, "n_pick_planned": n_pick_planned, "pick_rule": self.pick_rule, "n_front": len(self.F),
                                  "N_S_planned": ns, "beta": BETA, "stage1_seconds": round(t_stage1, 2), "stage1_failures": fails,
                                  "stage1_cached": self._stage1 is not None}
        return L


# ------------------------------------------------------------------ B2 strongest (ii)
class BopeRefine(ResidualEngine):
    """bope_then_refine. Stage 1: the unchanged `bope` engine for ``n_O`` outcome comparisons (its queries are those of a
    `bope` run with the same seed), then the rest of the common simulation allowance with BOPE's own rule. Stage 2: the
    residual engine with proxy p(y) = BOPE's posterior-mean g_hat(y) (frozen), a learned scale c, a residual GP on the
    design, v2 candidate sets, continuous recommendation; design duels only, no further simulation."""

    def __init__(self, task_cfg, mcfg, budget: int, seed: int, frac_outcome: float = FRAC_O_REFINE):
        super().__init__("bope_ghat", task_cfg, mcfg, budget, seed)
        self.kind, self.frac_outcome = "bope_then_refine", frac_outcome

    def run(self) -> dict:
        mc, budget, seed = self.mcfg, self.budget, self.seed
        eng = Engine("bope", self.task.cfg, mc, budget, seed)
        self._reset()  # seeding after construction, as Engine.run does
        n0 = mc.n_init_sim if mc.n_init_sim is not None else 2 * (self.D + 1)
        eng._add_sims(sobol(n0, self.D, seed), "sobol_init")
        eng.build_h()
        n_O = max(1, int(round(self.frac_outcome * budget)))
        actions = ["S"] * n0
        for t in range(1, n_O + 1):  # identical to Engine.run for the first n_O comparisons
            eng.outcome_comparison()
            actions.append("O")
            if t % mc.sim_every == 0:
                eng.simulate_step()
                actions.append("S")
            if t % mc.checkpoint_every == 0:
                eng.checkpoint()
        for _ in range(budget // mc.sim_every - n_O // mc.sim_every):  # same total N_S as `bope`, spent before the design duels
            eng.simulate_step()
            actions.append("S")
        # hand-over: one engineer (same random stream), BOPE's simulations, outcome model and g_hat
        gm = eng.gm
        self.human, self.Xs, self.Ys, self.hm = eng.human, eng.Xs, eng.Ys, eng.hm
        self.queries, self.checkpoints = eng.queries, eng.checkpoints
        self.n["S"], self.n["O"] = eng.n["S"], eng.n["O"]
        self.p = lambda Y: M.pairwise_mean(gm, Y)
        self._set_prior()
        self.build()
        # design duels until the human budget is used (V2 counts in self.n['D']; the loop of _phase2 runs to budget duels)
        full, self.budget = self.budget, self.budget - n_O
        try:
            self._phase2(actions)
        finally:
            self.budget = full
        L = self._log(actions, n0, frac_outcome=self.frac_outcome, n_outcome=n_O, stage1_timing=eng.timer.summary(),
                      n_jittered_pairs=getattr(eng, "n_jittered", 0))
        return L

    def checkpoint(self) -> None:  # checkpoints are on the common axis: outcome + design comparisons
        if (self.n["O"] + self.n["D"]) % self.mcfg.checkpoint_every == 0 or self.n["D"] == self.budget:
            super().checkpoint()
            self.checkpoints[-1]["stage"] = 2

    def _phase2(self, actions: list) -> None:
        mc = self.mcfg
        while self.n["D"] < self.budget:
            t = self.n["D"]
            plan = self.plan()
            u = plan["u"]
            self.rounds.append({"n_human": self.n["O"] + t, "action": "D", "u_S": u.get("S", 0.0), "u_O": 0.0, "u_D": u["D"],
                                "n_plausible": plan["n_plausible"], "n_cand": plan["n_cand"], "gain": {k: round(v, 6) for k, v in plan.get("gain", {}).items()}})
            self.do_design(plan)
            actions.append("D")
            self.checkpoint()


# ------------------------------------------------------------------ B3 strongest
class WeightedProxyPairModel(LP.PairModel):
    """Laplace duel GP with latent  f(x) = sum_j w_j phi_j(x) + delta(x):  phi given features (here the predicted
    outcomes), w_j > 0 learned (log w fitted with the kernel hyperparameters on the Laplace evidence; Gaussian prior
    on each log w_j), delta ~ GP(0, s2 * RBF_ARD). With one feature this is `ScaledProxyPairModel` (tested)."""

    def __init__(self, kern: LP.Kern, Zw: Tensor, Zl: Tensor, feats, w_prior: tuple, theta: Tensor | None = None, log_w: Tensor | None = None):
        self.feats, self.w_loc, self.w_sd = feats, torch.as_tensor(w_prior[0], dtype=torch.double).reshape(-1), float(w_prior[1])
        self.log_w = (self.w_loc.clone() if log_w is None else torch.as_tensor(log_w, dtype=torch.double).reshape(-1).clone())
        q = len(self.w_loc)
        with torch.no_grad():
            self.PD = (feats(Zw.double()) - feats(Zl.double())).double().reshape(-1, q) if len(Zw) else torch.zeros(0, q, dtype=torch.double)
        super().__init__(kern, Zw, Zl, theta=theta, prior_mean=None)
        self.prior_mean = lambda Z: self.feats(Z) @ self.log_w.exp()

    @property
    def w(self) -> list:
        return self.log_w.exp().tolist()

    def _mean_d(self) -> Tensor:
        return self.PD @ self.log_w.exp()

    def _nlp(self, th: Tensor, lw: Tensor) -> Tensor:
        Kd = self._Kd(th)
        md = self.PD @ lw.exp()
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
        return -(logz + self.kern.log_prior(th) - 0.5 * (((lw - self.w_loc) / self.w_sd) ** 2).sum())

    def fit(self, extra_starts: int = 1, maxiter: int = 60) -> "WeightedProxyPairModel":
        if self.k == 0:
            return self
        q, n = len(self.w_loc), self.kern.n_par
        kb = self.kern.bounds() + [(float(l) - 8.0, float(l) + 8.0) for l in self.w_loc]
        lo, hi = np.array([b[0] for b in kb]), np.array([b[1] for b in kb])

        def fun(x):
            z = torch.tensor(x, dtype=torch.double, requires_grad=True)
            v = self._nlp(z[:n], z[n:])
            (g,) = torch.autograd.grad(v, z)
            return v.item(), g.numpy()

        starts = [np.concatenate([self.theta.numpy(), self.log_w.numpy()])]
        if extra_starts:
            starts.append(np.concatenate([self.kern.default_theta().numpy(), self.w_loc.numpy()]))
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
        keep = (self.theta.clone(), self.log_w.clone())
        if best is not None:
            self.theta, self.log_w = torch.tensor(best.x[:n], dtype=torch.double), torch.tensor(best.x[n:], dtype=torch.double)
        try:
            self._refresh()
        except Exception:  # noqa: BLE001
            LP.FIT_STATUS["refresh_failed"] = LP.FIT_STATUS.get("refresh_failed", 0) + 1
            self.theta, self.log_w = keep
            self._refresh()
        return self


class WeightedResidualEngine(ResidualEngine):
    """residual_two_phase_wlin: the residual engine with the proxy sum_j w_j h_hat_j(x), w_j > 0 learned.
    Prior: log w_j ~ N(log(2 / (sqrt(m) sd_j)), 0.75), sd_j = sd of outcome j over the method's own simulations, so that
    the proxy component has the prior amplitude of every other latent component (variance 4) spread equally over the
    outcomes. No hidden information: with all w_j equal this is the equal-weight linear guess."""

    def __init__(self, proxy: str, task_cfg, mcfg, budget: int, seed: int):
        super().__init__("wlin", task_cfg, mcfg, budget, seed)
        self.p = lambda Y: Y.mean(-1)  # phase-1 expected improvement uses the equal-weight guess (no weights are known yet)
        self.w_prior = (torch.zeros(self.m, dtype=torch.double), W_PRIOR_SD)
        self.w_prior_kind = W_PRIOR_KIND

    def _set_prior(self) -> None:
        if self.w_prior_kind == "equal_raw":
            # centred on the equal-weight linear guess at the scale the fixed-proxy arm starts from: w_j = c0 / m for every j,
            # c0 = 2 / sd(mean outcome) the prior median of `residual_two_phase_lin`'s scale. The method then starts exactly
            # where `_lin` starts and differs from it only by being allowed to move the weights apart.
            sd_p = float(self.Ys.mean(-1).std().clamp_min(1e-9))
            self.w_prior = (torch.full((self.m,), math.log(2.0 / (self.m * sd_p)), dtype=torch.double), W_PRIOR_SD)
        else:  # 'standardised' (notes/27, section 4): equal weight on the outcomes divided by their spread
            sd = self.Ys.std(0).clamp_min(1e-9)
            self.w_prior = ((2.0 / (math.sqrt(self.m) * sd)).log(), W_PRIOR_SD)
        self.c_prior = (self.w_prior[0].tolist(), W_PRIOR_SD)  # logged under the round-1 key

    def build(self, refit: bool = True) -> None:
        with self.timer("fit"):
            prev = self.pm
            self.pm = WeightedProxyPairModel(LP.Kern("plain", dim=self.D), self.Xw, self.Xl, self.hmean, self.w_prior,
                                             theta=prev.theta if prev is not None else None, log_w=prev.log_w if prev is not None else None)
            if refit:
                self.pm.fit()

    def gh_fn(self):
        return lambda X: self.hmean(X) @ self.pm.log_w.exp()

    def g_mean_y(self, Y: Tensor) -> Tensor | None:
        return Y @ self.pm.log_w.exp()

    def _scale(self):
        return self.pm.w

    def _hyper(self) -> dict:
        out = V2Engine._hyper(self)
        out["pref"]["proxy_weights"] = self.pm.w
        return out


# ------------------------------------------------------------------ registry entries
def _pick_refine(problem_cfg, method_cfg, budget, seed):
    return PickRefine(problem_cfg, method_cfg, budget, seed).run()


def _bope_refine(problem_cfg, method_cfg, budget, seed):
    if isinstance(problem_cfg, dict):
        problem_cfg = TaskConfig(**problem_cfg)
    return BopeRefine(problem_cfg, replace(_cfg(method_cfg), beta=BETA, select="mv", schedule="two_phase", frac_outcome=FRAC_O_REFINE), budget, seed).run()


def _simsfirst(kind: str):
    """An existing v2 method, unchanged, with B3's simulation budget: N_def = 2(D+1) + budget // sim_every Sobol designs
    before the first comparison and none later (n_init_sim = N_def; the adaptive rule's cap equals the initial count)."""

    def f(problem_cfg, method_cfg, budget, seed):
        from .v2 import run_v2

        if isinstance(problem_cfg, dict):
            problem_cfg = TaskConfig(**problem_cfg)
        mc = _cfg(method_cfg)
        n_def = n_sims_default(Task(problem_cfg).D, budget, replace(mc, n_init_sim=None))[1]
        return run_v2(kind, problem_cfg, replace(mc, n_init_sim=n_def, sim_every=10**9), budget, seed, schedule="adaptive", beta=BETA)

    return f


BASELINES2 = {
    "mobo_pick_refine": _pick_refine,
    "bope_then_pick_k30": _bope_pick(0.5, k=K30, sep=SEP30, rule="challenger"),
    "bope_then_refine": _bope_refine,
    "residual_two_phase_wlin": _residual("wlin", cls=WeightedResidualEngine),
    "residual_two_phase_wlin_sched": _residual("wlin", sims="matched", cls=WeightedResidualEngine),
    "residual_two_phase_lin_sched": _residual("lin", sims="matched"),
    "residual_two_phase_trueg_sched": _residual("trueg", sims="matched"),
    "random_then_pick_chal": _then_pick("random", rule="challenger"),
    "ours_v2_beta1_simsfirst": _simsfirst("ours_v2"),
    "sim_design_composite_v2_beta1_simsfirst": _simsfirst("sim_design_composite_v2"),
}
