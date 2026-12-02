import pickle, numpy as np, itertools, collections, json
from scipy import stats
recs=pickle.load(open("/global/u2/i/istewart/prefBO/analysis_suite_review/runs.pkl","rb"))
def tid(r):
    a = 'hb' if r['a']!='bump' else 'bump'+''.join(map(str,r['a_coords']))
    L = 'nat' if r['lift_d'] is None else 'L%d'%r['lift_d']
    return (r['problem'],r['g'],a,r['lam'],L)
def mname(r):
    return r['method']+('+NS' if r['n_init_sim'] is not None else '')
def reg(r): return np.array(r['cp_reg'])/r['s']
def auc(r): return np.minimum(reg(r),10).mean()
def Nt(r,t):
    x=reg(r); i=np.where(x<=t)[0]
    return r['cp_n'][i[0]] if len(i) else np.inf
def wil_exact(x):
    # exact two-sided Wilcoxon signed-rank by enumeration (handles ties via midranks; zeros dropped)
    x=np.array([v for v in x if v!=0],float); n=len(x)
    if n==0: return 1.0
    rk=stats.rankdata(abs(x)); W=rk[x>0].sum(); tot=rk.sum()
    cnt=0; N=2**n
    stat=abs(W-tot/2)
    for bits in itertools.product([0,1],repeat=n):
        w=(rk*np.array(bits)).sum()
        if abs(w-tot/2)>=stat-1e-12: cnt+=1
    return cnt/N
def holm(ps):
    ps=np.array(ps); o=np.argsort(ps); m=len(ps); out=np.empty(m); run=0
    for k,i in enumerate(o):
        run=max(run,(m-k)*ps[i]); out[i]=min(1,run)
    return out
def block(b): return [r for r in recs if r['block']==b]
def cells(rs):
    c=collections.defaultdict(dict)
    for r in rs:
        k=(tid(r),mname(r))
        assert r['seed'] not in c[k],("dup",k,r['seed'])
        c[k][r['seed']]=r
    return c
