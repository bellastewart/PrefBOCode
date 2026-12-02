"""Efficiency of the finite-set comparison rule (FinitePicker) on the development task.
Candidate sets = the N Sobol designs random_then_pick would use (sobol(N, 4, seed)). Rules:
  mv        the coded rule (max-variance pair inside the plausible set, beta = 1)
  opt       same GP, pair = optimistic challenger against the current best (the fallback pair of the coded rule)
  knockout  model-free single-elimination tournament with repeated matches (arms treated as unrelated), 95-100 duels
Metric: regret of the recommendation minus the candidate floor, in s, at comparisons 10..100; share of seeds where the
recommendation IS the best candidate; first checkpoint from which the gap stays < 1 s."""
import sys, json, math, numpy as np
from common import *
from pmpbo.methods import baselines as B
from pmpbo.methods.v2 import pair_var, plausible_set, MIN_PAIR_DIST
from pmpbo.human import Human
from pmpbo.problems import sobol
from pmpbo.scoring import Scorer

task = Task(DEV); S = Scorer(task); s = task.s

class OptPicker(B.FinitePicker):
    def next_pair(self):
        F = self.F
        with torch.no_grad():
            mu, cov = self.pm.mean(F), self.pm.cov(F)
        vt = pair_var(cov); far = torch.cdist(F, F) >= MIN_PAIR_DIST
        mask, ihat, it = plausible_set(mu, vt, torch.zeros(len(F), dtype=torch.double), self.beta, dup=~far)
        self.last = {}
        return (it, ihat)

def run_gp(cls, F, seed, budget=100):
    torch.manual_seed(seed); h = Human(task, seed); pk = cls(F.shape[1]); pk.set_candidates(F)
    U = task.U(F); out = []
    for t in range(1, budget + 1):
        i, j = pk.next_pair(); a = h.compare_designs(F[i], F[j])
        pk.add(F[i], F[j]) if a["label"] == 1 else pk.add(F[j], F[i])
        if t % 10 == 0:
            with torch.no_grad(): k = int(pk.pm.mean(F).argmax())
            out.append(float(U.max() - U[k]) / s)
    return out

def run_knockout(F, seed):
    h = Human(task, seed); rng = np.random.default_rng(seed); U = task.U(F)
    alive = list(rng.permutation(len(F))); used = 0
    reps = {60: 1, 30: 1, 15: 3, 8: 3, 4: 5, 2: 7}
    while len(alive) > 1:
        r = reps.get(len(alive), 1); nxt = []
        if len(alive) % 2: nxt.append(alive.pop())
        for a_, b_ in zip(alive[::2], alive[1::2]):
            w = sum(h.compare_designs(F[a_], F[b_])["label"] for _ in range(r)); used += r
            nxt.append(a_ if w * 2 > r else b_)
        alive = nxt
    return float(U.max() - U[alive[0]]) / s, used

res = {}
for N, seeds, rules in ((60, range(10), ("mv", "opt", "knockout")), (240, range(5), ("mv",))):
    for rule in rules:
        rows = []
        for seed in seeds:
            F = sobol(N, 4, seed)
            if rule == "knockout":
                g, used = run_knockout(F, seed); rows.append([float("nan")] * 9 + [g])
            else:
                rows.append(run_gp(B.FinitePicker if rule == "mv" else OptPicker, F, seed))
            print(N, rule, seed, [round(v, 2) for v in rows[-1]], flush=True)
        A = np.array(rows); res[f"{N}_{rule}"] = rows
        print(f"== N={N} {rule}: mean gap/s at 10..100:", np.round(A.mean(0), 2).tolist(), "| share rec==best:", np.round((A < 1e-9).mean(0), 2).tolist(),
              "| share gap<1s:", np.round((A < 1).mean(0), 2).tolist(), flush=True)
json.dump(res, open(os.path.join(HERE, "x1_picker.json"), "w"))
