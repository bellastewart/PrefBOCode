"""Read-only: stage 1 of bope_then_pick (suite_baselines) against the logged bope runs (suite_breadth), same task and seed:
queries of the first 50 comparisons and checkpoint regrets at 10..50 (bope_then_pick_o20: 20 comparisons, checkpoints 10, 20)."""
import json, glob, os, collections
A = '/pscratch/sd/i/istewart/prefbo_runs/suite_breadth/'; res = collections.Counter(); bad = []
for m, nO in (('bope_then_pick', 50), ('bope_then_pick_o20', 20)):
    for p in sorted(glob.glob(f'/pscratch/sd/i/istewart/prefbo_runs/suite_baselines/*__{m}__b100__s*.json')):
        L = json.load(open(p)); q = A + os.path.basename(p).replace(m, 'bope')
        if not os.path.exists(q): res[m + ' no bope log'] += 1; continue
        R = json.load(open(q))
        def upto(Q):
            out, n = [], 0
            for x in Q:
                out.append(x)
                if x['type'] == 'O':
                    n += 1
                    if n == nO: break
            return out
        a, b = upto(L['queries']), upto(R['queries'])
        sq = a == b
        sc = [c['regret'] for c in L['checkpoints'] if c['n_human'] <= nO] == [c['regret'] for c in R['checkpoints'] if c['n_human'] <= nO]
        res[f"{m}: queries identical={sq}, checkpoints identical={sc}"] += 1
        if not (sq and sc) and len(bad) < 3: bad.append((os.path.basename(p), len(a), len(b), next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), None)))
for k, v in sorted(res.items()): print(v, k)
print(bad)
