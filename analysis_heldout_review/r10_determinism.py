"""r10: compare reruns with the original logs query by query."""
import json, glob, sys, numpy as np
for f in sorted(glob.glob('/global/u2/i/istewart/prefBO/analysis_heldout_review/reruns/*.json')):
    a = json.load(open(f)); b = json.load(open('/pscratch/sd/i/istewart/prefbo_runs/v5_heldout_knownS/' + f.split('/')[-1]))
    qa, qb = a['queries'], b['queries']
    dx = max(max(np.abs(np.array(x[k]) - np.array(y[k])).max() for k in ('x', 'x1', 'x2', 'y', 'y1', 'y2') if k in x) for x, y in zip(qa, qb))
    lab = sum(x.get('label') != y.get('label') for x, y in zip(qa, qb))
    dr = max(abs(x['regret'] - y['regret']) for x, y in zip(a['checkpoints'], b['checkpoints']))
    print(f.split('/')[-1], f'queries {len(qa)} vs {len(qb)}, types equal {[q["type"] for q in qa]==[q["type"] for q in qb]}, max |dx| {dx:.1e}, label mismatches {lab}, max checkpoint regret diff {dr:.1e}, schedule equal {a["schedule"]==b["schedule"]}')
