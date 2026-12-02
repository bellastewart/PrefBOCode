"""H-a: task properties of every lifted/native task in the cache."""
from common import *
import pandas as pd
rows=load()
seen={}
for r in rows:
    seen.setdefault(r['task_key'],r)
out=[]
torch.manual_seed(0)
for k,r in seen.items():
    T=get_task(r['task']); t=r['task']; d=T.D; d0=T.d_native; s=T.s
    xo=np.array(r['x_opt']); gho,ao=parts(T,xo[None]); gho,ao=gho[0],ao[0]
    X=torch.rand(20000,d,dtype=torch.double); gh,a=parts(T,X)
    xc=np.full(d,0.5); ghc,ac=parts(T,xc[None])
    acoords=list(t['a_coords']) if t['a']=='bump' else []
    nona=[i for i in range(d) if i not in acoords]
    onb=lambda v:(v<1e-6)|(v>1-1e-6)
    # a-optimal, rest centre : knows a perfectly, knows nothing about g∘h
    xa=xc.copy()
    for kk,i in enumerate(acoords): xa[i]=0.3 if kk%2==0 else 0.7
    gha,aa=parts(T,xa[None])
    # gradient of gh at centre -> sign vertex on non-a coords, a coords at bump centre
    Xg=torch.tensor(xc[None],dtype=torch.double,requires_grad=True)
    try:
        h,_=T._h_a(Xg); T.g(h).sum().backward(); grad=Xg.grad[0].numpy()
    except Exception as e:
        grad=np.zeros(d)
    xs=xa.copy()
    for i in nona: xs[i]=1.0 if grad[i]>0 else 0.0
    ghs,as_=parts(T,xs[None])
    # linear R2 of gh in x over uniform designs
    Xn=X.numpy(); Xd=np.c_[np.ones(len(Xn)),Xn]; beta=np.linalg.lstsq(Xd,gh,rcond=None)[0]; r2=1-((gh-Xd@beta)**2).sum()/((gh-gh.mean())**2).sum()
    z=(T.A.numpy()@xo) if T.A is not None else xo[:d0]
    refs=r['refs']
    U=gh+a
    out.append(dict(task=tlabel(r),problem=t['problem'],a=t['a'],da=len(acoords),lam=t['lam'],d=d,d0=d0,m=T.m,s=s,c_a=T.c_a,
        sdU_s=U.std()/s,sd_gh_s=gh.std()/s,sd_a_s=a.std()/s,var_share_gh=gh.var()/(gh.var()+a.var()),
        floor_s=(refs.get('bope_floor') or np.nan)/s,corner_s=(refs.get('best_corner_regret') or np.nan)/s,
        centre_s=(gho+ao-ghc[0]-ac[0])/s,centre_gh_s=(gho-ghc[0])/s,centre_a_s=(ao-ac[0])/s,
        aonly_s=(gho+ao-gha[0]-aa[0])/s, aonly_gh_s=(gho-gha[0])/s,
        signvertex_s=(gho+ao-ghs[0]-as_[0])/s, signvertex_gh_s=(gho-ghs[0])/s,
        linR2_gh=r2, frac_bound_all=onb(xo).mean(), frac_bound_nona=onb(xo[nona]).mean() if nona else np.nan,
        n_a_interior=int((~onb(xo[acoords])).sum()) if acoords else 0,
        z_opt=np.round(z,3).tolist(), n_z_bound=int(onb(z).sum()),
        screen_ok=bool(((refs.get('bope_floor') or 0)/s>=3) and ((refs.get('best_corner_regret') or 0)/s>=3) and (2<=U.std()/s<=30))))
df=pd.DataFrame(out).sort_values(['problem','a','da','lam','d'])
pd.set_option('display.width',300); pd.set_option('display.max_columns',50); pd.set_option('display.max_rows',200)
df.to_csv('/global/u2/i/istewart/prefBO/diag_RE33/tables/t1_task_properties.csv',index=False)
print(df.drop(columns=['problem','a','c_a','d0']).round(3).to_string())
