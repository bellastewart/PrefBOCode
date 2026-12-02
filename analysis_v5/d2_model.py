"""Diagnosis step 2: rebuild ours_v2_beta1's FINAL model from its log (simulations, duels, fitted hyperparameters) and ask
what limits the g∘h part: optimiser, g-hat, h-hat. No method is rerun. Deficits in s relative to g∘h(x*) (x* = U optimum)."""
import json, glob, sys, math
sys.path.insert(0, '/global/u2/i/istewart/prefBO/code_v5')
import numpy as np, torch
torch.set_num_threads(1)
from pmpbo.task import Task, TaskConfig
from pmpbo import models as M, laplace as LP
from pmpbo.problems import sobol
from pmpbo.methods.core import maximize_fn
R='/pscratch/sd/i/istewart/prefbo_runs/'
def rebuild(j):
    t=Task(TaskConfig(**j['task'])); D,m=t.D,t.m
    qs=j['queries']
    Xs=torch.tensor([q['x'] for q in qs if q['type']=='S']).double(); Ys=torch.tensor([q['y'] for q in qs if q['type']=='S']).double()
    hm=M.fit_outcome_model(Xs,Ys)
    hmean=lambda X: M.h_mean(hm,X)
    O=[q for q in qs if q['type']=='O']; Dq=[q for q in qs if q['type']=='D']
    w=lambda q,a,b: (q[a],q[b]) if q['label']==1 else (q[b],q[a])
    Yw=torch.tensor([w(q,'y1','y2')[0] for q in O]).double().reshape(-1,m); Yl=torch.tensor([w(q,'y1','y2')[1] for q in O]).double().reshape(-1,m)
    Xw=torch.tensor([w(q,'x1','x2')[0] for q in Dq]).double(); Xl=torch.tensor([w(q,'x1','x2')[1] for q in Dq]).double()
    with torch.no_grad():
        Zw=torch.cat([M.aug_outcome(Yw,D),M.aug_design(hmean(Xw),Xw)]); Zl=torch.cat([M.aug_outcome(Yl,D),M.aug_design(hmean(Xl),Xl)])
    h=j['checkpoints'][-1]['hyper']['pref']
    th=torch.tensor([h['outputscale'],h['rho']]+h['ls_y']+h['ls_a']).double().log()
    pm=LP.PairModel(LP.Kern('joint',m=m,D=D),Zw,Zl,theta=th)
    return t,hm,hmean,pm,Xs,Ys,Yw,Yl,Xw,Xl
def run(dirpat,nseed=5):
    rows=[]
    for f in sorted(glob.glob(R+dirpat))[:nseed]:
        j=json.load(open(f)); s=j['noise_scale_s']
        t,hm,hmean,pm,Xs,Ys,Yw,Yl,Xw,Xl=rebuild(j); D,m=t.D,t.m
        xo=torch.tensor(j['x_opt']).double(); xr=torch.tensor(j['final']['x_rec']).double()
        jb=json.load(open(f.replace('ours_v2_beta1','bope'))); xb=torch.tensor(jb['final']['x_rec']).double()
        with torch.no_grad(): gho=float(t.g(t.h(xo[None]))); ao=float(t.a(xo[None]))
        gd=lambda x: (gho-float(t.g(t.h(x[None]))))/s
        ad=lambda x: (ao-float(t.a(x[None])))/s
        mu=lambda X: pm.mean(M.aug_design(hmean(X),X))
        mug=lambda X: pm.mean(M.aug_outcome(hmean(X),D),'y')
        mug_true_h=lambda X: pm.mean(M.aug_outcome(t.h(X),D),'y')
        g_hhat=lambda X: t.g(hmean(X))/s
        with torch.no_grad():
            chk=float(mu(xr[None])-mu(xo[None]))
        grp=(t.A>0).double().argmax(0) if t.A is not None else torch.arange(D)
        extra=torch.cat([xo[None],xr[None],xb[None],sobol(256,t.d_native,5)[:,grp]])
        big=lambda fn,ex=extra: maximize_fn(fn,D,seed=1,extra=ex,raw=2048,restarts=24,maxiter=400)
        x_mu=big(mu); x_mu_noxo=big(mu,extra[1:2])
        x_g=big(mug); x_gt=big(mug_true_h); x_hh=big(g_hhat)
        # region of the data: g∘h deficit of duel designs, range of outcomes seen in duels vs outcome at x*
        with torch.no_grad():
            Yd=t.h(torch.cat([Xw,Xl])); yo=t.h(xo[None])[0]
            dist_y=float((torch.cat([Yd,Yw,Yl])-yo).norm(dim=-1).min()); ls_y=np.array(j['checkpoints'][-1]['hyper']['pref']['ls_y'])
            rm_h_opt=float((hmean(xo[None])-t.h(xo[None])).abs().max()); 
            vstar=float(pm.var(M.aug_design(hmean(xo[None]),xo[None])).sqrt()); vrec=float(pm.var(M.aug_design(hmean(xr[None]),xr[None])).sqrt())
        rows.append(dict(seed=j['seed'],rec_gh=gd(xr),rec_a=ad(xr),mu_rec_minus_mu_opt=chk,sd_opt=vstar,sd_rec=vrec,
            reopt_gh=gd(x_mu),reopt_a=ad(x_mu),reopt_noxo_gh=gd(x_mu_noxo),reopt_noxo_a=ad(x_mu_noxo),
            argmax_ghat_hhat=gd(x_g),argmax_ghat_trueh=gd(x_gt),argmax_trueg_hhat=gd(x_hh),bope_gh=gd(xb),
            min_dist_y_to_opt=dist_y,ls_y=float(ls_y.mean()),abs_err_hhat_at_opt=rm_h_opt,NO=len(Yw),ND=len(Xw),NS=len(Xs)))
        print(dirpat.split('/')[-1][:45],{k:(round(v,2) if isinstance(v,float) else v) for k,v in rows[-1].items()},flush=True)
    print('MEAN',dirpat,{k:round(float(np.mean([r[k] for r in rows])),2) for k in rows[0] if k!='seed'},flush=True)
if __name__ == "__main__":
    for p in sys.argv[1:]: run(p)
