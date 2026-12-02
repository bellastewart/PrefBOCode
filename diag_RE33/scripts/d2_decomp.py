"""H-b: regret decomposition (g∘h part / a part) and design-space diagnostics of recommendations, every lifted cell."""
from common import *
import pandas as pd
rows=load()
recs=[]
for r in rows:
    if r['method'] not in SHORT: continue
    T=get_task(r['task']); t=r['task']; s=T.s; d=T.D
    xo=np.array(r['x_opt']); gho,ao=parts(T,xo[None])
    X=np.array(r['ck_x']); gh,a=parts(T,X)
    ac=list(t['a_coords']) if t['a']=='bump' else []
    nona=[i for i in range(d) if i not in ac]
    c=np.array([0.3 if k%2==0 else 0.7 for k in range(len(ac))])
    A=T.A.numpy() if T.A is not None else np.eye(T.d_native)
    zo=A@xo[:A.shape[1]]
    for i,n in enumerate(r['ck_n']):
        x=X[i]; z=A@x[:A.shape[1]]
        dirn=(xo[nona]-0.5); mv=(x[nona]-0.5)
        recs.append(dict(dir=r['dir'],task=tlabel(r),problem=t['problem'],d=d,lam=t['lam'],da=len(ac),a=t['a'],method=SHORT[r['method']],seed=r['seed'],budget=r['budget'],n=n,
            reg=r['ck_reg'][i]/s, gh_part=(gho[0]-gh[i])/s, a_part=(ao[0]-a[i])/s,
            a_rmse=float(np.sqrt(((x[ac]-xo[ac])**2).mean())) if ac else np.nan,
            a_rmse_c=float(np.sqrt(((x[ac]-c)**2).mean())) if ac else np.nan,
            z_rmse=float(np.sqrt(((z-zo)**2).mean())),
            frac_bound_nona=float(((x[nona]<1e-6)|(x[nona]>1-1e-6)).mean()) if nona else np.nan,
            sign_agree=float((np.sign(mv)==np.sign(dirn))[np.abs(dirn)>0.4].mean()) if nona and (np.abs(dirn)>0.4).any() else np.nan,
            proj=float((mv*dirn).sum()/(dirn**2).sum()) if nona else np.nan,
            N_S=r['counts']['N_S'],N_O=r['counts']['N_O']))
df=pd.DataFrame(recs); df.to_pickle('../cache/decomp.pkl')
pd.set_option('display.width',300); pd.set_option('display.max_rows',500)
E2=df[(df.dir=='v2_E2_dim_NS0')]
for n in (20,40,60):
    g=E2[E2.n==n].groupby(['problem','d','method'])[['reg','gh_part','a_part','a_rmse','z_rmse','frac_bound_nona','sign_agree','proj']].mean().round(3)
    print('=== E2 default sims, n=',n); print(g.to_string())
g.to_csv('../tables/t2_decomp_E2_at60.csv')
# paired ours-pbo by part
print('=== paired ours - pbo (s), E2 NS0')
out=[]
for (p,d),G in E2.groupby(['problem','d']):
    for n in (10,20,30,40,50,60):
        P=G[G.n==n].pivot(index='seed',columns='method',values=['reg','gh_part','a_part','proj','sign_agree'])
        for other in ('pbo','eubo'):
          for me in ('ours','ours_x','simdes','simdes_x'):
            row=dict(problem=p,d=d,n=n,me=me,vs=other)
            for part in ('reg','gh_part','a_part','proj','sign_agree'):
                dd=(P[part][me]-P[part][other]).dropna(); row[part]=dd.mean(); row[part+'_se']=dd.std(ddof=1)/np.sqrt(len(dd)); row[part+'_neg']=int((dd<0).sum()); row['seeds']=len(dd)
            out.append(row)
o=pd.DataFrame(out); o.to_csv('../tables/t2_paired_parts_E2.csv',index=False)
print(o[(o.me=='ours')&(o.vs=='pbo')].round(3).to_string())
print(o[(o.n==60)&(o.vs=='pbo')].round(3).to_string())
