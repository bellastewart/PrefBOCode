"""H-c (PBO pathologies), H-d (ours shortcuts), H-e (simulation budget) on E2."""
from common import *
import pandas as pd
pd.set_option('display.width',300); pd.set_option('display.max_rows',500)
R=[r for r in load() if r['dir'].startswith('v2_E2')]
import math
LSB=(2.5e-2,1e3)
out=[];hd=[]
for r in R:
    T=get_task(r['task']); s=T.s; d=T.D; m=SHORT.get(r['method'])
    if m in('pbo','ours','simdes'):
        X=np.array(r['ck_x']); hy=r['ck_hyper'][-1]['pref']; ls=np.array(hy.get('ls_a',hy.get('lengthscale')))
        moves=np.abs(np.diff(X,axis=0)).max(1)
        dq=r['dq']; 
        out.append(dict(dir=r['dir'][6:],problem=r['problem'],d=d,method=m,seed=r['seed'],
            frozen_steps=int((moves<1e-9).sum()), rec_is_queried=float(np.mean([any(np.allclose(x,np.array(q[0])) or np.allclose(x,np.array(q[1])) for q in dq) for x in X])),
            self_duels=sum(1 for q in dq if q[0]==q[1]), min_pair=min(np.abs(np.array(q[0])-np.array(q[1])).max() for q in dq),
            ls_at_lo=float((ls<LSB[0]*1.01).mean()), ls_at_hi=float((ls>LSB[1]*0.99).mean()), ls_min=ls.min(), ls_max=ls.max(), ls_med=np.median(ls), os=hy['outputscale'],
            fit=str({k:v for k,v in (r['fit_status'] or {}).items() if v}), rec_bound=float(((X[-1]<1e-6)|(X[-1]>1-1e-6)).mean()),
            rec_move_last=float(np.abs(X[-1]-X[-2]).mean()),
            label_err=float(np.mean([(q[2]==1)!=(T.U(torch.tensor([q[0]])).item()>T.U(torch.tensor([q[1]])).item()) for q in dq]))))
    if m in('ours','simdes') and r['sq']:
        Xs=np.array([q[0] for q in r['sq']]); init=np.array([q[2]=='sobol_init' for q in r['sq']])
        with torch.no_grad(): U=T.U(torch.tensor(Xs)).numpy()
        gh,a=parts(T,Xs); xo=np.array(r['x_opt']); gho,ao=parts(T,xo[None])
        xr=np.array(r['ck_x'][-1])
        # random-search references: best true-U of N uniform designs (same N as simulations), 200 repetitions
        rng=np.random.default_rng(r['seed']); N=len(Xs)
        Xr=torch.tensor(rng.random((200*N,d)));
        with torch.no_grad(): Ur=T.U(Xr).numpy().reshape(200,N)
        ghr,_=parts(T,Xr.numpy()); 
        hd.append(dict(dir=r['dir'][6:],problem=r['problem'],d=d,method=m,seed=r['seed'],N_S=N,n_init=int(init.sum()),
            reg=r['ck_reg'][-1]/s, best_sim_reg=(r['u_opt']-U.max())/s, best_sim_gh_part=(gho[0]-gh.max())/s, best_init_sim_gh_part=(gho[0]-gh[init].max())/s,
            rand_best_reg=float(((r['u_opt']-Ur.max(1))/s).mean()), rand_best_gh=float(((gho[0]-ghr.reshape(200,N).max(1))/s).mean()),
            rec_is_sim=bool(np.any(np.abs(Xs-xr).max(1)<1e-6)), dist_rec_nearest_sim=float(np.sqrt(((Xs-xr)**2).mean(1)).min()),
            adaptive_sims=int((~init).sum())))
o=pd.DataFrame(out); h=pd.DataFrame(hd)
o.to_csv('../tables/t6_pathology_checks.csv',index=False); h.to_csv('../tables/t6_shortcut_checks.csv',index=False)
print(o[o.dir=='NS0'].groupby(['problem','d','method']).agg(frozen=('frozen_steps','mean'),recq=('rec_is_queried','mean'),selfd=('self_duels','sum'),minpair=('min_pair','min'),ls_lo=('ls_at_lo','mean'),ls_hi=('ls_at_hi','mean'),ls_min=('ls_min','min'),ls_max=('ls_max','max'),ls_med=('ls_med','mean'),os=('os','mean'),os_max=('os','max'),recb=('rec_bound','mean'),lerr=('label_err','mean')).round(3).to_string())
print(o[o.dir=='NS0'].groupby(['problem','d','method']).fit.agg(lambda x: '; '.join(sorted(set(x)))).to_string())
print(h.groupby(['dir','problem','d','method']).mean(numeric_only=True).drop(columns='seed').round(2).to_string())
