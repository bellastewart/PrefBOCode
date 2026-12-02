"""Read-only: human comparisons actually asked by mobo_then_pick_sched, and where the unasked slots fall."""
import json, glob, os, collections, numpy as np
T = json.load(open('/global/u2/i/istewart/prefBO/suite/frozen_breadth.json'))['tasks']; idx = {t['short']: i for i, t in enumerate(T, 1)}
by = collections.defaultdict(list); ex = None
for p in sorted(glob.glob('/pscratch/sd/i/istewart/prefbo_runs/suite_baselines/*__mobo_then_pick_sched__b100__s*.json')):
    L = json.load(open(p)); ti = idx[os.path.basename(p).split('__')[0]]
    asked = {r['n_human'] for r in L['rounds']}; miss = sorted(set(range(100)) - asked)
    by[ti].append((L['counts']['N_D'], miss[-1] + 1 if miss else 0, [c['n_candidates'] for c in L['checkpoints']][:3]))
    if miss and ex is None: ex = (p, miss, L['schedule'][:60])
for ti in sorted(by):
    v = by[ti]; nd = [a for a, _, _ in v]
    print(f"task {ti:2d}: {len(v):2d} runs; N_D mean {np.mean(nd):5.1f}, min {min(nd)}; runs below 100: {sum(a < 100 for a in nd)}; last unasked slot (max over runs) {max(b for _, b, _ in v)}; n_candidates at checkpoints 10/20/30 (first run) {v[0][2]}")
print('example:', ex)
