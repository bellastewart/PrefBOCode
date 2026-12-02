# Independent ground-truth: U recomputed from bocode raw outputs + my own g / bump / normalisation code.
# Only the cached constants (outcome percentile ranges, c_a) are read from the snapshot's data dir (read-only).
import os, json, math, numpy as np, torch, warnings
os.environ.setdefault("BOCODE_CACHE_DIR", "/pscratch/sd/i/istewart/envs/prefbo/bocode_cache")
torch.set_default_dtype(torch.float64)
D="/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521_suite/pmpbo/data/"
RNG=json.load(open(D+"outcome_ranges.json")); STATS=json.load(open(D+"task_stats.json"))
_P={}
def prob(name):
    if name not in _P:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore"); import bocode
            p=bocode.get_problem(name)()
        b=p.torch_bounds.double(); _P[name]=(p,b[:,0].clone(),b[:,1].clone())
    return _P[name]
def lift_matrix(d0,d,seed=0):
    g=torch.Generator().manual_seed(1_000_003*int(seed)+int(d))
    rest=(torch.randperm(d-d0,generator=g)+d0).tolist()
    A=torch.zeros(d0,d); w=0.5+torch.rand(d,generator=g,dtype=torch.double)
    for j in range(d0): A[j,j]=w[j]
    for i,v in enumerate(rest): A[i%d0,v]=w[v]
    return A/A.sum(-1,keepdim=True)
def my_g(name,Y):
    m=Y.shape[-1]
    if name=='chebyshev':
        wl=(1-Y)/m; return -(0.05*torch.logsumexp(wl/0.05,-1)+0.05*wl.sum(-1))
    if name=='target_then_min':
        return Y[...,0]-5.0*(0.05*torch.log1p(torch.exp((0.6-Y[...,1:])/0.05))).sum(-1)
    if name=='priority':
        out=Y[...,0].clone(); G=torch.ones_like(out)
        for j in range(1,m):
            G=G/(1+torch.exp(-(Y[...,j-1]-0.5)/0.1)); out=out+0.5**j*G*Y[...,j]
        return out
class MyTask:
    def __init__(s,task,task_key):
        s.t=task; s.p,s.lb,s.ub=prob(task['problem']); s.d0=len(s.lb)
        e=RNG[task['problem']]; s.lo=torch.tensor(e['lo']); s.hi=torch.tensor(e['hi'])
        hk=task_key.split('|lam=')[0]; s.st=STATS[hk]; s.c_a=s.st['c_a']; s.s=s.st['s']
        s.A=lift_matrix(s.d0,task['lift_d'],task['lift_seed']) if task['lift_d'] else None
        s.lam=task['lam']
    def parts(s,X):
        X=torch.as_tensor(X,dtype=torch.double); 
        if X.dim()==1: X=X[None]
        xa=X[:,:s.d0]; z=X@s.A.T if s.A is not None else xa
        def out(zz):
            v,_=s.p.evaluate(s.lb+(s.ub-s.lb)*zz); return (v.double().reshape(len(zz),-1)-s.lo)/(s.hi-s.lo)
        Y=out(z); hb=s.t['held_back']
        if hb is None: h=Y; held=None
        else:
            m=Y.shape[-1]; j=hb%m; h=Y[:,[k for k in range(m) if k!=j]]; held=out(xa)[:,j]
        if s.t['a']=='held_back': a=held
        elif s.t['a']=='bump':
            idx=list(s.t['a_coords']); c=torch.tensor([0.3 if k%2==0 else 0.7 for k in range(len(idx))])
            a=-((xa[:,idx]-c)**2).mean(-1)
        else: a=torch.zeros(len(X))
        return my_g(s.t['g'],h), a
    def U(s,X):
        gh,a=s.parts(X); return gh+s.lam*s.c_a*a
