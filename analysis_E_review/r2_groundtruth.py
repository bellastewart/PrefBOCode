"""Reviewer's ground-truth spot check + reference levels + regret decomposition.
Uses a COPY of the frozen snapshot (so caches are never written in place) for h0 and g; the bump part, the
scaling constant c_a, the noise scale s and the lifted composition are recomputed from their written definitions."""
import sys, json, pickle, numpy as np, torch, math
SP='/tmp/claude-112501/-global-u2-i-istewart-prefBO/68ddfb8d-3c2e-49e4-a8f6-ca7b9236db70/scratchpad/snap'
sys.path.insert(0,SP)
import pmpbo
from pmpbo.task import Task, TaskConfig
from pmpbo.problems import sobol
from scipy.optimize import minimize
torch.set_num_threads(1)
from rv import *
df=load()
def bump_formula(X,S):
    c=np.array([0.3 if k%2==0 else 0.7 for k in range(len(S))])
    return -((X[:,list(S)]-c)**2).sum(1)/len(S)
out={};ref=[]
for tk,g in df.groupby('task_key'):
    r0=g.iloc[0]
    js=json.load(open('/pscratch/sd/i/istewart/prefbo_runs/'+r0.dir+'/'+r0.file))
    t=js['task']; cfg=TaskConfig(**{k:(tuple(v) if k=='a_coords' else v) for k,v in t.items()})
    task=Task(cfg); nat=Task(TaskConfig(**{**{k:(tuple(v) if k=='a_coords' else v) for k,v in t.items()},'lift_d':None}))
    D=task.D; d0=task.d_native; A=task.A.numpy() if task.A is not None else np.eye(d0)
    # lift-matrix properties
    okA=bool(np.allclose(A.sum(1),1) and ((A>0).sum(0)==1).all())
    wratio=float((A[A>0].reshape(-1)).max()/ (A[A>0]).min())
    # independent c_a and s on the native Sobol sample
    Xn=sobol(2**14,d0,20261201)
    with torch.no_grad(): hn=nat.h(Xn); ghn=nat.g(hn)
    std_g=ghn.std().item()
    if t['a']=='bump':
        ar=bump_formula(Xn.numpy(),t['a_coords']); c_a=std_g/ar.std(ddof=1)
    else:
        with torch.no_grad(): ar=nat._h_araw(Xn)[1].numpy()
        c_a=std_g/ar.std(ddof=1)
    top=np.sort(ghn.numpy())[::-1][:max(8,len(ghn)//10)]
    i,j=np.triu_indices(len(top),1); diff=np.abs(top[i]-top[j])
    lo,hi=1e-6,1e3
    for _ in range(80):
        mid=math.sqrt(lo*hi); e=(1/(1+np.exp(diff/mid))).mean()
        lo,hi=(lo,mid) if e>t['target_err'] else (mid,hi)
    s_me=math.sqrt(lo*hi)
    lam=t['lam']
    def parts(X):  # X numpy (n,D) -> gh, a  (my composition)
        Xt=torch.as_tensor(X,dtype=torch.double)
        with torch.no_grad():
            z=Xt@torch.as_tensor(A.T) if task.A is not None else Xt
            Y=nat.prob.outcomes(z)
            if t['held_back'] is not None:
                hb=t['held_back'] % Y.shape[-1]; keep=[k for k in range(Y.shape[-1]) if k!=hb]
                h=Y[...,keep]; held=Y[...,hb]
            else: h=Y; held=None
            gh=nat.g(h).numpy()
        if t['a']=='bump': a=lam*c_a*bump_formula(np.asarray(X)[:,:d0],t['a_coords'])
        else:
            with torch.no_grad(): a=lam*c_a*nat.prob.outcomes(Xt[:,:d0])[..., hb].numpy()
        return gh,a
    def Ume(X):
        gh,a=parts(X); return gh+a
    # U at every logged recommendation
    X=np.array([x for r in g.itertuples() for x in r.ck_x]); Ulog=np.array([u for r in g.itertuples() for u in r.ck_U])
    gh,a=parts(X); dU=np.abs(gh+a-Ulog).max()
    with torch.no_grad(): dUcode=np.abs(task.U(torch.as_tensor(X)).numpy()-Ulog).max()
    xo=np.array(r0.x_opt)[None]; gho,ao=parts(xo); u_opt_me=(gho+ao)[0]
    # try to beat the optimum: autograd through the snapshot's U from the best logged recs + cached opt + random
    def fun(z):
        x=torch.tensor(z,dtype=torch.double,requires_grad=True); u=task.U(x.unsqueeze(0)).squeeze(0); (gr,)=torch.autograd.grad(u,x); return -u.item(),-gr.numpy()
    best=np.argsort(-(gh+a))[:400]; starts=[X[k] for k in best[::40]]+[xo[0]]
    Xs=sobol(2**13,D,777).numpy(); us=Ume(Xs); starts+=[Xs[k] for k in np.argsort(-us)[:6]]
    # structured: a-coords at bump centre, rest group-constant at native g∘h optimum-ish values
    ub=-1e9; xb=None
    for x0 in starts:
        res=minimize(fun,x0,jac=True,method='L-BFGS-B',bounds=[(0,1)]*D,options={'maxiter':500,'ftol':1e-14,'gtol':1e-10})
        xr=np.clip(res.x,0,1); u=Ume(xr[None])[0]
        if u>ub: ub,xb=u,xr
    # reference levels (regret, in s units of the LOGGED s)
    s=r0.s; uo=r0.u_opt
    cen=uo-Ume(np.full((1,D),0.5))[0]; ur=Ume(Xs); 
    rng=np.random.default_rng(1); V=(rng.random((2**15,D))<0.5).astype(float)
    if D<=14:
        import itertools; V=np.array(list(itertools.product([0.,1.],repeat=D)))
    uv=Ume(V); bestV=V[np.argsort(-uv)[:16]].copy(); bu=Ume(bestV)
    if D>14:
        for _ in range(30):
            imp=False
            for jx in range(D):
                W=bestV.copy(); W[:,jx]=1-W[:,jx]; wu=Ume(W); b=wu>bu
                if b.any(): bestV[b]=W[b]; bu[b]=wu[b]; imp=True
            if not imp: break
    corner=uo-bu.max(); xc=bestV[bu.argmax()]; ghc,ac=parts(xc[None])
    # upper bounds: max gh (lam=0 optimum of this lifted task = native max g∘h since lift is onto), max a
    ref.append(dict(task_key=tk,problem=r0.problem,arm=r0.arm,lam=lam,d=r0.d,err=r0.target_err,s_log=s,s_me=s_me,c_a_log=r0.c_a,c_a_me=c_a,std_g=std_g,okA=okA,wratio=wratio,
        maxdU_formula=dU,maxdU_code=dUcode,u_opt_log=uo,u_opt_me_at_xopt=u_opt_me,u_best_found=ub,beat=ub-uo,gh_opt=gho[0],a_opt=ao[0],
        frac_bound_opt=float(((xo[0]<=1e-9)|(xo[0]>=1-1e-9)).mean()),
        centre_s=cen/s,rand_mean_s=(uo-ur).mean()/s,rand_med_s=np.median(uo-ur)/s,rand_best8192_s=(uo-ur.max())/s,sdU_s=ur.std()/s,sd_gh_s=parts(Xs)[0].std()/s,sd_a_s=parts(Xs)[1].std()/s,
        corner_me_s=corner/s,corner_log_s=r0.refs['best_corner_regret']/s,corner_gh_def_s=(gho[0]-ghc[0])/s,corner_a_def_s=(ao[0]-ac[0])/s,floor_log_s=r0.refs['bope_floor']/s,
        n_ck=len(Ulog),n_runs=len(g)))
    print({k:(round(float(v),5) if isinstance(v,(float,np.floating)) else v) for k,v in ref[-1].items() if k!="task_key"},flush=True)
    # decomposition per run
    k=0
    zo=xo@A.T if task.A is not None else xo
    S=list(t['a_coords']) if t['a']=='bump' else list(range(d0))
    rest=[q for q in range(D) if q not in S]
    for r in g.itertuples():
        n=len(r.ck_x); Xr=X[k:k+n]; 
        out[(r.dir,r.file)]=dict(gh_def=gho[0]-gh[k:k+n],a_def=ao[0]-a[k:k+n],
            frac_bound=((Xr<=1e-9)|(Xr>=1-1e-9)).mean(1),frac_bound_a=((Xr[:,S]<=1e-9)|(Xr[:,S]>=1-1e-9)).mean(1),
            dist_a=np.sqrt(((Xr[:,S]-xo[:,S])**2).mean(1)),dist_rest=np.sqrt(((Xr[:,rest]-xo[:,rest])**2).mean(1)) if rest else np.zeros(n),
            dist_z=np.sqrt((((Xr@A.T if task.A is not None else Xr)-zo)**2).mean(1)))
        k+=n
pd.DataFrame(ref).to_csv('ref_levels.csv',index=False)
pickle.dump(out,open('decomp.pkl','wb'))
