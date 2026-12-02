"""Log-only: what the design duels look like (true |Δ g∘h| and |Δ a| of each pair in s, pair distance), by block of 20 duels."""
import json,glob,sys
sys.path.insert(0,'/global/u2/i/istewart/prefBO/code_v5')
import numpy as np, torch
from pmpbo.task import Task, TaskConfig
T={}
for pat in sys.argv[1:]:
  for f in sorted(glob.glob(pat)):
    j=json.load(open(f)); k=json.dumps(j['task'],sort_keys=True)
    if k not in T: T[k]=Task(TaskConfig(**j['task']))
    t=T[k]; s=j['noise_scale_s']
    D=[q for q in j['queries'] if q['type']=='D']
    X1=torch.tensor([q['x1'] for q in D]).double(); X2=torch.tensor([q['x2'] for q in D]).double()
    with torch.no_grad():
        dg=((t.g(t.h(X1))-t.g(t.h(X2)))/s).abs().numpy(); da=((t.a(X1)-t.a(X2))/s).abs().numpy()
        xo=torch.tensor(j['x_opt']).double(); best=torch.minimum((t.g(t.h(xo[None]))-t.g(t.h(X1)))/s,(t.g(t.h(xo[None]))-t.g(t.h(X2)))/s).numpy()
    dist=(X1-X2).pow(2).mean(-1).sqrt().numpy(); da3=(X1[:,:3]-X2[:,:3]).abs().mean(-1).numpy()
    h=j['checkpoints'][-1]['hyper']['pref']
    print(f.split('/')[-1].split('__')[1],'seed',j['seed'],'final %.2f = %.2f + %.2f'%(j['final']['regret']/s,j['final']['regret_gh']/s,j['final']['regret_a']/s),'ls_a[:3]',np.round(h.get('ls_a',h.get('lengthscale'))[:3],2),'rest med %.2f'%np.median(h.get('ls_a',h.get('lengthscale'))[3:]),'rho',round(h.get('rho',0),2),'s2',round(h['outputscale'],1))
    for b in range(0,len(D),20):
        sl=slice(b,b+20); print('    D duels %3d-%3d: |Δgh| med %.1f  |Δa| med %.1f  frac |ΔU|>3s %.2f  rms dist %.2f  |Δx_a| %.2f  gh-deficit of better design med %.1f'%(b,b+20,np.median(dg[sl]),np.median(da[sl]),np.mean(np.abs(dg[sl]+0)+0>3) if False else np.mean((np.abs(dg[sl])>3)|(da[sl]>3)),np.median(dist[sl]),np.median(da3[sl]),np.median(best[sl])))
