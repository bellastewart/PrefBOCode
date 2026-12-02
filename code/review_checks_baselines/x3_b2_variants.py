"""B2 on the development task: identical BOPE stage 1 (50 outcome comparisons, the code of run_bope_then_pick), then
several stage-2 candidate rules evaluated from the SAME stage-1 state and the same engineer state (deep copy of the
human's generator), 50 design comparisons each, same FinitePicker:
  top10_s0.1   the coded rule (k = 10, sup-norm separation 0.1)
  top30_s0.1, top10_s0.2, top30_s0.2   other k / separation
  ts10, ts30   k distinct maximisers of joint posterior SAMPLES of g_hat over h_hat(pool subset) (diverse plausible optima)
  refine       stage 2 = free preference refinement: the pbo_v2 rule (duel GP, zero prior mean, beta = 1) with the coded
               top-10 as standing candidates and the BOPE recommendation as the starting incumbent; continuous recommendation
usage: x3_b2_variants.py seed [seed ...]"""
import sys, json, time, copy, numpy as np
from dataclasses import replace
from common import *
from pmpbo import laplace as LP, models as M
from pmpbo.methods import baselines as B
from pmpbo.methods.core import Engine, maximize_fn
from pmpbo.methods.v2 import V2Engine
from pmpbo.problems import sobol
from pmpbo.scoring import Scorer
from pmpbo.util import seed_everything

task = Task(DEV); S = Scorer(task); s = task.s

def stage1(seed, budget=100, n_O=50):
    mc = replace(mcfg("bope_then_pick"), beta=1.0, frac_outcome=0.5)
    eng = Engine("bope", DEV, mc, budget, seed); seed_everything(seed)
    D = eng.D; n0 = 2 * (D + 1)
    eng._add_sims(sobol(n0, D, seed), "sobol_init"); eng.build_h()
    for t in range(1, n_O + 1):
        eng.outcome_comparison()
        if t % mc.sim_every == 0: eng.simulate_step()
        if t % mc.checkpoint_every == 0: eng.checkpoint()
    for _ in range(budget // mc.sim_every - n_O // mc.sim_every): eng.simulate_step()
    fn = eng.utility_fn(); eng._opt_calls += 1
    extra = [eng.Xs] + ([eng.rec_prev.unsqueeze(0)] if eng.rec_prev is not None else [])
    xhat = maximize_fn(fn, D, seed=seed * 1000 + eng._opt_calls, extra=torch.cat(extra), raw=mc.rec_raw, restarts=mc.rec_restarts)
    gl = sobol(8192, D, seed * 7919 + 1); loc = (xhat + 0.5 * (sobol(8192, D, seed * 7919 + 2) - 0.5)).clamp(0, 1)
    pool = torch.cat([xhat[None], gl, loc, eng.Xs])
    with torch.no_grad(): score = torch.nan_to_num(torch.cat([fn(c) for c in pool.split(2048)]), nan=-float("inf"))
    return eng, xhat, pool, score

def pick(F, human, seed, n=50):
    torch.manual_seed(seed); pk = B.FinitePicker(F.shape[1]); pk.set_candidates(F); out = []
    for t in range(1, n + 1):
        pr = pk.next_pair()
        i, j = pr; a = human.compare_designs(F[i], F[j])
        pk.add(F[i], F[j]) if a["label"] == 1 else pk.add(F[j], F[i])
        if t % 10 == 0: out.append(S.regret(pk.recommend()) / s)
    return out

def ts_candidates(eng, pool, score, k, seed):
    g = torch.Generator().manual_seed(seed + 99)
    top = score.topk(1500).indices; rnd = torch.randperm(len(pool), generator=g)[:1500]
    idx = torch.unique(torch.cat([top, rnd])); Xp = pool[idx]
    with torch.no_grad():
        Y = M.h_mean(eng.hm, Xp); post = eng.gm.posterior(Y)
        torch.manual_seed(seed + 7); smp = post.rsample(torch.Size([20 * k])).squeeze(-1)
    out = [0]  # keep the BOPE recommendation as candidate 1 (as the coded rule does)
    for a in smp.argmax(-1).tolist():
        j = int(idx[a])
        if all(float((pool[j] - pool[o]).abs().max()) > 1e-3 for o in out): out.append(j)
        if len(out) == k: break
    return pool[out]

class Refine(V2Engine):
    def __init__(self, F, xhat, human, seed, n):
        super().__init__("pbo_v2", DEV, replace(mcfg("refine"), schedule="adaptive", beta=1.0), n, seed)
        self.Xs, self.human, self.rec_prev = F.clone(), human, xhat.clone()

for seed in map(int, sys.argv[1:]):
    t0 = time.time(); eng, xhat, pool, score = stage1(seed)
    fl = lambda X: float(S.u_opt - task.U(X).max()) / s
    out = {"seed": seed, "t_stage1": round(time.time() - t0), "bope_stage1_regret": [round(c["regret"] / s, 2) for c in eng.checkpoints], "bope_rec_regret": round(S.regret(xhat) / s, 2)}
    cands = {f"top{k}_s{sep}": pool[B.greedy_topk(score, pool, k, sep)] for k, sep in ((10, 0.1), (30, 0.1), (10, 0.2), (30, 0.2))}
    cands["ts10"] = ts_candidates(eng, pool, score, 10, seed); cands["ts30"] = ts_candidates(eng, pool, score, 30, seed)
    for name, F in cands.items():
        out[name] = {"n": len(F), "floor": round(fl(F), 2), "R60..100": [round(v, 2) for v in pick(F, copy.deepcopy(eng.human), seed)]}
    L = Refine(cands["top10_s0.1"], xhat, copy.deepcopy(eng.human), seed, 50).run()
    out["refine"] = {"R60..100": [round(c["regret"] / s, 2) for c in L["checkpoints"]]}
    out["wall"] = round(time.time() - t0)
    print(json.dumps(out), flush=True); json.dump(out, open(os.path.join(HERE, f"x3_b2_s{seed}.json"), "w"))
