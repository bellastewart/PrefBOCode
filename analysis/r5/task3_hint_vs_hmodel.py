"""Task 3 (EXPLORATORY, post hoc, no new runs): value of the hint vs outcome-model error.

Value of the hint per seed = regret(not told S) - regret(told S) at 100 comparisons, paired by seed, within a method
family (PM-PBO = ours_v3 vs ours_v3_knownS; PM-PBO-SD = sim_design_composite_v3 vs ..._knownS). Positive = hint helps.
Outcome-model error (logged at the n=100 checkpoint of every run, diag computed on the run's final model):
  rmse_h   = RMSE of the outcome GP mean hhat vs true h on 512 Sobol designs, normalized outcome units (primary);
  rmse_gh  = centred RMSE of the learned g'∘hhat component vs true g∘h on the same designs, noise scales (secondary;
             includes trade-off learning error);  rel_gh = rmse_gh / sd_U.
The quantity of Remark NH:rem:hintfloor (oscillation over x with x_J fixed of U - g'∘hhat, inf over g') is NOT logged.
Measures are taken from the TOLD run (the model whose class the hint restricts); not-told values reported too.
Cells: lifted held-out (5 problems x 4 d; RE33 as sensitivity), BOPE problems with a bump (v5_bopeprobs_B),
first truss study (v5_bopeprobs_C), truss confirmatory (v5_truss_conf, SD family only).
"""
import os

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out')
FAM = {'PM-PBO': ('ours_v3', 'ours_v3_knownS'), 'PM-PBO-SD': ('sim_design_composite_v3', 'sim_design_composite_v3_knownS')}
GROUP = {'v5_heldout_knownS': 'lifted', 'v5_bopeprobs_B': 'BOPE-probs', 'v5_bopeprobs_C': 'truss-1', 'v5_truss_conf': 'truss-conf'}
MEAS = ['rmse_h', 'rmse_gh', 'rel_gh']

f = pd.read_csv(os.path.join(OUT, 'finals.csv'))
f = f[f.dir.isin(GROUP)].copy()
f['rel_gh'] = f.rmse_gh / f.sd_U
f['group'] = f.dir.map(GROUP)
f.loc[(f.group == 'lifted') & (f.problem == 'RE33'), 'group'] = 'lifted-RE33'

pairs = []
for fam, (nt, tk) in FAM.items():
    a = f[f.method == nt].set_index(['dir', 'cell', 'seed'])
    b = f[f.method == tk].set_index(['dir', 'cell', 'seed'])
    j = a.join(b, lsuffix='_nt', rsuffix='_tk', how='inner')
    for idx, r in j.iterrows():
        row = dict(family=fam, dir=idx[0], cell=idx[1], seed=idx[2], group=r.group_tk, problem=r.problem_tk, d=r.d_tk,
                   delta=r.regret100_nt - r.regret100_tk, reg_nt=r.regret100_nt, reg_tk=r.regret100_tk)
        for m in MEAS:
            row[m + '_tk'] = r[m + '_tk']
            row[m + '_nt'] = r[m + '_nt']
        pairs.append(row)
P = pd.DataFrame(pairs)
P.to_csv(os.path.join(OUT, 'task3_pairs.csv'), index=False)

agg = dict(n=('delta', 'size'), delta=('delta', 'mean'), delta_se=('delta', lambda x: x.std(ddof=1) / np.sqrt(len(x))),
           reg_tk=('reg_tk', 'mean'), reg_nt=('reg_nt', 'mean'),
           **{m + '_tk': (m + '_tk', 'mean') for m in MEAS}, rmse_h_nt=('rmse_h_nt', 'mean'))
C = P.groupby(['family', 'group', 'dir', 'cell', 'problem', 'd']).agg(**agg).reset_index()
C.to_csv(os.path.join(OUT, 'task3_cells.csv'), index=False)
pd.set_option('display.width', 220)
pd.set_option('display.max_rows', 200)
lines = []
for fam in FAM:
    c = C[C.family == fam].sort_values(['group', 'problem', 'd'])
    lines.append(f'\n== {fam}: per cell (delta = not told - told; + = hint helps)')
    lines.append(c[['group', 'cell', 'd', 'n', 'delta', 'delta_se', 'reg_tk', 'reg_nt', 'rmse_h_tk', 'rmse_h_nt', 'rmse_gh_tk', 'rel_gh_tk']]
                 .round(3).to_string(index=False))
    lines.append(f'\n-- {fam}: group summaries')
    lines.append(c.groupby('group')[['delta', 'rmse_h_tk', 'rmse_gh_tk', 'rel_gh_tk']].median().round(3).to_string())
    lines.append(f'\n-- {fam}: Spearman rank correlation across cells, delta vs measure (told run)')
    sets = {'all cells': c, 'all excl. RE33': c[c.group != 'lifted-RE33']}
    for g in c.group.unique():
        sets[g] = c[c.group == g]
    for name, s in sets.items():
        out = []
        for m in MEAS:
            if len(s) >= 4:
                rho, p = spearmanr(s[m + '_tk'], s.delta)
                out.append(f'{m}: rho={rho:+.2f} (p={p:.3f})')
        lines.append(f'  {name:16s} n={len(s):2d}  ' + '; '.join(out))
    # within-cell, seed-level
    w = []
    for cell, g in P[P.family == fam].groupby('cell'):
        if len(g) >= 8 and g.rmse_h_tk.std() > 0:
            w.append(dict(cell=cell, group=g.group.iloc[0], rho=spearmanr(g.rmse_h_tk, g.delta)[0]))
    w = pd.DataFrame(w)
    lines.append(f'-- {fam}: within-cell seed-level Spearman(rmse_h_tk, delta): mean over cells by group')
    lines.append(w.groupby('group').rho.agg(['mean', 'count', lambda x: (x > 0).sum()]).round(2).to_string())
txt = '\n'.join(lines)
print(txt)
open(os.path.join(OUT, 'task3_summary.txt'), 'w').write(txt + '\n')
