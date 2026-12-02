"""a-part and gh-part trajectories; composition of design duels (how informative about a)."""
from common import *
import pandas as pd
pd.set_option('display.width',300); pd.set_option('display.max_rows',500)
df=pd.read_pickle('../cache/decomp.pkl')
E=df[(df.dir=='v2_E2_dim_NS0')&df.method.isin(['ours','pbo','simdes','bope'])]
for part in ('a_part','gh_part'):
    print(part); print(E[E.n.isin([5,10,20,30,40,50,60])].pivot_table(index=['problem','d','method'],columns='n',values=part).round(2).to_string())
E.pivot_table(index=['problem','d','method'],columns='n',values=['a_part','gh_part','reg']).to_csv('../tables/t5_trajectories_E2.csv')
out=[]
for r in load():
    if r['dir']!='v2_E2_dim_NS0' or r['method'] not in ('ours_v2_beta1','pbo_v2_beta1','sim_design_composite_v2_beta1'): continue
    T=get_task(r['task']); ac=list(r['a_coords']); d=T.D; nona=[i for i in range(d) if i not in ac]; s=T.s
    if not r['dq']: continue
    X1=np.array([q[0] for q in r['dq']]); X2=np.array([q[1] for q in r['dq']])
    g1,a1=parts(T,X1); g2,a2=parts(T,X2)
    xo=np.array(r['x_opt'])
    half=len(X1)//2
    for nm,sl in (('first',slice(0,half)),('second',slice(half,None))):
        out.append(dict(problem=r['problem'],d=d,method=SHORT[r['method']],seed=r['seed'],half=nm,
            dx_a=np.abs(X1[sl][:,ac]-X2[sl][:,ac]).mean(), dx_o=np.abs(X1[sl][:,nona]-X2[sl][:,nona]).mean(),
            dgh=np.abs(g1[sl]-g2[sl]).mean()/s, da=np.abs(a1[sl]-a2[sl]).mean()/s, dU=np.abs(g1[sl]+a1[sl]-g2[sl]-a2[sl]).mean()/s,
            share_a=(np.abs(a1[sl]-a2[sl])>np.abs(g1[sl]-g2[sl])).mean(),
            dist_a=np.sqrt((((X1[sl][:,ac]+X2[sl][:,ac])/2-xo[ac])**2).mean()),
            bound_a=(((X1[sl][:,ac]<1e-6)|(X1[sl][:,ac]>1-1e-6)).mean()+((X2[sl][:,ac]<1e-6)|(X2[sl][:,ac]>1-1e-6)).mean())/2,
            bound_o=(((X1[sl][:,nona]<1e-6)|(X1[sl][:,nona]>1-1e-6)).mean()+((X2[sl][:,nona]<1e-6)|(X2[sl][:,nona]>1-1e-6)).mean())/2,
            err=np.mean([ (q[2]==1)!=((g1[i]+a1[i])>(g2[i]+a2[i])) for i,q in enumerate(r['dq'])][sl])))
o=pd.DataFrame(out); g=o.groupby(['problem','d','method','half']).mean(numeric_only=True).drop(columns='seed').round(3)
print(g.to_string()); g.to_csv('../tables/t5_design_duel_composition.csv')
