# near-duplicate check: tasks of one problem (same h, mostly same a, different g, lambda)
from a2 import *
from gt import *
import torch
O,P='ours_v2_beta1','pbo_v2_beta1'
T={t:MyTask(C[(t,O)][0]['cli'] | dict(held_back=-1,lift_seed=0),C[(t,O)][0]['task_key']) for t in tasks}
for p in sorted({t[0] for t in tasks}):
    ts=[t for t in tasks if t[0]==p]
    if len(ts)<2: continue
    X=torch.quasirandom.SobolEngine(T[ts[0]].d0,scramble=True,seed=3).draw(8192).double()
    with torch.no_grad(): U={t:T[t].U(X).numpy() for t in ts}
    print(p)
    for i in range(len(ts)):
        for j in range(i+1,len(ts)):
            a,b=ts[i],ts[j]; rho=stats.spearmanr(U[a],U[b]).statistic
            top=np.argsort(-U[a])[:410]; rt=stats.spearmanr(U[a][top],U[b][top]).statistic
            xa,xb=np.array(C[(a,O)][0]['x_opt']),np.array(C[(b,O)][0]['x_opt'])
            with torch.no_grad():
                ra=(C[(a,O)][0]['u_opt']-float(T[a].U(torch.tensor(xb)[None])[0]))/T[a].s; rb=(C[(b,O)][0]['u_opt']-float(T[b].U(torch.tensor(xa)[None])[0]))/T[b].s
            # correlation across seeds of paired ours-pbo AUC differences
            da,db=paired(a,O,P,M['AUC']),paired(b,O,P,M['AUC']); cs=np.corrcoef(da,db)[0,1]
            # same first query?
            print('   %s/%s vs %s/%s: Spearman(U) %.2f, within top 5%% of first %.2f; max|x_opt diff| %.2f; regret of other\'s optimum %.1f s / %.1f s; corr of seedwise ours-pbo AUC diffs %.2f'%(a[1][:4],a[2][:4],b[1][:4],b[2][:4],rho,rt,np.abs(xa-xb).max(),ra,rb,cs))
# effective number: ICC of task means within problem
o,df,Dp=summary(O,P,'AUC')
g=df.groupby('problem')['mean']; k=df.groupby('problem').size()
msb=((g.mean()-df['mean'].mean())**2*k).sum()/(len(k)-1); msw=((df['mean']-g.transform('mean'))**2).sum()/(len(df)-len(k)); k0=(len(df)-(k**2).sum()/len(df))/(len(k)-1)
icc=(msb-msw)/(msb+(k0-1)*msw); print('ICC(1) of task-mean AUC differences within problem: %.2f; design effect %.2f; effective n tasks %.1f of 24'%(icc,1+(k0-1)*icc,24/(1+(k0-1)*icc)))
# are the same-seed runs of different tasks of a problem sharing initial designs (seed-coupled)?
a,b=[t for t in tasks if t[0]=='RE33'][:2]
import json
print('same seed, 2 RE33 tasks, pbo first duel hash equal?', C[(a,P)][0]['hq']==C[(b,P)][0]['hq'])
