# (a) recompute U at every logged recommendation; (b) max U over all logged designs vs u_opt
import json, glob, sys, numpy as np, torch, collections
from gt import *
R="/pscratch/sd/i/istewart/prefbo_runs/"
tk={}; maxdev=0; nrec=0; best=collections.defaultdict(lambda:(-1e9,None)); uo={}; devs=collections.Counter()
for blk in ["suite_breadth","suite_lam","suite_da","suite_lift","suite_lift_NS10d","suite_repl"]:
    for f in sorted(glob.glob(R+blk+"/*.json")):
        d=json.load(open(f)); key=d['task_key']+'|'+str(d['task']['lift_d'])
        if key not in tk: tk[key]=MyTask(d['task'],d['task_key']); uo[key]=(d['u_opt'],d['noise_scale_s'],d['task']['problem'],d['task']['g'],d['task']['a'],d['task']['lam'],d['task']['lift_d'],d['x_opt'])
        T=tk[key]; assert abs(T.s-d['noise_scale_s'])<1e-12
        X=[c['x_rec'] for c in d['checkpoints']]; Ul=np.array([c['U_rec'] for c in d['checkpoints']]); rl=np.array([c['regret'] for c in d['checkpoints']])
        Q=[]
        for q in d['queries']:
            if q['type']=='S': Q.append(q['x'])
            elif 'x1' in q: Q+= [q['x1'],q['x2']]
        with torch.no_grad():
            U=T.U(torch.tensor(X+Q)).numpy()
        dev=np.abs(U[:len(X)]-Ul).max()/T.s; dev2=np.abs((d['u_opt']-U[:len(X)])-rl).max()/T.s
        nrec+=len(X); 
        if max(dev,dev2)>1e-6: devs[(blk,d['method']['name'])]+=1
        maxdev=max(maxdev,dev,dev2)
        i=U.argmax()
        if U[i]>best[key][0]: best[key]=(U[i],(X+Q)[i],d['method']['name'],blk)
    print(blk,'done; max |U_mine-U_logged|/s so far %.2e over %d recs; runs with dev>1e-6 s: %s'%(maxdev,nrec,dict(devs)),flush=True)
out={}
print("tasks whose cached optimum is beaten by a logged design (excess in s):")
for k,(u,x,m,blk) in best.items():
    ex=(u-uo[k][0])/uo[k][1]; out[k]=dict(excess_s=ex,x=x,method=m,block=blk,meta=uo[k][:7],u_opt=uo[k][0],s=uo[k][1],x_opt=uo[k][7])
    if ex>0.001: print('  %s %s %s lam=%s lift=%s: +%.3f s by %s (%s)'%(*uo[k][2:7],ex,m,blk))
json.dump(out,open('gt_logged_best.json','w'),indent=1)
