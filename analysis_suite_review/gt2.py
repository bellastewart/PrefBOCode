# own optimiser (single thread): Sobol 2^14 screen -> 10 best + cached x_opt + best logged design -> bounded L-BFGS-B (numeric gradients) -> Nelder-Mead polish
import os
for v in ("OMP_NUM_THREADS","MKL_NUM_THREADS","OPENBLAS_NUM_THREADS"): os.environ[v]="1"
import json, numpy as np, torch, sys
torch.set_num_threads(1)
from scipy.optimize import minimize
from gt import *
L=json.load(open('gt_logged_best.json'))
res={}
items=sorted(L.items(),key=lambda kv:(kv[1]["meta"][6] or 0, kv[1]["meta"][2]!="RE35"))
for key,e in items:
    prob_,g,a,lam,lift=e['meta'][2:7]
    task=dict(problem=prob_,g=g,a=a,lam=lam,lift_d=lift,lift_seed=0,held_back=-1,a_coords=json.loads(key.split('|lam=')[0])['a_coords'])
    T=MyTask(task,key.rsplit('|',1)[0]); D=lift or T.d0
    def f(x):
        with torch.no_grad(): return -float(T.U(torch.tensor(np.clip(x,0,1))[None])[0])
    X=torch.quasirandom.SobolEngine(D,scramble=True,seed=7).draw(2**14).double()
    with torch.no_grad(): U=T.U(X).numpy()
    starts=[X[i].numpy() for i in np.argsort(-U)[:10]]+[np.array(e['x_opt'],float),np.array(e['x'],float)]
    best=(1e9,None)
    for x0 in starts:
        r=minimize(f,x0,method='L-BFGS-B',bounds=[(0,1)]*D,options=dict(maxiter=200,ftol=1e-14,gtol=1e-10))
        if r.fun<best[0]: best=(r.fun,r.x)
    r=minimize(f,best[1],method='Nelder-Mead',bounds=[(0,1)]*D,options=dict(maxiter=3000,xatol=1e-9,fatol=1e-13))
    if r.fun<best[0]: best=(r.fun,r.x)
    ex=(-best[0]-e['u_opt'])/e['s']; xo=np.array(e['x_opt'])
    res[key]=dict(excess_s=ex,x=np.clip(best[1],0,1).tolist(),dist=float(np.abs(best[1]-xo).max()),meta=e['meta'],logged_excess_s=e['excess_s'])
    print('%-5s %-16s %-9s lam=%-6s lift=%-4s my-opt minus cached = %+.4f s (max|dx| %.3f); logged-best excess %+.4f s; U(x_opt)-u_opt=%.1e s'%(prob_,g,a,lam,lift,ex,res[key]['dist'],e['excess_s'],(-f(xo)-e['u_opt'])/e['s']),flush=True)
    json.dump(res,open('gt_own_opt.json','w'),indent=1)
