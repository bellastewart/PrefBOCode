"""Why does the finite picker stop above the candidate floor on FRONT candidate sets (x2: seeds 2, 3)?
Replays the coded picker on the saved stage-1 front of the development task and prints, every 10 duels: size of the
plausible set, regret of the recommendation, whether the best candidate is still in the plausible set, its posterior
mean deficit to the incumbent in units of the posterior sd of the difference, the fitted lengthscales; and the same
run with beta = 2 and with the 'opt' pair rule."""
import sys, numpy as np
from common import *
from botorch.utils.multi_objective.pareto import is_non_dominated
from pmpbo.methods import baselines as B
from pmpbo.methods.v2 import pair_var, plausible_set, MIN_PAIR_DIST
from pmpbo.human import Human
from pmpbo.scoring import Scorer
task = Task(DEV); S = Scorer(task); s = task.s
class Opt(B.FinitePicker):
    def next_pair(self):
        F = self.F
        with torch.no_grad(): mu, cov = self.pm.mean(F), self.pm.cov(F)
        vt = pair_var(cov); far = torch.cdist(F, F) >= MIN_PAIR_DIST
        mask, ihat, it = plausible_set(mu, vt, torch.zeros(len(F), dtype=torch.double), self.beta, dup=~far)
        self.last = {"n_plausible": int(mask.sum())}; return (it, ihat)
for seed in map(int, sys.argv[1:]):
    st = torch.load(os.path.join(HERE, f"x2_stage1_s{seed}.pt")); F = st["Xs"][is_non_dominated(st["Ys"])]
    U = task.U(F) / s; ib = int(U.argmax())
    print(f"seed {seed}: {len(F)} front designs; U gaps to best (s), sorted: {[round(float(v), 2) for v in (U.max() - U).sort().values[:8]]}")
    for label, cls, beta in (("coded mv beta=1", B.FinitePicker, 1.0), ("mv beta=2", B.FinitePicker, 2.0), ("opt beta=1", Opt, 1.0)):
        torch.manual_seed(seed); h = Human(task, seed); pk = cls(4, beta=beta); pk.set_candidates(F); rows = []
        for t in range(1, 101):
            i, j = pk.next_pair(); a = h.compare_designs(F[i], F[j])
            pk.add(F[i], F[j]) if a["label"] == 1 else pk.add(F[j], F[i])
            if t % 10 == 0:
                with torch.no_grad(): mu, cov = pk.pm.mean(F), pk.pm.cov(F)
                vt = pair_var(cov); k = int(mu.argmax())
                z = float((mu[k] - mu[ib]) / vt[k, ib].clamp_min(1e-12).sqrt()) if k != ib else 0.0
                rows.append((t, pk.last.get("n_plausible"), round(float(U[ib] - U[k]), 2), round(z, 2), [round(v, 2) for v in pk.pm.theta.exp().tolist()[1:]]))
        print(" ", label); [print("    t=%d n_plaus=%s gap=%.2f z(best excluded by)=%.2f ls=%s" % r) for r in rows]
