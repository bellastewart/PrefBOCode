"""Variant of the frozen `bope_then_refine_knownS` on lifted RE37 (DEVELOPMENT task): identical except for the SCHEDULE of
simulations. 'paced': no hand-over block; after BOPE's stage (2(d+1) Sobol + one simulation per two outcome duels, as frozen),
one simulation per two design duels at the plausible-optimal design whose modelled utility is most uncertain because of the
outcome model (the rule of ours_v3: argmax of the simulation-induced variance inside the plausible set), same cap N_def.
usage: v1_paced.py d seed [seed ...]"""
import sys, json, time
from dataclasses import replace
from common import *
from pmpbo import models as M
from pmpbo.methods import baselines3 as B3
from pmpbo.methods.core import Engine
from pmpbo.problems import sobol
from pmpbo.methods.baselines import n_sims_default

class Paced(B3.PBopeRefine):
    def run(self):
        mc, budget, seed = self.mcfg, self.budget, self.seed
        eng = Engine("bope", self.task.cfg, mc, budget, seed); self._reset()
        n0 = 2 * (self.D + 1); eng._add_sims(sobol(n0, self.D, seed), "sobol_init"); eng.build_h()
        n_O = max(1, int(round(self.frac_outcome * budget))); actions = ["S"] * n0
        for t in range(1, n_O + 1):
            eng.outcome_comparison(); actions.append("O")
            if t % mc.sim_every == 0: eng.simulate_step(); actions.append("S")
            if t % mc.checkpoint_every == 0: eng.checkpoint()
        gm = eng.gm
        self.human, self.Xs, self.Ys, self.hm = eng.human, eng.Xs, eng.Ys, eng.hm
        self.queries, self.checkpoints = eng.queries, eng.checkpoints
        self.n["S"], self.n["O"] = eng.n["S"], eng.n["O"]
        self.p = lambda Y: M.pairwise_mean(gm, Y)
        self._set_prior(); self.build()
        self.cap = n0 + budget // mc.sim_every
        full, self.budget = self.budget, self.budget - n_O
        try: self._phase2(actions)
        finally: self.budget = full
        return self._log(actions, n0, frac_outcome=self.frac_outcome, n_outcome=n_O)
    def _phase2(self, actions):
        mc = self.mcfg
        while self.n["D"] < self.budget:
            t = self.n["D"]; plan = self.plan(); u = plan["u"]
            self.rounds.append({"n_human": self.n["O"] + t, "action": "D", "u_S": u.get("S", 0.0), "u_O": 0.0, "u_D": u["D"], "n_plausible": plan["n_plausible"], "n_cand": plan["n_cand"]})
            if (t + 1) % mc.sim_every == 0 and self.n["S"] < self.cap:
                P = plan["P"]; uh2 = P["uh2"]
                from pmpbo.methods.v2 import pair_var, plausible_set, MIN_PAIR_DIST
                C = plan["C"]; far = torch.cdist(C, C) >= MIN_PAIR_DIST
                mask, _, _ = plausible_set(P["mu"], pair_var(P["cov"]), uh2, mc.beta, dup=~far)
                i = int(torch.where(mask, uh2, torch.full_like(uh2, -1.0)).argmax())
                x = C[i]
                if float((self.Xs - x).abs().amax(-1).min()) >= MIN_PAIR_DIST:
                    self._add_sims(x.unsqueeze(0), "paced"); actions.append("S")
            self.do_design(plan); actions.append("D"); self.checkpoint()

d = int(sys.argv[1])
cfg = TaskConfig(problem="RE37", g="chebyshev", a="bump", a_coords=(0, 1, 2), lam=3.12 if d == 50 else 3.14, lift_d=d, target_err=0.3)
for seed in map(int, sys.argv[2:]):
    t0 = time.time()
    mc = replace(mcfg("bope_then_refine_knownS_paced"), beta=1.0, select="mv", schedule="two_phase", frac_outcome=0.2, ka_known_S=True)
    L = Paced(cfg, mc, 100, seed).run(); s = L["noise_scale_s"]; c = L["checkpoints"]
    out = dict(d=d, seed=seed, regret=[round(x["regret"] / s, 2) for x in c], split=(round(c[-1]["regret_gh"] / s, 2), round(c[-1]["regret_a"] / s, 2)), counts=L["counts"],
               schedule=L["schedule"], scale=L["baseline_settings"]["proxy_scale_final"], wall=round(time.time() - t0))
    print(json.dumps(out), flush=True); open(os.path.join(HERE, "v1_paced.jsonl"), "a").write(json.dumps(out) + "\n")
