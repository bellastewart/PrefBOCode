"""v3 engine (notes/26): continuous search, outcome duels first, paced simulations at plausible designs.

What changes relative to the v2 engine (each change has its own switch, so each can be ablated):

1. ``cont`` — continuous search. Every round the candidate set contains, besides v2's pool, (a) the maximiser x_hat of
   the posterior-mean utility found by multi-start L-BFGS over x (more starts and iterations than v2's per-round search)
   and (b) ``n_chal`` OPTIMISTIC CHALLENGERS: local maximisers over continuous x of the advantage upper bound

       ucb(x) = mu(x) - mu(x_hat) + beta * sd(f(x) - f(x_hat)),

   i.e. of the membership function of the plausible-optimal set itself. A challenger with ucb >= 0 is a plausible-optimal
   design by construction, so the set no longer depends on whether a Sobol pool happens to contain good designs (at
   d = 50 the best of 256 Sobol designs is several noise scales short on g(h)). The pair rule is unchanged (largest
   posterior variance of the difference inside the plausible set). Applies to all three v3 methods.
2. ``act3='staged'`` — the theory's round structure. Stage 1: outcome duels on the predicted profiles of designs that are
   plausible-optimal for the MEASURED part g(h(x)) alone, until the largest posterior sd of a g-difference inside that
   set is at most ``tau_O`` latent units (one Bradley-Terry noise scale) or ``max_frac_O`` of the budget is used.
   Stage 2: design duels by the paper's rule; before a design pair is shown, if the measured part of that comparison is
   less certain than both the unmeasured part and ``tau_O``, the pair's predicted outcome profiles are asked as an
   outcome duel instead (its answer is not confounded by a). ``act3='reduction'`` keeps v2's cost-aware rule (ablation).
3. ``sim3='paced'`` — simulations on BOPE's schedule (one per ``sim_every`` comparisons, same cap as v2/BOPE), each at
   the plausible-optimal design whose modelled utility is most uncertain because of the outcome model. With continuous
   candidates this simulates the optimised incumbent and its challengers, i.e. where the optimum is believed to be.

``pbo_v3`` gets change 1 only (it has no simulator and no outcome duels); ``sim_design_composite_v3`` gets 1 and 3.
"""
from __future__ import annotations

import math

import numpy as np
import torch
from scipy.optimize import minimize
from torch import Tensor

from .. import laplace as LP
from .. import models as M
from ..problems import sobol
from ..task import TaskConfig
from ..util import seed_everything
from .core import MethodConfig, maximize_fn
from .v2 import MIN_PAIR_DIST, V2Engine, max_var_pair, pair_var, plausible_set

V3_KINDS = {
    "ours_v3": dict(types="OD", model="joint", sim=True),
    "sim_design_composite_v3": dict(types="D", model="joint", sim=True),
    "pbo_v3": dict(types="D", model="plain", sim=False),
    "sipbo_v3": dict(types="D", model="concat", sim=True),  # v16: simulator-informed PBO, GP on [x, h_hat(x)]
    "sipbo_sp_v3": dict(types="D", model="concat_sp", sim=True),  # v16b: same, h_hat lengthscales get the m-dim prior
}


def local_maxima(fn, starts: Tensor, maxiter: int = 60) -> Tensor:
    """Run L-BFGS-B from every row of ``starts`` (jointly; fn is row-separable) inside [0,1]^D and return the end points.
    A row whose value did not improve (or became non-finite) keeps its start."""
    r, D = starts.shape

    def f(z):
        Z = torch.tensor(z, dtype=torch.double).view(r, D).requires_grad_(True)
        val = fn(Z).sum()
        (g,) = torch.autograd.grad(val, Z)
        return -val.item(), -g.reshape(-1).numpy()

    res = minimize(f, starts.reshape(-1).numpy(), jac=True, method="L-BFGS-B", bounds=[(0.0, 1.0)] * (r * D), options={"maxiter": maxiter})
    Xf = torch.tensor(res.x, dtype=torch.double).view(r, D).clamp(0, 1)
    with torch.no_grad():
        v0, v1 = fn(starts), torch.nan_to_num(fn(Xf), nan=-float("inf"))
    keep = v1 >= v0
    return torch.where(keep[:, None], Xf, starts)


class V3Engine(V2Engine):
    KINDS = V3_KINDS
    ENGINE = "v3"

    def __init__(self, kind, task_cfg, mcfg, budget, seed):
        super().__init__(kind, task_cfg, mcfg, budget, seed)
        self.g_resolved = False  # stage 1 (outcome duels) finished
        self.chal_prev: Tensor | None = None
        self.search_comp: str | None = None  # 'y' while searching on the measured part only (stage 1)

    # ------------------------------------------------------------- continuous search
    def _mean_fn(self, comp: str | None):
        if comp == "y":
            return self.gh_fn()
        return self.utility_fn()

    def ucb_fn(self, xhat: Tensor, comp: str | None = None):
        """x -> mu(x) - mu(x_hat) + beta * posterior sd of f(x) - f(x_hat) (f = utility, or its measured part if comp='y').
        Differentiable in x; >= 0 exactly on the plausible-optimal set (without the simulation slack)."""
        beta = self.mcfg.beta
        if self.spec["model"] == "joint" and comp == "y":
            feat = lambda X: M.aug_outcome(self.hmean(X), self.D)  # noqa: E731
        else:
            feat, comp = self.feat, None
        with torch.no_grad():
            zh = feat(xhat.unsqueeze(0))
            mh = self.pm.mean(zh, comp)

        def f(X):
            Z = feat(X)
            return self.pm.mean(Z, comp) - mh + beta * (self.pm.diff_var(Z, zh, comp) + 1e-10).sqrt()

        return f

    def _local(self, xhat: Tensor, n: int) -> Tensor:
        """v2's local candidates: perturb a random subset of about min(D, 20) coordinates of x_hat (sd 0.1)."""
        g = torch.Generator().manual_seed(self.seed * 104729 + self._calls)
        p = min(1.0, 20.0 / self.D)
        msk = torch.rand(n, self.D, generator=g) < p
        return (xhat + 0.1 * torch.randn(n, self.D, generator=g, dtype=torch.double) * msk).clamp(0, 1)

    def candidates(self) -> Tensor:
        if not self.mcfg.cont:
            return super().candidates()
        self._calls += 1
        mc, comp = self.mcfg, self.search_comp
        pool = sobol(mc.n_cand, self.D, self.seed * 7919 + self._calls)
        parts = [pool, self.Xs, self.Xw, self.Xl]
        if self.rec_prev is not None:
            parts.append(self.rec_prev.unsqueeze(0))
        C = torch.unique(torch.cat(parts), dim=0)
        extra = C if self.chal_prev is None else torch.cat([C, self.chal_prev])
        fn = self._mean_fn(comp)
        xhat = maximize_fn(fn, self.D, seed=self.seed * 1000 + self._calls, extra=extra, raw=mc.chal_raw, restarts=mc.opt_restarts, maxiter=mc.opt_maxiter)
        self.rec_prev = xhat
        loc = self._local(xhat, mc.n_local)
        # optimistic challengers: half of the starts are the best pool / old points by ucb (global), half the best local ones
        ucb = self.ucb_fn(xhat, comp)
        with torch.no_grad():
            far_e, far_l = (extra - xhat).abs().amax(-1) > MIN_PAIR_DIST, (loc - xhat).abs().amax(-1) > MIN_PAIR_DIST
            E_, L_ = extra[far_e], loc[far_l]
            kg = min(mc.n_chal - mc.n_chal // 2, len(E_))
            kl = min(mc.n_chal // 2, len(L_))
            st = [E_[ucb(E_).topk(kg).indices]] if kg else []
            if kl:
                st.append(L_[ucb(L_).topk(kl).indices])
        chal = local_maxima(ucb, torch.cat(st), maxiter=60) if st else torch.empty(0, self.D, dtype=torch.double)
        self.chal_prev = chal
        return torch.cat([xhat.unsqueeze(0), chal, loc, C])

    # ----------------------------------------------------------------- one round
    def plan3(self) -> dict:
        mc, types = self.mcfg, self.spec["types"]
        can_O = "O" in types and self.n["O"] < self.o_cap
        fixed = mc.n_O_fixed is not None
        stage1 = "O" in types and not self.g_resolved and (self.n["O"] < mc.n_O_fixed if fixed else can_O)
        with self.timer("acq"):
            self.search_comp = "y" if stage1 else None
            C = self.candidates()
            P = self.posterior(C)
            far = torch.cdist(C, C) >= MIN_PAIR_DIST
            uh2 = P["uh2"]
            plan = {"C": C, "P": P, "n_cand": len(C), "stage": 1 if stage1 else 2, "u": {"S": 0.0, "O": 0.0, "D": 0.0}}
            if stage1:
                vg = pair_var(P["cov_g"])
                mask, ihat, _ = plausible_set(P["mu_g"], vg, uh2, mc.beta, dup=~far)
                far_y = torch.cdist(P["Yhat"], P["Yhat"]) >= MIN_PAIR_DIST
                io, jo, vmax = max_var_pair(vg, mask, allowed=far_y)
                u_O = math.sqrt(max(vmax, 0.0))
                plan["u"]["O"] = u_O
                if vmax > 0 and (fixed or u_O > mc.tau_O):
                    plan.update(act="O", O=(io, jo), n_plausible=int(mask.sum()))
                else:  # the measured part is resolved among its plausible optimisers: stage 2 from now on
                    self.g_resolved = True
                    stage1 = False
            if not stage1:
                if plan["stage"] == 1:  # stage 1 just ended in this round: search again on the whole utility
                    self.search_comp = None
                    C = self.candidates()
                    P = self.posterior(C)
                    far = torch.cdist(C, C) >= MIN_PAIR_DIST
                    uh2 = P["uh2"]
                    plan.update(C=C, P=P, n_cand=len(C), stage=2)
                vt = pair_var(P["cov"])
                mask, ihat, _ = plausible_set(P["mu"], vt, uh2, mc.beta, dup=~far)
                i, j, vmax = max_var_pair(vt, mask, allowed=far)
                plan.update(act="D", D=(i, j), n_plausible=int(mask.sum()))
                plan["u"]["D"] = math.sqrt(max(vmax, 0.0))
                if P["cov_g"] is not None:
                    sg = float(pair_var(P["cov_g"])[i, j].sqrt())
                    sa = float(pair_var(P["cov_a"])[i, j].sqrt())
                    plan["u"].update(O=sg, A=sa)
                    # confound check: the measured part of this comparison is less certain than the unmeasured part and
                    # than one noise scale -> ask about the two predicted outcome profiles instead (not confounded by a)
                    if can_O and not fixed and sg > max(mc.tau_O, sa) and float((P["Yhat"][i] - P["Yhat"][j]).norm()) >= MIN_PAIR_DIST:
                        plan.update(act="O", O=(i, j))
            if self.spec["sim"]:
                um = torch.where(mask, uh2, torch.full_like(uh2, -1.0))
                plan["S"] = int(um.argmax())
                plan["u"]["S"] = float(um.max().clamp_min(0).sqrt())
        return plan

    def checkpoint(self) -> None:
        self.search_comp = None
        super().checkpoint()

    # ---------------------------------------------------------------------- run
    def run(self) -> dict:
        mc = self.mcfg
        if mc.act3 == "reduction":  # ablation: v2's cost-aware three-action loop on the v3 candidate set
            return super().run()
        seed_everything(self.seed)
        LP.FIT_STATUS.clear()
        M.FIT_FAILURES.clear()
        M.FIT_FAILURES["count"] = 0
        sim_cap = 0
        if mc.exact_h:
            self.spec = {**self.spec, "sim": False}
        if self.spec["sim"]:
            n0 = mc.n_init_sim if mc.n_init_sim is not None else 2 * (self.D + 1)
            self._add_sims(sobol(n0, self.D, self.seed), "sobol_init")
            sim_cap = n0 + self.budget // mc.sim_every
        self.o_cap = int(mc.max_frac_O * self.budget) if mc.n_O_fixed is None else mc.n_O_fixed
        self.build()
        actions = []
        while self.n["O"] + self.n["D"] < self.budget:
            t = self.n["O"] + self.n["D"]
            plan = self.plan3()
            act, u = plan["act"], plan["u"]
            self.rounds.append({"n_human": t, "action": act, "stage": plan["stage"], "u_S": u["S"], "u_O": u["O"], "u_D": u["D"], "u_A": u.get("A"),
                                "n_plausible": plan["n_plausible"], "n_cand": plan["n_cand"]})
            t += 1
            if self.spec["sim"] and mc.sim3 == "paced" and t % mc.sim_every == 0 and self.n["S"] < sim_cap and u["S"] > 0:
                x = plan["C"][plan["S"]]
                if len(self.Xs) == 0 or float((self.Xs - x).abs().amax(-1).min()) >= MIN_PAIR_DIST:
                    self._add_sims(x.unsqueeze(0), "v3_paced")  # the duel below rebuilds the model under the new outcome model
                    actions.append("S")
            actions.append(act)
            self.do_outcome(plan) if act == "O" else self.do_design(plan)
            if t % mc.checkpoint_every == 0 or t == self.budget:
                self.checkpoint()
        return self._result(actions)


def run_v3(kind: str, problem_cfg, method_cfg, budget: int, seed: int, **overrides) -> dict:
    from dataclasses import replace

    if isinstance(problem_cfg, dict):
        problem_cfg = TaskConfig(**problem_cfg)
    if isinstance(method_cfg, dict):
        method_cfg = MethodConfig(**method_cfg)
    return V3Engine(kind, problem_cfg, replace(method_cfg, **overrides), budget, seed).run()
