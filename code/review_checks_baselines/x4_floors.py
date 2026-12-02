"""Independent recomputation of reference floors of notes/21 section 6 from the HIDDEN functions only (no method run).
usage: x4_floors.py task_index [task_index ...]   (1-based index into suite/frozen_breadth.json)
  R1     best of the N Sobol designs sobol(N, d, seed), seeds 0-19 (N_def, N_gen)
  r2     top-k by true g(h) from the pool B2 builds (reference_refine.py recipe), k in {10, 30, 60}, sep in {0.1, 0.2};
         plus "near-optimal set": best U among pool designs whose g(h) is within Delta s of the best (Delta = 1, 2, 3)
  r1     my own non-dominated set: Sobol 2^16 + x*, then ROUNDS rounds of local densification (children around every
         non-dominated design and extra children around the 100 non-dominated designs with the highest U), re-filtered each
         round. Reported per round: best-U regret on the non-dominated set (a point stays only while no evaluated design
         dominates it, so the value rises towards the true-front floor as the set thins).
  near   near-front floors: best U among evaluated designs dominated by at most eps (normalised outcome units) by the
         final non-dominated set, eps in {0, .005, .01, .02, .05}; and the depth of x* itself."""
import sys, json, numpy as np
from dataclasses import replace
from common import *
from botorch.utils.multi_objective.pareto import is_non_dominated
from pmpbo.problems import sobol
from pmpbo.scoring import get_optimum

T = json.load(open("/global/u2/i/istewart/prefBO/suite/frozen_breadth.json"))["tasks"]
REF = {r["short"]: r for r in json.load(open("/global/u2/i/istewart/prefBO/baselines/reference_numbers.json"))}
ROUNDS = 8

def greedy_topk(score, X, k, sep):
    order = score.argsort(descending=True); alive = torch.ones(len(X), dtype=torch.bool); out = []
    for i in order.tolist():
        if not alive[i]: continue
        out.append(i)
        if len(out) == k: break
        alive &= (X - X[i]).abs().max(-1).values >= sep
    return out

def nd2(H):
    """exact non-dominated mask for two outcomes (larger is better): sweep in decreasing y1, keep strict improvements of y2"""
    o = np.lexsort((-H[:, 1].numpy(), -H[:, 0].numpy())); out = torch.zeros(len(H), dtype=torch.bool); best = -float('inf')
    y2 = H[:, 1].numpy()
    for i in o:
        if y2[i] > best: out[i] = True; best = y2[i]
    return out

def fast_nd(H):
    if H.shape[-1] == 2: return nd2(H)
    """non-dominated mask; prefilter against the non-dominated subset of the 3000 points with the largest outcome sum"""
    top = H.sum(-1).topk(min(3000, len(H))).indices
    seed = H[top][is_non_dominated(H[top])]
    alive = torch.ones(len(H), dtype=torch.bool)
    for a in range(0, len(H), 2048):
        P = H[a:a + 2048]
        alive[a:a + 2048] = ~((seed[None] >= P[:, None]).all(-1) & (seed[None] > P[:, None]).any(-1)).any(-1)
    ii = alive.nonzero().squeeze(-1)
    out = torch.zeros(len(H), dtype=torch.bool); out[ii[is_non_dominated(H[ii])]] = True
    return out

def ev(task, X):
    with torch.no_grad():
        return torch.cat([task.h(c) for c in X.split(16384)]), torch.cat([task.U(c) for c in X.split(16384)])

for ti in map(int, sys.argv[1:]):
    t = T[ti - 1]; ref = REF[t["short"]]
    cfg = TaskConfig(problem=t["problem"], g=t["g"], a=t["a"], a_coords=tuple(t["a_coords"] or (0, 1)), lam=t["lam"])
    task = Task(cfg); assert cfg.key() == t["key"]
    D, s = task.D, task.s; opt = get_optimum(task); u_opt = opt["u_opt"]
    x_opt = torch.tensor(opt["x_opt_native"], dtype=torch.double)
    x_g = torch.tensor(get_optimum(Task(replace(cfg, lam=0.0)))["x_opt_native"], dtype=torch.double)
    reg = lambda U: (u_opt - float(U)) / s
    out = {"task": ti, "short": t["short"], "d": D, "m": task.m}
    # ---- R1
    for tag, N in (("def", 2 * (D + 1) + 50), ("gen", 4 * (2 * (D + 1) + 50))):
        v = [reg(task.U(sobol(N, D, seed)).max()) for seed in range(20)]
        out[f"R1_{tag}"] = (round(float(np.mean(v)), 2), round(float(np.max(v)), 2)); out[f"R1_{tag}_note21"] = (round(ref[f"R1_{tag}_mean"], 2), round(ref[f"R1_{tag}_max"], 2))
    # ---- r2
    pool = torch.cat([x_g[None], sobol(8192, D, 7919 + 1), (x_g + 0.5 * (sobol(8192, D, 7919 + 2) - 0.5)).clamp(0, 1)])
    H, U = ev(task, pool); G = task.g(H)
    for sep in (0.1, 0.2):
        idx = greedy_topk(G, pool, 60, sep)
        out[f"r2_sep{sep}_k10/30/60"] = [round(reg(U[idx[:k]].max()), 2) for k in (10, 30, 60)]
        out[f"r2_gloss_sep{sep}_k10/30/60"] = [round(float(G[idx[0]] - G[idx[min(k, len(idx)) - 1]]) / s, 2) for k in (10, 30, 60)]
    out["r2_k10_sep0.1_note21"] = round(ref["r2_k10_sep0.1"], 2)
    out["r2_nearopt_Delta1/2/3/5"] = [round(reg(U[G >= G.max() - dl * s].max()), 2) for dl in (1, 2, 3, 5)]
    # ---- r1: own non-dominated set with local densification
    g = torch.Generator().manual_seed(12345 + ti)
    X = torch.cat([sobol(2**16, D, 4242), x_opt[None]]); H, U = ev(task, X)
    trace = []
    for r in range(ROUNDS + 1):
        nd = fast_nd(H); Xn, Hn, Un = X[nd], H[nd], U[nd]
        trace.append((int(nd.sum()), round(reg(Un.max()), 2)))
        print('   round', r, trace[-1], flush=True)
        if r == ROUNDS: break
        sig = 0.08 * 0.6 ** r
        base = Xn[torch.randint(len(Xn), (min(40000 if task.m == 2 else 12000, 6 * len(Xn)),), generator=g)]
        top = Xn[Un.topk(min(100, len(Xn))).indices].repeat(200 if task.m == 2 else 60, 1)
        ch = torch.cat([base, top]); ch = (ch + sig * torch.randn(ch.shape, generator=g, dtype=torch.double) * (torch.rand(ch.shape, generator=g) < 0.7)).clamp(0, 1)
        Hc, Uc = ev(task, ch)
        # keep: current non-dominated set, the children, and the 20000 highest-U designs seen (for the near-front floors)
        keep = U.topk(min(20000, len(U))).indices
        X, H, U = torch.cat([Xn, ch, X[keep]]), torch.cat([Hn, Hc, H[keep]]), torch.cat([Un, Uc, U[keep]])
    out["r1_own_trace(n_nd, floor)"] = trace; print('  trace', ti, trace, flush=True)
    out["r1_note21 sample/proj/x*dom"] = (round(ref["r1_true_2e17"], 2), round(ref["r1_proj"], 2), round(ref["xopt_dom_margin"], 4))
    # ---- near-front floors: depth(x) = max over nd of min_j (h_nd - h_x); candidates in decreasing U
    order = U.argsort(descending=True)[:20000]
    depth = torch.cat([(Hn[None] - H[order[a:a + 256]][:, None]).min(-1).values.max(-1).values for a in range(0, len(order), 256)])
    with torch.no_grad():
        out["x*_depth"] = round(float((Hn - task.h(x_opt[None])[0]).min(-1).values.max()), 4)
    out["near_front_floor eps=0/.005/.01/.02/.05"] = [round(reg(U[order][depth <= e].max()), 2) if bool((depth <= e).any()) else None for e in (1e-12, 0.005, 0.01, 0.02, 0.05)]
    print(json.dumps(out), flush=True)
    json.dump(out, open(os.path.join(HERE, f"x4_floors_t{ti}.json"), "w"))
