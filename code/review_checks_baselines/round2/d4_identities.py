"""Read-only identities on the node logs: (a) stage 1 of bope_then_pick_k30 (50 outcome comparisons) and of bope_then_refine (20)
equals the logged bope run of suite_breadth; (b) simsfirst arms: N_def Sobol simulations first, none later; (c) mobo_then_pick_sched:
comparisons asked, early simulations, unstick count; (d) mobo_pick_refine: stage-1 simulations equal those of round-1 mobo_then_pick
(same seed), pick duels are between front designs, 20 of them; (e) random_then_pick_chal uses the candidate set of random_then_pick."""
import json, glob, os, collections, numpy as np
P = "/pscratch/sd/i/istewart/prefbo_runs/"; res = collections.Counter(); T = json.load(open('/global/u2/i/istewart/prefBO/suite/frozen_breadth.json'))['tasks']; idx = {t['short']: i for i, t in enumerate(T, 1)}
def upto(Q, nO):
    out, n = [], 0
    for x in Q:
        out.append(x)
        if x['type'] == 'O':
            n += 1
            if n == nO: break
    return out
for m, nO in (("bope_then_pick_k30", 50), ("bope_then_refine", 20)):
    for p in glob.glob(P + f"suite_baselines2/*__{m}__b100__s*.json"):
        L = json.load(open(p)); R = json.load(open(P + "suite_breadth/" + os.path.basename(p).replace(m, "bope")))
        res[f"(a) {m}: stage-1 queries identical={upto(L['queries'], nO) == upto(R['queries'], nO)}, checkpoints identical={[c['regret'] for c in L['checkpoints'] if c['n_human'] <= nO] == [c['regret'] for c in R['checkpoints'] if c['n_human'] <= nO]}"] += 1
        res[f"(a) {m}: counts N_O={L['counts']['N_O']}, N_D={L['counts']['N_D']}, n_candidates={L['checkpoints'][-1].get('n_candidates')}"] += 1
for m in ("ours_v2_beta1_simsfirst", "sim_design_composite_v2_beta1_simsfirst"):
    for p in glob.glob(P + f"suite_baselines2/*__{m}__b100__s*.json"):
        L = json.load(open(p)); ty = [q['type'] for q in L['queries']]; n0 = next(i for i, t in enumerate(ty) if t != 'S'); d = len(L['queries'][0]['x'])
        res[f"(b) {m}: sims first == 2(d+1)+50: {n0 == 2 * (d + 1) + 50}; later sims: {ty[n0:].count('S')}; all 'sobol_init': {all(q['how'] == 'sobol_init' for q in L['queries'][:n0])}"] += 1
sch = collections.defaultdict(list)
for p in glob.glob(P + "suite_baselines2/*__mobo_then_pick_sched__b100__s*.json"):
    L = json.load(open(p)); bs = L['baseline_settings']; ti = idx[os.path.basename(p).split('__')[0]]
    sch[T[ti - 1]['problem']].append((bs.get('comparisons_asked'), bs.get('early_simulations'), bs.get('n_unstuck'), L['counts']['N_D']))
for k, v in sch.items():
    print(f"(c) sched {k}: runs {len(v)}; comparisons asked min {min(x[0] for x in v)} mean {np.mean([x[0] for x in v]):.1f}; early simulations mean {np.mean([x[1] for x in v]):.1f} max {max(x[1] for x in v)}; unstick rounds mean {np.mean([x[2] for x in v]):.0f}")
for p in glob.glob(P + "suite_baselines2/*__mobo_pick_refine__b100__s*.json"):
    L = json.load(open(p)); q1 = P + "suite_baselines/" + os.path.basename(p).replace("mobo_pick_refine", "mobo_then_pick")
    S = [q for q in L['queries'] if q['type'] == 'S']; R = json.load(open(q1)); S1 = [q for q in R['queries'] if q['type'] == 'S']
    same = [q['x'] for q in S] == [q['x'] for q in S1]
    from botorch.utils.multi_objective.pareto import is_non_dominated
    import torch
    X, Y = torch.tensor([q['x'] for q in S], dtype=torch.double), torch.tensor([q['y'] for q in S], dtype=torch.double); F = X[is_non_dominated(Y)]
    Dq = [q for q in L['queries'] if q['type'] == 'D']; npk = L['baseline_settings']['n_pick']
    isf = lambda x: float((F - torch.tensor(x, dtype=torch.double)).abs().max(-1).values.min()) < 1e-9
    onf = all(isf(q['x1']) and isf(q['x2']) for q in Dq[:npk])
    res[f"(d) mobo_pick_refine: stage-1 designs equal round-1 mobo_then_pick: {same}; n_pick {npk}; pick duels on the front: {onf}; hows {sorted(set(q['how'] for q in Dq))}; N_D {L['counts']['N_D']}"] += 1
for p in glob.glob(P + "suite_baselines2/*__random_then_pick_chal__b100__s*.json"):
    L = json.load(open(p)); R = json.load(open(P + "suite_baselines/" + os.path.basename(p).replace("_chal", "")))
    res[f"(e) random_then_pick_chal: same simulated designs as round 1: {[q['x'] for q in L['queries'] if q['type'] == 'S'] == [q['x'] for q in R['queries'] if q['type'] == 'S']}; floors equal: {abs(L['checkpoints'][-1]['candidate_floor'] - R['checkpoints'][-1]['candidate_floor']) < 1e-12}; pair rule {L['baseline_settings'].get('pair_rule')}"] += 1
for k, v in sorted(res.items()): print(v, k)
