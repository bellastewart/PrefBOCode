"""small extras: ours vs pbo_eubo by part (E2); N_O vs a-part; large-N_S arms by part; exact-h by part."""
import pandas as pd, numpy as np
from scipy import stats
pd.set_option('display.width',300); pd.set_option('display.max_rows',300)
df=pd.read_pickle('../cache/decomp.pkl')
E=df[(df.dir=='v2_E2_dim_NS0')&(df.n==60)]
print('ours - eubo, E2 at 60')
for (p,d),G in E.groupby(['problem','d']):
    P=G.pivot(index='seed',columns='method',values=['reg','gh_part','a_part'])
    print(p,d,' '.join(f"{k}: {(P[k]['ours']-P[k]['eubo']).mean():+.2f}±{(P[k]['ours']-P[k]['eubo']).std(ddof=1)/np.sqrt(10):.2f} ({int(((P[k]['ours']-P[k]['eubo'])<0).sum())}/10)" for k in ('reg','gh_part','a_part')))
print('large-N_S arms: (ours with N_S init) - (pbo, default dir), by part at 60')
pb=df[(df.dir=='v2_E2_dim_NS0')&(df.n==60)&(df.method=='pbo')].set_index(['problem','d','seed'])
for dr in sorted(set(df.dir)):
    if not dr.startswith('v2_E2_dim_NS') : continue
    for me in ('ours','simdes','ours_x'):
        G=df[(df.dir==dr)&(df.n==60)&(df.method==me)]
        for (p,d),H in G.groupby(['problem','d']):
            H=H.set_index(['problem','d','seed']); 
            out=[]
            for k in ('reg','gh_part','a_part'):
                dd=(H[k]-pb[k]).dropna(); out.append(f"{k}: {dd.mean():+.2f}±{dd.std(ddof=1)/np.sqrt(len(dd)):.2f} ({int((dd<0).sum())}/{len(dd)})")
            print(dr[10:],me,p,d,' '.join(out))
# N_O vs a part within RE37 da4 cells at 60 (E2 + E5)
G=df[(df.problem=='RE37')&(df.da==4)&(df.d>=20)&(df.n==60)&(df.method=='ours')&df.dir.isin(['v2_E2_dim_NS0','v2_E5_da4','v2_E5_da4_lam2'])]
print('RE37 d_a=4 d>=20, ours at 60: corr(a_part, gh_part)=',stats.spearmanr(G.a_part,G.gh_part),' n=',len(G))
