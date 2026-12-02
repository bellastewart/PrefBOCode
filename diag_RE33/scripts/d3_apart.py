"""(a) a-part loss of ours vs pbo on every lifted cell (E2, E5, suite), at several n; plus N_O."""
import pandas as pd, numpy as np
pd.set_option('display.width',300); pd.set_option('display.max_rows',500)
df=pd.read_pickle('../cache/decomp.pkl')
df=df[~df.dir.str.contains('NS')|(df.dir=='v2_E2_dim_NS0')]
out=[]
for (dr,task),G in df.groupby(['dir','task']):
    d=G.d.iloc[0]; B=G.budget.iloc[0]
    for n in sorted(set([20,40,60,100,B])):
        if n>B: continue
        P=G[G.n==n].pivot(index='seed',columns='method',values=['reg','gh_part','a_part','a_rmse','N_O'])
        for me in ('ours','ours_x','simdes','simdes_x'):
            if me not in P['reg'] or 'pbo' not in P['reg']: continue
            row=dict(dir=dr.replace('v2_',''),task=task,d=d,n=n,me=me)
            for part in ('reg','gh_part','a_part'):
                dd=(P[part][me]-P[part]['pbo']).dropna(); row[part]=dd.mean(); row[part+'_se']=dd.std(ddof=1)/np.sqrt(len(dd)); row[part+'_neg']=int((dd<0).sum())
            row['seeds']=len(dd); row['NO']=P['N_O'][me].mean()
            for m2 in (me,'pbo'):
                row['gh_'+('me' if m2==me else 'pbo')]=P['gh_part'][m2].mean(); row['a_'+('me' if m2==me else 'pbo')]=P['a_part'][m2].mean()
                row['armse_'+('me' if m2==me else 'pbo')]=P['a_rmse'][m2].mean()
            if 'bope' in P['reg']: row['gh_bope']=P['gh_part']['bope'].mean()
            out.append(row)
o=pd.DataFrame(out); o.to_csv('../tables/t3_parts_all_lifted_cells.csv',index=False)
c=['dir','task','n','seeds','reg','reg_se','gh_part','gh_part_se','gh_part_neg','a_part','a_part_se','a_part_neg','NO','gh_me','gh_pbo','gh_bope','a_me','a_pbo','armse_me','armse_pbo']
x=o[(o.me=='ours')&(o.d>4)&(~o.task.str.contains('dnat'))]
print(x[x.n.isin([60,100,150])][c].round(2).to_string())
print('simdes'); x=o[(o.me=='simdes')&(~o.task.str.contains('dnat'))]
print(x[x.n.isin([60,100,150])][c].round(2).to_string())
