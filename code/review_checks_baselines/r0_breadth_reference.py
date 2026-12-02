"""Read-only: per-task R100 (in s) and counts of the EXISTING methods in suite_breadth (context for the predictions of notes/21)."""
import json, glob, collections, numpy as np
T = json.load(open('/global/u2/i/istewart/prefBO/suite/frozen_breadth.json'))['tasks']
M = ['ours_v2_beta1', 'pbo_v2_beta1', 'sim_design_composite_v2_beta1', 'bope', 'pbo_eubo']
print('task | ' + ' | '.join(M) + ' | ours N_S N_O N_D | R20 ours, pbo')
for i, t in enumerate(T, 1):
    row = []; extra = ''
    for m in M:
        r, r20, c = [], [], []
        for p in glob.glob(f"/pscratch/sd/i/istewart/prefbo_runs/suite_breadth/{t['short']}__{m}__b100__s*.json"):
            L = json.load(open(p)); s = L['noise_scale_s']
            r.append(L['final']['regret'] / s); c.append([L['counts'][k] for k in ('N_S', 'N_O', 'N_D')])
            r20.append([cp['regret'] for cp in L['checkpoints'] if cp['n_human'] == 20][0] / s)
        row.append(f"{np.mean(r):.2f}±{np.std(r, ddof=1) / np.sqrt(len(r)):.2f}({len(r)})")
        if m == 'ours_v2_beta1': extra = ' '.join(f"{v:.0f}" for v in np.mean(c, 0)) + f" | {np.mean(r20):.2f}"
        if m == 'pbo_v2_beta1': extra += f", {np.mean(r20):.2f}"
    print(i, t['short'][:28], '|', ' | '.join(row), '|', extra)
