"""Task 1 extras (EXPLORATORY): simulations used vs d (held-out, final counts) and the suite_lift secondary
(v2 arms, RE37 = development problem, RE41; d native/10/20), eps = 2 hit times."""
import os, numpy as np, pandas as pd
from task1_effort_to_eps import hit_times, km_median
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out')
f = pd.read_csv(os.path.join(OUT, 'finals.csv'))
h = f[(f.dir == 'v5_heldout_knownS') & f.problem.isin(['RE34', 'RE35', 'RE41', 'RE42', 'RE61'])
      & f.method.isin(['ours_v3_knownS', 'sim_design_composite_v3_knownS'])]
print('mean simulations per run (N_S) by d:'); print(h.pivot_table(index='method', columns='lift_d', values='N_S').round(0))
cp = pd.read_csv(os.path.join(OUT, 'checkpoints.csv')); cp = cp[cp.dir == 'suite_lift']
for eps in [1.0, 2.0, 3.0]:
    ht = hit_times(cp, eps)
    r = ht.groupby(['method', 'lift_d']).apply(lambda g: f"{int(g.event.sum())}/{len(g)} km={km_median(g.Thit, g.event)}").unstack()
    print(f'suite_lift eps={eps}'); print(r)
