"""d = 50 family table from figures/scripts/data_fig2.csv (written by the figures agent from raw logs;
K7 means cross-checked in tools/decomposition_check.out)."""
import csv
rows=[r for r in csv.DictReader(open('/global/u2/i/istewart/prefBO/paper/icml/figures/scripts/data_fig2.csv')) if r['d']=='50']
P=['RE34','RE35','RE41','RE42','RE61']
cols=[('ours_v3_knownS','Ours'),('sim_design_composite_v3_knownS','Ours w/o O'),('bope_then_refine_knownS','BOPE, then refine'),
      ('residual_two_phase_lin_knownS','Proxy (guessed $g$)'),('residual_two_phase_trueg_knownS','Proxy (true $g$, oracle)'),('pbo_v3_knownS','PBO')]
V={(r['problem'],r['method']):(float(r['mean']),float(r['se'])) for r in rows}
L=['\\begin{table}[h]','\\caption{The family of hybrids at $d=50$, all told $\\Ss$: regret after 100 comparisons (mean $\\pm$ SE over 10 seeds). '
   'The proxy arms were checked from the raw logs but not adversarially reviewed.}',
   '\\label{tab:app-family}','\\begin{center}\\small','\\begin{tabular}{@{}l'+'c'*len(cols)+'@{}}','\\toprule','Problem & '+' & '.join(c[1] for c in cols)+' \\\\','\\midrule']
for p in P:
    L.append(p+' & '+' & '.join(f'{V[(p,m)][0]:.2f}$\\pm${V[(p,m)][1]:.2f}' for m,_ in cols)+' \\\\')
L+=['\\bottomrule','\\end{tabular}','\\end{center}','\\end{table}']
open('/global/u2/i/istewart/prefBO/paper/icml/sections/app_table_family.tex','w').write('\n'.join(L)+'\n')
