"""(b) one index across all lifted cells: n/d (comparisons per design variable) vs the g∘h-part gain; a-part difference;
potential gap if ours matched BOPE on g∘h and PBO on a."""
import pandas as pd, numpy as np
pd.set_option('display.width',320); pd.set_option('display.max_rows',500)
o=pd.read_csv('../tables/t3_parts_all_lifted_cells.csv')
o=o[(o.me=='ours')&(~o.task.str.contains('dnat'))&(~o.task.str.contains('held_back'))].copy()
o['problem']=o.task.str[:4]; o['n_over_d']=o.n/o.d
o['frac_removed']=-o.gh_part/o.gh_pbo
o['pot_gap_literal']=o.gh_bope-o.gh_pbo; o['pot_gap_clipped']=o.gh_bope.clip(lower=0)-o.gh_pbo
o['pot_regret']=o.gh_bope.clip(lower=0)+o.a_pbo; o['reg_pbo']=o.gh_pbo+o.a_pbo; o['reg_ours']=o.gh_me+o.a_me
o.to_csv('../tables/t7_index_all_cells.csv',index=False)
c=['dir','task','n','n_over_d','reg','gh_part','gh_part_se','a_part','a_part_se','gh_pbo','gh_me','gh_bope','frac_removed','reg_ours','reg_pbo','pot_regret','pot_gap_clipped','pot_gap_literal']
print(o.sort_values(['problem','n_over_d'])[c].round(2).to_string())
o['bin']=pd.cut(o.n_over_d,[0,1.5,3.1,5.1,7.6,20],labels=['<=1.5','2-3','4-5','6-7.5','>=10'])
print(o.groupby(['problem','bin'],observed=True).agg(cells=('gh_part','size'),gh_gain=('gh_part','mean'),gh_min=('gh_part','min'),gh_max=('gh_part','max'),a_diff=('a_part','mean'),total=('reg','mean'),frac=('frac_removed','mean')).round(2).to_string())
from scipy import stats
for p,G in o.groupby('problem'):
    if len(G)>2: print(p,'spearman(gh gain, n/d)=',stats.spearmanr(G.n_over_d,G.gh_part))
G=o[o.problem!='RE41']; print('RE33+RE37 pooled spearman',stats.spearmanr(G.n_over_d,G.gh_part), 'pearson vs log(n/d)',stats.pearsonr(np.log(G.n_over_d),G.gh_part))
b=np.polyfit(np.log(G.n_over_d),G.gh_part,1); print('fit gh_gain = %.2f + %.2f ln(n/d)'%(b[1],b[0]))
print('corr gain with gh_pbo (room):',stats.pearsonr(G.gh_pbo,G.gh_part))
