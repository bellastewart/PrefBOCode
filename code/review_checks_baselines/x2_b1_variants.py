"""B1 on the development task: the coded baseline against stronger variants of the SAME workflow, same stage-1
simulations, same simulated engineer (Human(task, seed)), same duel GP, beta = 1, budget 100.
  front        coded mobo_then_pick: finite pick among the non-dominated simulated designs
  allsim       finite pick among ALL simulated designs of stage 1 (the engineer is shown everything that was simulated)
  seeded_pbo   pbo_v2_beta1 whose candidate set additionally holds the stage-1 designs at every round
               ("MOBO designs + free refinement"): continuous recommendation, no outcome information in the model
  pick_refine  first 30 comparisons: finite pick among the front (recommendation = a front design); remaining 70:
               the same duel GP continues with the v2 candidate sets around the incumbent (pick, then refine locally)
  pbo          plain pbo_v2_beta1 (reference);   ours = ours_v2_beta1 (reference)
usage: x2_b1_variants.py seed [seed ...]"""
import sys, json, time, numpy as np
from dataclasses import replace
from common import *
from botorch.utils.multi_objective.pareto import is_non_dominated
from pmpbo.methods import baselines as B, run
from pmpbo.methods.v2 import V2Engine
from pmpbo.human import Human
from pmpbo.problems import sobol
from pmpbo.scoring import Scorer

task = Task(DEV); S = Scorer(task); s = task.s

def stage1(seed):
    f = os.path.join(HERE, f"x2_stage1_s{seed}.pt")
    if os.path.exists(f):
        return torch.load(f)
    r = B.ThenPick("mobo", False, "upfront", DEV, mcfg("stage1"), 100, seed)
    r.start(); r.add_sims(sobol(r.n0, r.D, seed), "sobol_init")
    while r.n["S"] < r.total:
        r._sim_round()
    d = {"Xs": r.Xs, "Ys": r.Ys, "acq_failures": r.settings.get("acq_failures", 0)}
    torch.save(d, f); return d

def finite(F, seed):
    torch.manual_seed(seed); h = Human(task, seed); pk = B.FinitePicker(4); pk.set_candidates(F); out = []
    for t in range(1, 101):
        i, j = pk.next_pair(); a = h.compare_designs(F[i], F[j])
        pk.add(F[i], F[j]) if a["label"] == 1 else pk.add(F[j], F[i])
        if t % 10 == 0: out.append(S.regret(pk.recommend()) / s)
    return out

class Seeded(V2Engine):
    """pbo_v2 with standing extra candidates X0; for the first n_pick duels the candidate set is F only."""
    def __init__(self, X0, F, n_pick, seed):
        super().__init__("pbo_v2", DEV, replace(mcfg("seeded"), schedule="adaptive", beta=1.0), 100, seed)
        self.Xs, self.F, self.n_pick = X0.clone(), F, n_pick   # spec['sim'] is False: no simulation is run, no outcome model exists
    def candidates(self):
        if self.n["D"] < self.n_pick:
            self._calls += 1
            return self.F
        return super().candidates()
    def checkpoint(self):
        if self.n["D"] <= self.n_pick and self.n_pick:
            with torch.no_grad(): x = self.F[int(self.pm.mean(self.F).argmax())]
            self.checkpoints.append({"regret": S.regret(x)}); return
        super().checkpoint()

for seed in map(int, sys.argv[1:]):
    t0 = time.time(); st = stage1(seed); Xs, Ys = st["Xs"], st["Ys"]; F = Xs[is_non_dominated(Ys)]
    fl = lambda X: float(S.u_opt - task.U(X).max()) / s
    out = {"seed": seed, "n_front": len(F), "floor_front": fl(F), "floor_allsim": fl(Xs), "acq_failures": st["acq_failures"], "t_stage1": time.time() - t0}
    out["front"] = finite(F, seed); out["allsim"] = finite(Xs, seed)
    out["seeded_pbo"] = [c["regret"] / s for c in Seeded(Xs, F, 0, seed).run()["checkpoints"]]
    out["pick_refine"] = [c["regret"] / s for c in Seeded(Xs[:0], F, 30, seed).run()["checkpoints"]]
    for m in ("pbo_v2_beta1", "ours_v2_beta1"):
        L = run(m, DEV, mcfg(m), 100, seed); out[m] = [c["regret"] / s for c in L["checkpoints"]]; out[m + "_counts"] = L["counts"]
    out["wall"] = time.time() - t0
    print(json.dumps({k: ([round(v, 2) for v in x] if isinstance(x, list) else x) for k, x in out.items()}), flush=True)
    json.dump(out, open(os.path.join(HERE, f"x2_b1_s{seed}.json"), "w"))
