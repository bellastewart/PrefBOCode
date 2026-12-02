"""Task 3 revision (notes/59 finding 4), EXPLORATORY. Within the lifted held-out family, association between the value
of the hint (not told - told, at 100 comparisons) and outcome-model error of the told run, STRATIFIED BY LIFT LEVEL
(native / 10 / 20 / 50; 5 cells each). The earlier unsaved computation grouped by the integer d, which splits the
native level (d = 3..7 differs by problem) into singletons; that bug produced the retracted -0.09 / +0.33."""
import os
import numpy as np, pandas as pd
from scipy.stats import spearmanr, rankdata
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out')
C = pd.read_csv(os.path.join(OUT, 'task3_cells.csv'))
P = pd.read_csv(os.path.join(OUT, 'task3_pairs.csv'))
lev = lambda cell: 0 if '_dnat_' in cell else int(cell.split('_L')[1].split('_')[0])
lines = []
for fam in ['PM-PBO-SD', 'PM-PBO']:
    L = C[(C.family == fam) & (C.group == 'lifted')].copy(); L['level'] = L.cell.map(lev)
    lines.append(f'== {fam}, lifted held-out (20 cells)')
    lines.append(f"  rho(level, delta) = {spearmanr(L.level, L.delta)[0]:+.2f}; rho(level, rmse_h_tk) = {spearmanr(L.level, L.rmse_h_tk)[0]:+.2f}")
    for m in ['rmse_h_tk', 'rmse_gh_tk']:
        per = {lv: spearmanr(g[m], g.delta)[0] for lv, g in L.groupby('level')}
        L['rm'] = L.groupby('level')[m].rank(); L['rd'] = L.groupby('level').delta.rank()
        pooled = spearmanr(L.rm, L.rd)[0]
        # partial Spearman given level (level dummies regressed out of ranks)
        X = pd.get_dummies(L.level).values.astype(float)
        r = lambda v: v - X @ np.linalg.lstsq(X, v, rcond=None)[0]
        part = np.corrcoef(r(rankdata(L[m])), r(rankdata(L.delta)))[0, 1]
        lines.append(f"  {m}: within-level rho by level {{{', '.join(f'{k}: {v:+.2f}' for k, v in per.items())}}}; "
                     f"mean {np.mean(list(per.values())):+.2f}; pooled within-level ranks {pooled:+.2f}; partial given level {part:+.2f}")
    S = P[(P.family == fam) & (P.group == 'lifted')].copy(); S['level'] = S.cell.map(lev)
    S['rm'] = S.groupby('level').rmse_h_tk.rank(); S['rd'] = S.groupby('level').delta.rank()
    lines.append(f"  seed-level, ranks within level (n={len(S)}): rho(rmse_h_tk, delta) = {spearmanr(S.rm, S.rd)[0]:+.2f}")
txt = '\n'.join(lines); print(txt)
open(os.path.join(OUT, 'task3_within_level.txt'), 'w').write(txt + '\n')
