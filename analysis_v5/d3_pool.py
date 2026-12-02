"""Diagnosis step 3 (method-free): how good is the best point of a 256-point Sobol pool for g∘h (and for U), RE37 dev task."""
import sys; sys.path.insert(0,'/global/u2/i/istewart/prefBO/code_v5')
import torch, numpy as np
from pmpbo.task import Task, TaskConfig
from pmpbo.scoring import Scorer
from pmpbo.problems import sobol
for ld,lam in [(None,3.93),(20,3.14),(50,3.12)]:
    t=Task(TaskConfig(problem='RE37',a='bump',a_coords=(0,1,2),lam=lam,lift_d=ld)); sc=Scorer(t); s=t.s
    with torch.no_grad():
        xo=sc.x_opt[None]; gho=float(t.g(t.h(xo))); 
        gh,U=[],[]
        for seed in range(20):
            X=sobol(256,t.D,seed*7919+1)
            gh.append(float((gho-t.g(t.h(X))).min()/s)); U.append(float((sc.u_opt-t.U(X)).min()/s))
        c=torch.full((1,t.D),0.5,dtype=torch.double)
    print(f'RE37 bump[0,1,2] d={t.D} lam={lam}: best of 256 Sobol: g∘h deficit {np.mean(gh):.2f} s (min over 20 pools {np.min(gh):.2f}), regret {np.mean(U):.2f} s; centre regret {(sc.u_opt-float(t.U(c)))/s:.2f}; corner {sc.refs["best_corner_regret"]/s:.2f}; floor {sc.refs["bope_floor"]/s:.2f}')
