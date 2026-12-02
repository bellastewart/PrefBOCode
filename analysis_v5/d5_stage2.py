"""Log-only + model rebuild (no method run): why is the measured part lost in stage 2?  For ours_v3_O30 at d = 50 the model
at the end of the run is rebuilt from the log; compared are  x_rec (final recommendation),  x_30 (recommendation at the end
of the 30 outcome duels = BOPE-like, g∘h-optimal)  and the hybrid  x_30 with coordinates 0-2 taken from x_rec (so the same
a as x_rec by construction, and nearly the g∘h of x_30 re-optimised over the other coordinates)."""
import json, glob, sys
sys.path.insert(0, '/global/u2/i/istewart/prefBO/code_v5')
import numpy as np, torch
torch.set_num_threads(1)
from pmpbo import models as M
from pmpbo.methods.core import maximize_fn
from d2_model import rebuild
rows=[]
for f in sorted(glob.glob(sys.argv[1])):
    j=json.load(open(f)); s=j['noise_scale_s']
    t,hm,hmean,pm,Xs,Ys,Yw,Yl,Xw,Xl=rebuild(j); D=t.D
    xo=torch.tensor(j['x_opt']).double(); xr=torch.tensor(j['final']['x_rec']).double()
    x30=torch.tensor([c['x_rec'] for c in j['checkpoints'] if c['n_human']==30][0]).double()
    # hybrid: a-coordinates of x_rec, other coordinates chosen to maximise the model's own g-part (start: x_30)
    mug=lambda X: pm.mean(M.aug_outcome(hmean(X),D),'y')
    def mug_fixed(X):
        X=torch.cat([xr[:3].expand(X.shape[0],3),X[:,3:]],-1); return mug(X)
    xh=maximize_fn(mug_fixed,D,seed=1,extra=torch.stack([x30,xr]),raw=64,restarts=4,maxiter=200); xh=torch.cat([xr[:3],xh[3:]])
    with torch.no_grad():
        gho=float(t.g(t.h(xo[None]))); ao=float(t.a(xo[None]))
        out={'seed':j['seed']}
        for name,x in [('rec',xr),('x30',x30),('hyb',xh)]:
            Z=M.aug_design(hmean(x[None]),x[None])
            out[name+'_gh']=(gho-float(t.g(t.h(x[None]))))/s; out[name+'_a']=(ao-float(t.a(x[None])))/s
            out[name+'_mu_g']=float(pm.mean(Z,'y')); out[name+'_mu_a']=float(pm.mean(Z,'a')); out[name+'_sd_a']=float(pm.var(Z,'a').sqrt())
        out['dist_hyb_rec']=float((xh-xr).pow(2).mean().sqrt())
        h=j['checkpoints'][-1]['hyper']['pref']; out['prior_sd_a']=float(np.sqrt(h['outputscale']*h['rho'])); out['ls_rest_med']=float(np.median(h['ls_a'][3:]))
    rows.append(out); print({k:(round(v,2) if isinstance(v,float) else v) for k,v in out.items()},flush=True)
print('MEAN',{k:round(float(np.mean([r[k] for r in rows])),2) for k in rows[0] if k!='seed'})
