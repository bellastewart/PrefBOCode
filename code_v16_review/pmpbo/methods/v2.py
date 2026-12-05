"""v2 engine: the paper's algorithm (PM-MR) with tuned widths, plus the proposal's three-action rule.

One round (everything on a finite candidate set C_t, as in the paper's finite-X_c option):

1. Candidates C_t: fresh Sobol designs + every simulated / compared design + the continuous maximiser
   x_hat of the posterior-mean utility + local perturbations of x_hat.
2. Plausible-optimal (active) set  M_t = {x in C_t : mu(x) - mu(x_hat) + beta * sd(x, x_hat) >= 0},
   sd^2 = posterior variance of the utility difference + simulation-induced variance at both designs
   (this is the elimination rule of Alg. 1 with multiplier beta and the outcome-error slack folded in).
3. Three uncertainties, each the largest posterior sd over pairs of M_t of one component of the
   utility difference:  u_S (h, propagated through g_hat),  u_O (g at the predicted outcome vectors),
   u_D (the unmeasured part a; for models without outcome duels: the whole difference).
4. schedule='adaptive' (three-action rule): do the action with the largest u / cost
   (simulate | outcome duel | design duel). Fixed schedules ('two_phase', 'interleaved') are ablations.
5. Query (select='mv', the paper's lines 7 and 10): outcome duel = pair of predicted outcome vectors of
   M_t with the largest posterior variance of the g-difference; design duel = pair of M_t with the
   largest posterior variance of the utility difference; simulation = design of M_t with the largest
   simulation-induced variance. select='opt' (proposal): every query uses (x_t, x_hat), x_t the
   optimistic maximiser. select='eubo': ablation, analytic EUBO over all pairs of C_t.
6. Joint logistic fit (Laplace MAP = regularised kernel logistic regression) and hyperparameter MAP.

Budgets are identical to the pilot engine: ``budget`` human comparisons; at most
``n_init_sim + budget // sim_every`` simulations (the adaptive rule may use fewer).
"""
from __future__ import annotations

import math

import numpy as np
import torch
from torch import Tensor

from .. import laplace as LP
from .. import models as M
from ..human import Human
from ..problems import sobol
from ..scoring import Scorer
from ..task import Task, TaskConfig
from ..util import Timer, audit_fields, library_versions, seed_everything
from .core import MethodConfig, _corr, _crmse, make_schedule, maximize_fn

MIN_PAIR_DIST = 1e-3

V2_KINDS = {
    # name: comparison types allowed, preference model, simulator access
    "ours_v2": dict(types="OD", model="joint", sim=True),
    "sim_design_composite_v2": dict(types="D", model="joint", sim=True),
    "pbo_v2": dict(types="D", model="plain", sim=False),
    "ours_v2_offset": dict(types="OD", model="offset", sim=True),
}


def pair_var(cov: Tensor) -> Tensor:
    """Var(f_i - f_j) for all pairs from a covariance matrix."""
    d = torch.diagonal(cov)
    return (d[:, None] + d[None, :] - 2 * cov).clamp_min(0.0)


def plausible_set(mu: Tensor, vt: Tensor, uh2: Tensor, beta: float, dup: Tensor | None = None) -> tuple[Tensor, int, int]:
    """Active set of Alg. 1 on a finite candidate set.

    Returns (mask of plausible-optimal candidates, index of the current best, index of the optimistic
    challenger = candidate != best with the largest upper bound on its advantage over the best)."""
    ihat = int(mu.argmax())
    ucb = mu - mu[ihat] + beta * (vt[:, ihat] + uh2 + uh2[ihat]).sqrt()
    mask = ucb >= 0
    mask[ihat] = True
    ucb = ucb.clone()
    ucb[ihat] = -float("inf")
    if dup is not None:  # (near-)copies of the current best cannot be its challenger
        ucb[dup[:, ihat]] = -float("inf")
    it = int(ucb.argmax())
    if int(mask.sum()) < 2:
        mask[it] = True
    return mask, ihat, it


def max_var_pair(V: Tensor, mask: Tensor, allowed: Tensor | None = None) -> tuple[int, int, float]:
    """Pair (i, j) inside ``mask`` with the largest V[i, j]; returns (i, j, V[i, j])."""
    W = V.clone()
    W[~mask] = -1.0
    W[:, ~mask] = -1.0
    W.fill_diagonal_(-1.0)
    if allowed is not None:
        W[~allowed] = -1.0
    flat = int(W.argmax())
    i, j = flat // W.shape[1], flat % W.shape[1]
    return i, j, float(W[i, j])


def eubo_matrix(mu: Tensor, V: Tensor) -> Tensor:
    """Analytic EUBO of every pair: E max(f_i, f_j) under the Gaussian posterior (q = 2 form of qEUBO)."""
    sd = V.clamp_min(1e-18).sqrt()
    dlt = mu[:, None] - mu[None, :]
    u = dlt / sd
    nrm = torch.distributions.Normal(0.0, 1.0)
    E = mu[:, None] * nrm.cdf(u) + mu[None, :] * nrm.cdf(-u) + sd * nrm.log_prob(u).exp()
    E.fill_diagonal_(-float("inf"))
    return E


class V2Engine:
    KINDS = V2_KINDS
    ENGINE = "v2"

    def __init__(self, kind: str, task_cfg: TaskConfig, mcfg: MethodConfig, budget: int, seed: int):
        self.kind, self.spec = kind, self.KINDS[kind]
        self.task, self.mcfg, self.budget, self.seed = Task(task_cfg), mcfg, budget, seed
        self.D, self.m = self.task.D, self.task.m
        self.scorer = Scorer(self.task)
        self.human = Human(self.task, seed)
        self.sim_rng = np.random.default_rng([int(seed), 104729])
        self.timer = Timer()
        z = lambda *s: torch.empty(*s, dtype=torch.double)  # noqa: E731
        self.Xs, self.Ys = z(0, self.D), z(0, self.m)
        self.Yw, self.Yl = z(0, self.m), z(0, self.m)  # outcome duels: winner / loser
        self.Xw, self.Xl = z(0, self.D), z(0, self.D)  # design duels: winner / loser
        self.hm = None
        self.pm: LP.PairModel | None = None  # joint / plain / offset-a model
        self.gm: LP.PairModel | None = None  # offset ablation: separate g model
        self.g_frozen = False
        self.queries, self.checkpoints, self.rounds = [], [], []
        self.n = {"S": 0, "O": 0, "D": 0}
        self.rec_prev: Tensor | None = None
        self._calls = 0
        if mcfg.diagnostics:
            self.Xtest = sobol(512, self.D, 424242)
            with torch.no_grad():
                self.gh_test = self.task.g(self.task.h(self.Xtest))
                self.a_test = self.task.a(self.Xtest)

    # ----------------------------------------------------------------- models
    def hmean(self, X: Tensor) -> Tensor:
        if self.mcfg.exact_h:
            return self.task.h(X)
        return M.h_mean(self.hm, X)

    def _kern(self) -> LP.Kern:
        loc = None
        scale = None
        if self.mcfg.ka_prior == "h_relevance" and self.hm is not None:
            # documented variant: centre the prior of each design lengthscale of k_a on the outcome GP's fitted
            # lengthscale for that variable (geometric mean over outcomes): variables that no measured outcome
            # depends on are a priori unlikely to drive the unmeasured part. An ASSUMPTION, off by default.
            ls = self.hm.covar_module.lengthscale.detach().reshape(-1, self.D)
            loc, scale = ls.log().mean(0), 1.0
        S = list(self.task.cfg.a_coords) if self.mcfg.ka_known_S else None
        if self.spec["model"] == "joint":
            if S is not None or self.mcfg.ka_saas:
                return LP.Kern("joint", m=self.m, D=self.D, a_dims=S, saas=self.mcfg.ka_saas)
            return LP.Kern("joint", m=self.m, D=self.D, ls_loc_a=loc, ls_scale_a=scale)
        if self.spec["model"] in ("concat", "concat_sp"):  # v16 simulator-informed PBO: z = [x, h_hat(x)]
            if S is not None:
                kern = LP.Kern("joint", m=self.D + self.m, D=self.D, a_dims=S, saas=self.mcfg.ka_saas)
            else:
                kern = LP.Kern("plain", dim=self.D + self.m, saas=self.mcfg.ka_saas)
            if self.spec["model"] == "concat_sp":  # v16b: z's lengthscales = ls_loc[0:D+m] in both kernels
                kern.ls_loc = kern.ls_loc.clone()
                kern.ls_loc[: self.D] = LP.ls_prior_loc(self.D)
                kern.ls_loc[self.D : self.D + self.m] = LP.ls_prior_loc(self.m)
            return kern
        if S is not None:  # preference-only BO told S: k_all(x, x') + rho * k_S(x_S, x_S') = the joint kernel with y := x
            return LP.Kern("joint", m=self.D, D=self.D, a_dims=S, saas=self.mcfg.ka_saas)
        return LP.Kern("plain", dim=self.D, ls_loc_a=loc, ls_scale_a=scale, saas=self.mcfg.ka_saas)

    def build(self, refit: bool = True) -> None:
        """(Re)build the preference model(s) from all duels under the current outcome model."""
        with self.timer("fit"):
            kind = self.spec["model"]
            prev = self.pm.theta if self.pm is not None else None
            if kind == "joint":
                with torch.no_grad():
                    Zw = torch.cat([M.aug_outcome(self.Yw, self.D), M.aug_design(self.hmean(self.Xw), self.Xw) if len(self.Xw) else torch.empty(0, self.m + self.D + 1, dtype=torch.double)])
                    Zl = torch.cat([M.aug_outcome(self.Yl, self.D), M.aug_design(self.hmean(self.Xl), self.Xl) if len(self.Xl) else torch.empty(0, self.m + self.D + 1, dtype=torch.double)])
                self.pm = LP.PairModel(self._kern(), Zw, Zl, theta=prev)
            elif kind in ("plain", "concat", "concat_sp"):
                self.pm = LP.PairModel(self._kern(), self.feat(self.Xw), self.feat(self.Xl), theta=prev)
            else:  # offset ablation: g from outcome duels (frozen once design duels start), a on designs with prior mean g_hat(h_hat(x))
                if not self.g_frozen:
                    gprev = self.gm.theta if self.gm is not None else None
                    self.gm = LP.PairModel(LP.Kern("plain", dim=self.m), self.Yw, self.Yl, theta=gprev)
                    if refit:
                        self.gm.fit()
                gm, hm = self.gm, self.hm
                self.pm = LP.PairModel(self._kern(), self.Xw, self.Xl, theta=prev, prior_mean=lambda X: gm.mean(M.h_mean(hm, X)))
            if refit:
                self.pm.fit()

    def feat(self, X: Tensor, Yhat: Tensor | None = None) -> Tensor:
        if self.spec["model"] == "joint":
            return M.aug_design(self.hmean(X) if Yhat is None else Yhat, X)
        if self.spec["model"] in ("concat", "concat_sp"):
            if len(X) == 0:
                z = torch.empty(0, self.D + self.m, dtype=torch.double)
            else:
                z = torch.cat([X, self.hmean(X) if Yhat is None else Yhat], -1)
            return M.aug_design(z, X) if self.mcfg.ka_known_S else z
        if self.spec["model"] == "plain" and self.mcfg.ka_known_S:
            return M.aug_design(X, X)  # additive known-S kernel of preference-only BO: z = (x, x, 1)
        return X

    def utility_fn(self):
        """Posterior-mean estimate of U(x)/s (up to a constant), differentiable in x."""
        return lambda X: self.pm.mean(self.feat(X))

    def gh_fn(self):
        kind = self.spec["model"]
        if kind == "joint":
            return lambda X: self.pm.mean(M.aug_outcome(self.hmean(X), self.D), "y")
        if kind == "offset":
            return lambda X: self.gm.mean(self.hmean(X))
        return None

    def g_mean_y(self, Y: Tensor) -> Tensor | None:
        kind = self.spec["model"]
        if kind == "joint":
            return self.pm.mean(M.aug_outcome(Y, self.D), "y")
        if kind == "offset":
            return self.gm.mean(Y)
        return None

    # ------------------------------------------------------------- candidates
    def candidates(self) -> Tensor:
        self._calls += 1
        mc = self.mcfg
        parts = [sobol(mc.n_cand, self.D, self.seed * 7919 + self._calls), self.Xs, self.Xw, self.Xl]
        if self.rec_prev is not None:
            parts.append(self.rec_prev.unsqueeze(0))
        C = torch.unique(torch.cat(parts), dim=0)
        fn = self.utility_fn()
        xhat = maximize_fn(fn, self.D, seed=self.seed * 1000 + self._calls, extra=C, raw=8, restarts=3, maxiter=40)
        self.rec_prev = xhat
        # local candidates: perturb a random subset of about min(D, 20) coordinates of x_hat (sd 0.1), as in
        # trust-region / high-dimensional Thompson-sampling candidate generation
        g = torch.Generator().manual_seed(self.seed * 104729 + self._calls)
        p = min(1.0, 20.0 / self.D)
        msk = torch.rand(mc.n_local, self.D, generator=g) < p
        loc = (xhat + 0.1 * torch.randn(mc.n_local, self.D, generator=g, dtype=torch.double) * msk).clamp(0, 1)
        return torch.cat([xhat.unsqueeze(0), loc, C])

    def posterior(self, C: Tensor) -> dict:
        """Posterior of the utility (and of its components) on the candidate designs."""
        kind = self.spec["model"]
        out = {"Yhat": None, "uh2": torch.zeros(len(C), dtype=torch.double), "cov_g": None, "cov_a": None, "mu_g": None}
        with torch.no_grad():
            if self.mcfg.exact_h:
                out["Yhat"] = self.task.h(C)
            elif self.spec["sim"]:
                post = self.hm.posterior(C.unsqueeze(1))
                Yhat, Ysd = post.mean.squeeze(1), post.variance.squeeze(1).clamp_min(0).sqrt()
                out["Yhat"] = Yhat
                # simulation-induced variance of the utility: h ~ outcome-GP posterior, pushed through g_hat
                g = torch.Generator().manual_seed(self.seed * 15485863 + self._calls)
                eps = torch.randn(self.mcfg.h_samples, *Yhat.shape, generator=g, dtype=torch.double)
                gs = self.g_mean_y((Yhat + Ysd * eps).reshape(-1, self.m))
                if gs is None and kind in ("concat", "concat_sp"):
                    Ys = (Yhat + Ysd * eps).reshape(-1, self.m)
                    gs = self.pm.mean(self.feat(C.repeat(self.mcfg.h_samples, 1), Ys))
                if gs is not None:
                    out["uh2"] = gs.reshape(self.mcfg.h_samples, -1).var(0)
            Z = self.feat(C, out["Yhat"])
            out["mu"], out["cov"] = self.pm.mean(Z), self.pm.cov(Z)
            if kind == "joint":
                out["cov_g"], out["cov_a"] = self.pm.cov(Z, "y"), self.pm.cov(Z, "a")
                out["mu_g"] = self.pm.mean(Z, "y")
            elif kind == "offset":
                out["cov_g"], out["mu_g"] = self.gm.cov(out["Yhat"]), self.gm.mean(out["Yhat"])
                if not self.g_frozen:  # phase 1: the utility estimate is g_hat(h_hat(x)) alone
                    out["mu"], out["cov"] = out["mu_g"], out["cov_g"]
        return out

    # -------------------------------------------------------------- one round
    def plan(self) -> dict:
        """Uncertainties and the query each action would ask."""
        mc = self.mcfg
        with self.timer("acq"):
            C = self.candidates()
            P = self.posterior(C)
            vt = pair_var(P["cov"])
            far = torch.cdist(C, C) >= MIN_PAIR_DIST  # near-duplicate designs are never asked as a pair (review notes/12, item 1)
            mask, ihat, it = plausible_set(P["mu"], vt, P["uh2"], mc.beta, dup=~far)
            vg = pair_var(P["cov_g"]) if P["cov_g"] is not None else None
            # component that only design duels can reduce: a (ours), or the whole difference (no outcome duels / plain / offset)
            vd = pair_var(P["cov_a"]) if (P["cov_a"] is not None and "O" in self.spec["types"]) else vt
            uh2 = P["uh2"]
            plan = {"C": C, "P": P, "n_plausible": int(mask.sum()), "n_cand": len(C)}
            if mc.select == "opt":
                plan["D"] = (it, ihat)
                plan["O"] = (it, ihat)
                plan["S"] = it if uh2[it] >= uh2[ihat] else ihat
                plan["u"] = {"S": float((uh2[it] + uh2[ihat]).sqrt()), "O": float(vg[it, ihat].sqrt()) if vg is not None else 0.0, "D": float(vd[it, ihat].sqrt())}
            else:
                i, j, _ = max_var_pair(vt, mask, allowed=far)
                _, _, vdmax = max_var_pair(vd, mask, allowed=far)
                plan["D"] = (i, j)
                plan["u"] = {"D": math.sqrt(max(vdmax, 0.0)), "O": 0.0}
                if vg is not None:
                    io, jo, vgmax = max_var_pair(vg, mask)
                    plan["O"], plan["u"]["O"] = (io, jo), math.sqrt(max(vgmax, 0.0))
                um = torch.where(mask, uh2, torch.full_like(uh2, -1.0))
                top = um.topk(2)
                plan["S"] = int(top.indices[0])
                plan["u"]["S"] = float(top.values.clamp_min(0).sum().sqrt())
                if mc.select == "eubo":  # ablation: EUBO pairs over the whole candidate set (no plausible-set restriction)
                    e = int(torch.where(far, eubo_matrix(P["mu"], vt), torch.full_like(vt, -float("inf"))).argmax())
                    plan["D"] = (e // len(C), e % len(C))
                    if vg is not None:
                        e = int(eubo_matrix(P["mu_g"], vg).argmax())
                        plan["O"] = (e // len(C), e % len(C))
            # expected one-step reduction of Var(f(x) - f(x_hat)), averaged over the plausible set, for each action's query
            # (Gaussian look-ahead with the logistic curvature p(1-p) at the predicted answer as the duel's precision,
            # so a duel whose answer the model already regards as certain is credited with almost no reduction)
            idx = mask.nonzero().squeeze(-1)
            nM = len(idx)

            def duel_gain(cov_Tq: Tensor, var_q: float, mu_q: float) -> float:
                p = 1.0 / (1.0 + math.exp(-max(min(mu_q, 30.0), -30.0)))
                return float((cov_Tq**2).mean() / (var_q + 1.0 / max(p * (1 - p), 1e-12)))

            cov = P["cov"]
            i, j = plan["D"]
            cT = cov[idx, i] - cov[idx, j] - cov[ihat, i] + cov[ihat, j]
            gain = {"D": duel_gain(cT, float(vt[i, j]), float(P["mu"][i] - P["mu"][j]))}
            if vg is not None and "O" in plan and self.spec["model"] == "joint":
                io, jo = plan["O"]
                Z = self.feat(C, P["Yhat"])
                with torch.no_grad():
                    cfg_ = self.pm.cross_cov(Z, Z[[io, jo]], "y")  # Cov(f(x), g(y_q))
                cT = cfg_[idx, 0] - cfg_[idx, 1] - cfg_[ihat, 0] + cfg_[ihat, 1]
                gain["O"] = duel_gain(cT, float(vg[io, jo]), float(P["mu_g"][io] - P["mu_g"][jo]))
            if self.spec["sim"]:
                # simulating x removes the simulation-induced variance at x: it enters every difference if x is the
                # current best, and one of the n_M differences otherwise
                others = torch.where(mask, uh2, torch.full_like(uh2, -1.0))
                others[ihat] = -1.0
                io_ = int(others.argmax())
                g_other, g_hat = float(others[io_].clamp_min(0)) / max(nM, 1), float(uh2[ihat])
                gain["S"] = max(g_other, g_hat)
                if mc.act_rule == "reduction" and mc.select != "opt":
                    plan["S"] = ihat if g_hat >= g_other else io_
            plan["gain"] = gain
            if mc.hyp_outcomes and vg is not None and mc.select == "mv":
                plan["O_hyp"] = self._hyp_pair(P["Yhat"][mask])
        return plan

    def _hyp_pair(self, Ym: Tensor):
        """Outcome duel over predicted profiles of the plausible set PLUS hypothetical vectors in their bounding
        box, restricted to mutually non-dominated pairs (if one vector is at least as good in every outcome the
        answer is known in advance for any monotone g, so such a duel cannot be informative)."""
        lo, hi = Ym.min(0).values, Ym.max(0).values
        pool = torch.cat([Ym, lo + (hi - lo) * sobol(64, self.m, self.seed * 31 + self._calls)])
        with torch.no_grad():
            cov = self.pm.cov(M.aug_outcome(pool, self.D), "y") if self.spec["model"] == "joint" else self.gm.cov(pool)
        ge = (pool[:, None, :] >= pool[None, :, :]).all(-1)
        nondom = ~(ge | ge.T)
        if not bool(nondom.any()):
            return None
        i, j, v = max_var_pair(pair_var(cov), torch.ones(len(pool), dtype=torch.bool), allowed=nondom)
        return pool[i], pool[j], math.sqrt(max(v, 0.0))

    def do_outcome(self, plan: dict) -> None:
        C, P = plan["C"], plan["P"]
        hyp = plan.get("O_hyp")
        if hyp is not None:
            y1, y2, x1, x2, how = hyp[0], hyp[1], None, None, self.mcfg.select + "_hyp"
        else:
            i, j = plan["O"]
            y1, y2, x1, x2, how = P["Yhat"][i], P["Yhat"][j], C[i].tolist(), C[j].tolist(), self.mcfg.select
        ans = self.human.compare_outcomes(y1, y2)
        w, l = (y1, y2) if ans["label"] == 1 else (y2, y1)
        self.Yw, self.Yl = torch.cat([self.Yw, w[None]]), torch.cat([self.Yl, l[None]])
        self.n["O"] += 1
        self.queries.append({"type": "O", "y1": y1.tolist(), "y2": y2.tolist(), "x1": x1, "x2": x2, "label": ans["label"], "tie": ans["tie"], "how": how})
        self.build()

    def do_design(self, plan: dict) -> None:
        C = plan["C"]
        i, j = plan["D"]
        x1, x2 = C[i], C[j]
        if self.spec["model"] == "offset" and not self.g_frozen:
            self.g_frozen = True  # g is frozen when the first design duel is asked
        ans = self.human.compare_designs(x1, x2)
        w, l = (x1, x2) if ans["label"] == 1 else (x2, x1)
        self.Xw, self.Xl = torch.cat([self.Xw, w[None]]), torch.cat([self.Xl, l[None]])
        self.n["D"] += 1
        self.queries.append({"type": "D", "x1": x1.tolist(), "x2": x2.tolist(), "label": ans["label"], "tie": ans["tie"], "how": self.mcfg.select})
        self.build()

    def _add_sims(self, X: Tensor, how: str) -> None:
        Y = self.task.simulate(X, self.sim_rng)
        self.Xs, self.Ys = torch.cat([self.Xs, X]), torch.cat([self.Ys, Y])
        for x, y in zip(X, Y):
            self.queries.append({"type": "S", "x": x.tolist(), "y": y.tolist(), "how": how})
        self.n["S"] += len(X)
        with self.timer("fit"):
            self.hm = M.fit_outcome_model(self.Xs, self.Ys)

    def do_sim(self, plan: dict) -> None:
        self._add_sims(plan["C"][plan["S"]].unsqueeze(0), self.mcfg.select)
        self.build(refit=False)  # designs are re-embedded under the new outcome model; hyperparameters kept

    # ---------------------------------------------------------- recommendation
    def checkpoint(self) -> None:
        fn = self.utility_fn()
        with self.timer("rec"):
            extra = [self.Xs, self.Xw, self.Xl]
            if self.rec_prev is not None:
                extra.append(self.rec_prev.unsqueeze(0))
            self._calls += 1
            x = maximize_fn(fn, self.D, seed=self.seed * 1000 + self._calls, extra=torch.cat(extra), raw=self.mcfg.rec_raw, restarts=self.mcfg.rec_restarts)
        self.rec_prev = x
        cp = {"n_human": self.n["O"] + self.n["D"], "N_S": self.n["S"], "N_O": self.n["O"], "N_D": self.n["D"],
              "x_rec": x.tolist(), "U_rec": self.scorer.utility(x), "regret": self.scorer.regret(x), "wall_s": round(self.timer.total(), 3), **self.scorer.parts(x)}
        if self.mcfg.diagnostics:
            with self.timer("diag"), torch.no_grad():
                u_hat, gh = fn(self.Xtest), self.gh_fn()
                s_ = self.task.s
                U_true, a_true = (self.gh_test + self.a_test) / s_, self.a_test / s_
                diag = {"corr_U": _corr(u_hat, U_true), "rmse_U": _crmse(u_hat, U_true), "sd_U": float(U_true.std())}
                ut = U_true - U_true.mean()
                diag["slope_U"] = float(((u_hat - u_hat.mean()) @ ut).item() / max(ut.pow(2).sum().item(), 1e-12))
                if gh is not None and (self.n["O"] + self.n["D"]) > 0:
                    gh_hat = gh(self.Xtest)
                    gt = self.gh_test / s_ - (self.gh_test / s_).mean()
                    diag["corr_gh"] = _corr(gh_hat, self.gh_test)
                    diag["rmse_gh"] = _crmse(gh_hat, self.gh_test / s_)
                    diag["slope_gh"] = float(((gh_hat - gh_hat.mean()) @ gt).item() / max(gt.pow(2).sum().item(), 1e-12))
                    diag["rmse_U_a0"] = _crmse(gh_hat, U_true)
                    if self.task.cfg.lam > 0 and self.n["D"] > 0:
                        a_hat = u_hat - gh_hat
                        at = a_true - a_true.mean()
                        diag["corr_a"] = _corr(a_hat, a_true)
                        diag["rmse_a"] = _crmse(a_hat, a_true)
                        diag["rmse_a_a0"] = float(a_true.std(unbiased=False))
                        diag["slope_a"] = float(((a_hat - a_hat.mean()) @ at).item() / max(at.pow(2).sum().item(), 1e-12))
                if self.hm is not None:
                    diag["rmse_h"] = float((self.hmean(self.Xtest) - self.task.h(self.Xtest)).pow(2).mean().sqrt())
                    if self.task.A is not None:
                        # lifted tasks: uniform designs give outcomes concentrated around the centre of the outcome space, so
                        # rmse_h above says little about the region where good designs live. Second test set: designs
                        # x = "every variable of group j equals z_j", z Sobol in the native cube (covers the whole outcome range)
                        grp = (self.task.A > 0).double().argmax(0)
                        Xsp = sobol(512, self.task.d_native, 424243)[:, grp]
                        diag["rmse_h_spread"] = float((self.hmean(Xsp) - self.task.h(Xsp)).pow(2).mean().sqrt())
                        diag["sd_h_spread"] = float(self.task.h(Xsp).std(0).mean())
                        diag["sd_h_uniform"] = float(self.task.h(self.Xtest).std(0).mean())
                th, kn = self.pm.theta, self.pm.kern
                diag["s2"] = float(th[0].exp())
                if kn.kind == "joint":
                    diag["rho"] = float(th[1].exp())
                diag["ls_a"] = [round(v, 3) for v in th[kn.a0 : kn.n_base].exp().tolist()]
                cp["diag"] = diag
        cp["hyper"] = self._hyper()
        self.checkpoints.append(cp)

    def _hyper(self) -> dict:
        """Fitted kernel hyperparameters at this checkpoint (always logged, independent of ``diagnostics``)."""
        def one(pm):
            th, kn = pm.theta.exp().tolist(), pm.kern
            extra = {"tau": th[-1]} if kn.saas else {}
            if kn.kind == "joint":
                m = kn.m
                return {"outputscale": th[0], "rho": th[1], "ls_y": th[2 : 2 + m], "ls_a": th[2 + m : kn.n_base], "n_duels": pm.k, **extra}
            return {"outputscale": th[0], "lengthscale": th[1 : kn.n_base], "n_duels": pm.k, **extra}

        out = {"pref": one(self.pm)}
        if self.gm is not None:
            out["g"] = one(self.gm)
        if self.hm is not None:
            out["h_lengthscale"] = self.hm.covar_module.lengthscale.detach().reshape(-1, self.D).tolist()
        return out

    # -------------------------------------------------------------------- run
    def run(self) -> dict:
        seed_everything(self.seed)
        LP.FIT_STATUS.clear()
        M.FIT_FAILURES.clear()
        M.FIT_FAILURES["count"] = 0
        mc, types = self.mcfg, self.spec["types"]
        sim_cap = 0
        if mc.exact_h:
            self.spec = {**self.spec, "sim": False}
        if self.spec["sim"]:
            n0 = mc.n_init_sim if mc.n_init_sim is not None else 2 * (self.D + 1)
            self._add_sims(sobol(n0, self.D, self.seed), "sobol_init")
            sim_cap = n0 + self.budget // mc.sim_every
        self.build()
        adaptive = mc.schedule == "adaptive"
        if self.spec["model"] == "offset" and adaptive:
            raise ValueError("the offset model needs a fixed two-phase schedule (g is frozen when design duels start)")
        sched = None if adaptive else make_schedule(types, self.budget, mc.frac_outcome, mc.schedule)
        actions = []
        while self.n["O"] + self.n["D"] < self.budget:
            t = self.n["O"] + self.n["D"]
            plan = self.plan()
            u = plan["u"]
            if adaptive:
                v = plan["gain"] if mc.act_rule == "reduction" else u
                score = {"D": v["D"] / mc.c_D}
                if "O" in types and "O" in v and "O" in plan:
                    score["O"] = v["O"] / mc.c_O
                if self.spec["sim"] and self.n["S"] < sim_cap:
                    score["S"] = v["S"] / mc.c_S
                act = max(score, key=score.get)
            else:
                act = sched[t]
            self.rounds.append({"n_human": t, "action": act, "u_S": u.get("S", 0.0), "u_O": u.get("O", 0.0), "u_D": u["D"],
                                "n_plausible": plan["n_plausible"], "n_cand": plan["n_cand"], "gain": {k: round(v, 6) for k, v in plan.get("gain", {}).items()}})
            actions.append(act)
            if act == "S":
                self.do_sim(plan)
                continue
            self.do_outcome(plan) if act == "O" else self.do_design(plan)
            t += 1
            if not adaptive and self.spec["sim"] and t % mc.sim_every == 0:
                plan = self.plan()
                self.do_sim(plan)
                actions.append("S")
            if t % mc.checkpoint_every == 0 or t == self.budget:
                self.checkpoint()
        return self._result(actions)

    def _result(self, actions: list) -> dict:
        mc = self.mcfg
        fit_status = {"count": LP.FIT_STATUS.get("exception", 0) + M.FIT_FAILURES["count"], **{k: v for k, v in LP.FIT_STATUS.items()}}
        return {
            "task": self.task.cfg.to_dict(), "task_key": self.task.cfg.key(), "method": mc.to_dict(), "kind": self.kind,
            "budget": self.budget, "seed": self.seed, "schedule": "".join(actions),
            "u_opt": self.scorer.u_opt, "noise_scale_s": self.task.s, "std_g": self.task.std_g, "c_a": self.task.c_a,
            "counts": {"N_S": self.n["S"], "N_O": self.n["O"], "N_D": self.n["D"]},
            "final": {k: self.checkpoints[-1][k] for k in ("x_rec", "U_rec", "regret", "regret_gh", "regret_a")},
            "checkpoints": self.checkpoints, "queries": self.queries, "rounds": self.rounds,
            "action_split": {a: actions.count(a) for a in "SOD"}, "engine": self.ENGINE, "refs": self.scorer.refs, **audit_fields(self.task, self.scorer),
            "timing": self.timer.summary(), "fit_failures": fit_status["count"], "fit_status": fit_status, "versions": library_versions(),
        }


def run_v2(kind: str, problem_cfg, method_cfg, budget: int, seed: int, **overrides) -> dict:
    from dataclasses import replace

    if isinstance(problem_cfg, dict):
        problem_cfg = TaskConfig(**problem_cfg)
    if isinstance(method_cfg, dict):
        method_cfg = MethodConfig(**method_cfg)
    return V2Engine(kind, problem_cfg, replace(method_cfg, **overrides), budget, seed).run()
