import pickle, numpy as np, pandas as pd, os
from scipy import stats
HERE=os.path.dirname(os.path.abspath(__file__))
def load():
    rows=pickle.load(open(HERE+'/runs.pkl','rb'))
    df=pd.DataFrame(rows)
    df['d']=df.lift_d.fillna(4).astype(int)
    df['nis']=df.n_init_sim.fillna(-1).astype(int)
    df['acs']=df.a_coords.apply(lambda t:','.join(map(str,t)))
    df['arm']=np.where(df.a=='bump','bump['+df.acs+']','heldback')
    df['cell']=list(zip(df.dir,df.problem,df.arm,df.lam,df.d,df.target_err,df.budget,df.nis,df.c_D))
    return df
def reg_at(r,n):
    i=r.ck_n.index(n) if n in r.ck_n else None
    return np.nan if i is None else r.ck_reg[i]
def holm(p):
    p=np.asarray(p,float);o=np.argsort(p);m=len(p);adj=np.empty(m);run=0
    for i,k in enumerate(o):
        run=max(run,(m-i)*p[k]);adj[k]=min(1,run)
    return adj
def pstats(dv):
    """dv: paired differences (A-B). returns dict of tests"""
    dv=np.asarray(dv,float);n=len(dv);m=dv.mean();se=dv.std(ddof=1)/np.sqrt(n) if n>1 else np.nan
    t=m/se if se>0 else np.nan
    pt=2*stats.t.sf(abs(t),n-1) if se>0 else np.nan
    nz=dv[dv!=0]
    try: pw=stats.wilcoxon(nz).pvalue if len(nz)>0 else 1.0
    except Exception: pw=np.nan
    neg=(dv<0).sum();pos=(dv>0).sum()
    ps=stats.binomtest(int(neg),int(neg+pos),0.5).pvalue if neg+pos>0 else 1.0
    # sign-flip permutation p (exact if n<=16 else MC)
    rng=np.random.default_rng(0)
    if n<=16:
        import itertools
        sg=np.array(list(itertools.product([1,-1],repeat=n)))
    else: sg=rng.choice([1,-1],size=(100000,n))
    pm=(np.abs((sg*dv).mean(1))>=abs(m)-1e-15).mean()
    sh=stats.shapiro(dv).pvalue if n>=3 and dv.std()>0 else np.nan
    # leave-one-out extremes of the mean; trimmed
    loo=[(dv.sum()-x)/(n-1) for x in dv]
    return dict(n=n,mean=m,se=se,t=t,p_t=pt,p_wilc=pw,p_sign=ps,p_perm=pm,neg=int(neg),pos=int(pos),tie=int(n-neg-pos),median=np.median(dv),shapiro=sh,loo_min=min(loo),loo_max=max(loo),maxabs=np.abs(dv).max())
def pair(df,cellA,mA,cellB,mB,n):
    a=df[(df.cell==cellA)&(df.method==mA)].set_index('seed');b=df[(df.cell==cellB)&(df.method==mB)].set_index('seed')
    seeds=sorted(set(a.index)&set(b.index))
    ra=np.array([reg_at(a.loc[s],n) for s in seeds]);rb=np.array([reg_at(b.loc[s],n) for s in seeds])
    return seeds,ra,rb
class Idx:
    def __init__(self,df):
        self.df=df; self.m={}
        for r in df.itertuples():
            self.m.setdefault((r.cell,r.method),{})[r.seed]=r
    def pair(self,cA,mA,cB,mB,n):
        a=self.m.get((cA,mA),{});b=self.m.get((cB,mB),{})
        seeds=sorted(set(a)&set(b))
        return seeds,np.array([reg_at(a[s],n) for s in seeds]),np.array([reg_at(b[s],n) for s in seeds])
    def runs(self,c,m): return self.m.get((c,m),{})
def line(tag,st,s=1.0):
    return (f"{tag}: n={st['n']} {st['mean']/s:+.3f}±{st['se']/s:.3f} med={st['median']/s:+.3f} t={st['t']:+.2f} p_t={st['p_t']:.5f} wilc={st['p_wilc']:.4f} sign={st['p_sign']:.4f} perm={st['p_perm']:.4f} "
            f"[{st['neg']}/{st['pos']}/{st['tie']}] shap={st['shapiro']:.2f} LOO[{st['loo_min']/s:+.2f},{st['loo_max']/s:+.2f}]")
