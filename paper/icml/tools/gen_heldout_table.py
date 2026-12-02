"""Per-cell held-out table (regret at 100 comparisons, mean +- SE over seeds 0-9, noise scales).
Sources: analysis_heldout/cell_regret.csv (independent analysis, notes/30; RE35 native rescored there)
and the K6 logs /pscratch/sd/i/istewart/prefbo_runs/v5_K6_baselines/*.json (bope_then_refine_knownS),
whose regrets the reviewer reproduced (notes/31, analysis_heldout_review/r12_K6.out)."""
import csv, glob, json, statistics as st
from collections import defaultdict
OUT = '/global/u2/i/istewart/prefBO/paper/icml/sections/app_table_heldout.tex'
T = defaultdict(dict)
for r in csv.DictReader(open('/global/u2/i/istewart/prefBO/analysis_heldout/cell_regret.csv')):
    if r['n'] == '100':
        T[(r['problem'], int(r['d']))][r['method']] = (float(r['mean']), float(r['se']))
K = defaultdict(list)
for f in glob.glob('/pscratch/sd/i/istewart/prefbo_runs/v5_K6_baselines/*.json'):
    d = json.load(open(f)); t = d['task']
    D = t['lift_d'] or None
    r = d['final']['regret'] / d['noise_scale_s']
    if t['problem'] == 'RE35' and not D:
        r += 0.094  # same optimum correction as applied to cell_regret.csv by the analyst (notes/30 sec. 1)
    K[(t['problem'], D)].append(r)
native = {}
for (p, dd) in T:
    native.setdefault(p, min(x for (q, x) in T if q == p))
for (p, D), v in K.items():
    dd = D if D else native[p]
    T[(p, dd)]['btr'] = (st.mean(v), st.stdev(v) / len(v) ** .5)
cols = [('ours_v3_knownS', 'Ours'), ('sim_design_composite_v3_knownS', 'w/o O'), ('pbo_v3_knownS', 'PBO+$\\Ss$'),
        ('pbo_v3', 'PBO'), ('ours_v3', 'Ours, no $\\Ss$'), ('residual_two_phase_trueg', 'Res.\\ true $g$'),
        ('residual_two_phase_lin', 'Res.\\ lin.'), ('btr', 'BtR+$\\Ss$'), ('bope', 'BOPE')]
L = ['\\begin{table}[h]', '\\caption{Held-out regret after 100 comparisons in every cell (mean $\\pm$ SE over 10 seeds, noise scales). '
     'First row of each problem = native $d$. Ours, w/o O (no outcome comparisons), PBO+$\\Ss$, BtR+$\\Ss$ (BOPE then refine) are told $\\Ss$; '
     'PBO, Ours no $\\Ss$, Res.\\ (proxy plus residual with the true or a guessed linear trade-off) and BOPE are not. '
     'RE33 is not a dimension-test problem (its $d=50$ cell failed screening). RE35 native: the cached optimum is beaten by at least 0.168, '
     'so all RE35-native regrets (already shifted by +0.094 by the analyst, also applied here to BtR) are too small by at least a further 0.074; paired differences are unaffected.}',
     '\\label{tab:app-heldout}', '\\begin{center}\\scriptsize\\setlength{\\tabcolsep}{2.5pt}',
     '\\begin{tabular}{@{}ll' + 'c' * len(cols) + '@{}}', '\\toprule',
     'Problem & $d$ & ' + ' & '.join(c[1] for c in cols) + ' \\\\', '\\midrule']
last = None
for (p, dd) in sorted(T):
    row = [p if p != last else '', str(dd)]
    for m, _ in cols:
        v = T[(p, dd)].get(m)
        row.append('--' if v is None else f'{v[0]:.2f}$\\pm${v[1]:.2f}')
    if last and p != last: L.append('\\midrule')
    L.append(' & '.join(row) + ' \\\\'); last = p
L += ['\\bottomrule', '\\end{tabular}', '\\end{center}', '\\end{table}']
open(OUT, 'w').write('\n'.join(L) + '\n'); print('rows', len(T))
