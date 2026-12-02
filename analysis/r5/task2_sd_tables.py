"""Task 2: PM-PBO-SD (sim_design_composite_v3[_knownS]) numbers in the format of paper Tables 3 (tab:heldout) and
4 (tab:factorial). First reproduces the existing rows from the raw logs (validation), then adds the SD values.
Pairing: by seed within problem (seeds 0-9); pooled SE = SE over seeds of the per-seed mean over the 5 problems
(reproduces the paper's +4.70 +/- 0.15). d = 50 only, so the RE35-native rescoring does not apply."""
import os

import numpy as np
import pandas as pd

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out')
PROBS = ['RE34', 'RE35', 'RE41', 'RE42', 'RE61']
f = pd.read_csv(os.path.join(OUT, 'finals.csv'))
f = f[f.dir.isin(['v5_heldout_knownS', 'v5_K6_baselines']) & f.problem.isin(PROBS) & (f.lift_d == 50)]
assert np.allclose(f.regret100, f.final_regret), 'n=100 checkpoint differs from final'
W = f.pivot_table(index=['problem', 'seed'], columns='method', values='regret100')
print('runs per method at d=50:', W.notna().sum().to_dict())


def se(x):
    x = np.asarray(x, float)
    return x.std(ddof=1) / np.sqrt(len(x))


def diff(a, b):
    """mean +/- SE of (a - b), per problem (over seeds) and pooled (SE over seeds of the per-seed mean)."""
    D = (W[a] - W[b]).unstack('problem')[PROBS]  # seeds x problems
    per = {p: (D[p].mean(), se(D[p]), int((D[p] > 0).sum())) for p in PROBS}
    ps = D.mean(axis=1)
    per['Pooled'] = (ps.mean(), se(ps), int((ps > 0).sum()))
    prob_level = D.mean(axis=0)  # 5 problem means
    return per, prob_level


def mean_tab(m):
    t = W[m].unstack('problem')[PROBS]
    r = {p: t[p].mean() for p in PROBS}
    r['Pooled'] = t.values.mean()
    return r


arms = ['ours_v3_knownS', 'sim_design_composite_v3_knownS', 'pbo_v3_knownS', 'bope_then_refine_knownS', 'bope']
means = {m: mean_tab(m) for m in arms}
Dours, _ = diff('pbo_v3_knownS', 'ours_v3_knownS')
Dsd, Dsd_prob = diff('pbo_v3_knownS', 'sim_design_composite_v3_knownS')
Dsd_ours, _ = diff('sim_design_composite_v3_knownS', 'ours_v3_knownS')
Dbtr_sd, _ = diff('bope_then_refine_knownS', 'sim_design_composite_v3_knownS')
lines = ['== Table 3 reproduction (existing columns) + SD',
         'Problem | Ours | SD | PBO | BtR | BOPE | D(ours) | D_SD = PBO-SD | SD-ours | BtR-SD']
for p in PROBS + ['Pooled']:
    lines.append(f"{p} | " + ' | '.join(f"{means[m][p]:.2f}" for m in arms[:2] + ['pbo_v3_knownS', 'bope_then_refine_knownS', 'bope'])
                 + f" | {Dours[p][0]:+.2f}+-{Dours[p][1]:.2f} | {Dsd[p][0]:+.2f}+-{Dsd[p][1]:.2f} ({Dsd[p][2]}/10 seeds>0)"
                 + f" | {Dsd_ours[p][0]:+.2f}+-{Dsd_ours[p][1]:.2f} | {Dbtr_sd[p][0]:+.2f}+-{Dbtr_sd[p][1]:.2f}")
t = Dsd_prob.values
lines.append(f"D_SD problem-level (n=5): mean {t.mean():.2f}, 95% t-interval half-width "
             f"{2.776 * t.std(ddof=1) / np.sqrt(5):.2f}")
pairs = (W['pbo_v3_knownS'] - W['sim_design_composite_v3_knownS'])
lines.append(f"D_SD problem-seed pairs: {int((pairs > 0).sum())}/{pairs.notna().sum()} positive, smallest {pairs.min():+.2f}")
try:
    from scipy.stats import wilcoxon
    ps = (W['pbo_v3_knownS'] - W['sim_design_composite_v3_knownS']).unstack('problem')[PROBS].mean(axis=1)
    lines.append(f"D_SD exact one-sided Wilcoxon over 10 seed means: p = {wilcoxon(ps, alternative='greater').pvalue:.4f}")
except Exception as e:
    lines.append(f'wilcoxon failed: {e}')

# ---------------- Table 4 (factorial) ----------------
lines.append('\n== Table 4 reproduction + SD row (pooled d=50)')
for m in ['pbo_v3', 'pbo_v3_knownS', 'ours_v3', 'ours_v3_knownS', 'sim_design_composite_v3', 'sim_design_composite_v3_knownS']:
    lines.append(f"{m}: {W[m].unstack('problem')[PROBS].values.mean():.2f}")
for fam, nt, tk in [('PBO', 'pbo_v3', 'pbo_v3_knownS'), ('Ours', 'ours_v3', 'ours_v3_knownS'),
                    ('SD', 'sim_design_composite_v3', 'sim_design_composite_v3_knownS')]:
    v, _ = diff(nt, tk)
    lines.append(f"value of S for {fam}: {v['Pooled'][0]:+.2f}+-{v['Pooled'][1]:.2f} ({v['Pooled'][2]}/10 seeds>0)")
for col, pb, sd in [('not told', 'pbo_v3', 'sim_design_composite_v3'), ('told', 'pbo_v3_knownS', 'sim_design_composite_v3_knownS'),
                    ('not told (ours)', 'pbo_v3', 'ours_v3'), ('told (ours)', 'pbo_v3_knownS', 'ours_v3_knownS')]:
    v, _ = diff(pb, sd)
    lines.append(f"value of simulator ({col}) PBO - {sd}: {v['Pooled'][0]:+.2f}+-{v['Pooled'][1]:.2f} ({v['Pooled'][2]}/10)")
v, _ = diff('sim_design_composite_v3', 'ours_v3')
lines.append(f"not told: SD - ours = {v['Pooled'][0]:+.2f}+-{v['Pooled'][1]:.2f}")
# costs at d=50
c = f[f.method == 'sim_design_composite_v3_knownS'][['N_S', 'N_O', 'N_D']].mean()
lines.append(f"SD told costs at d=50 (mean per run): {c.to_dict()}")
txt = '\n'.join(lines)
print(txt)
open(os.path.join(OUT, 'task2_sd_tables.txt'), 'w').write(txt + '\n')
