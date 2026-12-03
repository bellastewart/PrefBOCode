"""Control ``bope_then_pick`` (notes/26): the obvious simple alternative to the v3 method.

Phase 1 (first half of the human budget): unchanged BoTorch BOPE (outcome duels by EUBO, simulations by qLogNEI).
Phase 2 (second half): design duels among BOPE's K = 16 top candidates — its recommendation (continuous maximiser of
g_hat(h_hat(x))) and the simulated designs with the highest posterior-mean g_hat at their simulated outcomes — with the
v2 duel model on designs (plain kernel) restricted to those K designs and the paper's pair rule (largest posterior
variance of the difference inside the plausible set, beta = 1). Recommendation in phase 2: the candidate with the highest
value of  g_hat(h_hat(x)) + [posterior mean of the design-duel model with prior mean g_hat(h_hat(x))], i.e. the K-armed
version of "learn a as a correction to BOPE". No continuous search in phase 2, no model of a outside the K candidates.
"""
from __future__ import annotations

import torch

from .. import laplace as LP
from .. import models as M
from ..problems import sobol
from ..task import TaskConfig
from ..util import audit_fields, library_versions, seed_everything
from .core import Engine, MethodConfig
from .v2 import MIN_PAIR_DIST, max_var_pair, pair_var, plausible_set

K_TOP, SHARE, BETA = 16, 0.5, 1.0


class BopeThenPick(Engine):
    def _cp(self, x):
        cp = {"n_human": self.n["O"] + self.n["D"], "N_S": self.n["S"], "N_O": self.n["O"], "N_D": self.n["D"], "x_rec": x.tolist(),
              "U_rec": self.scorer.utility(x), "regret": self.scorer.regret(x), "wall_s": round(self.timer.total(), 3), **self.scorer.parts(x)}
        self.checkpoints.append(cp)

    def run(self) -> dict:
        seed_everything(self.seed)
        M.FIT_FAILURES.clear()
        M.FIT_FAILURES["count"] = 0
        LP.FIT_STATUS.clear()
        mc = self.mcfg
        n0 = mc.n_init_sim if mc.n_init_sim is not None else 2 * (self.D + 1)
        self._add_sims(sobol(n0, self.D, self.seed), "sobol_init")
        self.build_h()
        n_O = int(SHARE * self.budget)
        for t in range(1, n_O + 1):
            self.outcome_comparison()
            if t % mc.sim_every == 0:
                self.simulate_step()
            if t % mc.checkpoint_every == 0:
                self.checkpoint()
        if not self.checkpoints or self.checkpoints[-1]["n_human"] != n_O:
            self.checkpoint()
            self.checkpoints[-1]["extra_checkpoint"] = True
        # ---- phase 2: K candidates, design duels among them
        gh = self.utility_fn()
        with torch.no_grad():
            order = M.pairwise_mean(self.gm, self.Ys).argsort(descending=True)
            cand = [self.rec_prev]
            for i in order.tolist():
                if len(cand) >= K_TOP:
                    break
                if min(float((self.Xs[i] - c).abs().max()) for c in cand) >= MIN_PAIR_DIST:
                    cand.append(self.Xs[i])
            C = torch.stack(cand)
            off = gh(C)
        Xw, Xl = torch.empty(0, self.D, dtype=torch.double), torch.empty(0, self.D, dtype=torch.double)
        prior = lambda X: gh(X)  # noqa: E731
        pm = LP.PairModel(LP.Kern("plain", dim=self.D), Xw, Xl, prior_mean=prior)
        for t in range(n_O + 1, self.budget + 1):
            with self.timer("acq"), torch.no_grad():
                mu, vt = pm.mean(C), pair_var(pm.cov(C))
                mask, _, _ = plausible_set(mu, vt, torch.zeros(len(C), dtype=torch.double), BETA)
                i, j, _ = max_var_pair(vt, mask)
            ans = self.human.compare_designs(C[i], C[j])
            w, l = (C[i], C[j]) if ans["label"] == 1 else (C[j], C[i])
            Xw, Xl = torch.cat([Xw, w[None]]), torch.cat([Xl, l[None]])
            self.n["D"] += 1
            self.queries.append({"type": "D", "x1": C[i].tolist(), "x2": C[j].tolist(), "label": ans["label"], "tie": ans["tie"], "how": "pick_mv"})
            with self.timer("fit"):
                pm = LP.PairModel(LP.Kern("plain", dim=self.D), Xw, Xl, theta=pm.theta, prior_mean=prior)
                pm.fit()
            if t % mc.checkpoint_every == 0 or t == self.budget:
                with torch.no_grad():
                    self._cp(C[int(pm.mean(C).argmax())])
        return {
            "task": self.task.cfg.to_dict(), "task_key": self.task.cfg.key(), "method": mc.to_dict(), "kind": "bope_then_pick",
            "budget": self.budget, "seed": self.seed, "schedule": "O" * n_O + "D" * (self.budget - n_O),
            "u_opt": self.scorer.u_opt, "noise_scale_s": self.task.s, "std_g": self.task.std_g, "c_a": self.task.c_a,
            "counts": {"N_S": self.n["S"], "N_O": self.n["O"], "N_D": self.n["D"]},
            "final": {k: self.checkpoints[-1][k] for k in ("x_rec", "U_rec", "regret", "regret_gh", "regret_a")},
            "checkpoints": self.checkpoints, "queries": self.queries, "n_candidates": len(C),
            "timing": self.timer.summary(), "fit_failures": M.FIT_FAILURES["count"], "fit_status": {**dict(M.FIT_FAILURES), **LP.FIT_STATUS},
            "versions": library_versions(), "refs": self.scorer.refs, "engine": "bope_then_pick", **audit_fields(self.task, self.scorer),
        }


def run(problem_cfg, method_cfg, budget: int, seed: int) -> dict:
    if isinstance(problem_cfg, dict):
        problem_cfg = TaskConfig(**problem_cfg)
    if isinstance(method_cfg, dict):
        method_cfg = MethodConfig(**method_cfg)
    return BopeThenPick("bope", problem_cfg, method_cfg, budget, seed).run()
