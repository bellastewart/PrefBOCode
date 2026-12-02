# calibration of the simulated human: logged duel labels vs sigmoid((U(x1)-U(x2))/s) with my own U; design duels (and outcome duels: g only)
import os
for v in ("OMP_NUM_THREADS","MKL_NUM_THREADS"): os.environ[v]="1"
import json, glob, numpy as np, torch
torch.set_num_threads(1)
from gt import *
R="/pscratch/sd/i/istewart/prefbo_runs/suite_breadth/"
P=[];Lb=[];PO=[];LO=[]; tk={}
for f in sorted(glob.glob(R+"*__s[0-3].json")):
    d=json.load(open(f))
    if d['method']['name'] not in ('pbo_v2_beta1','ours_v2_beta1','pbo_eubo','bope'): continue
    key=d['task_key']
    if key not in tk: tk[key]=MyTask(d['task'],key)
    T=tk[key]
    D=[q for q in d['queries'] if q['type']=='D']
    if D:
        with torch.no_grad(): u1=T.U(torch.tensor([q['x1'] for q in D])).numpy(); u2=T.U(torch.tensor([q['x2'] for q in D])).numpy()
        P+=list(1/(1+np.exp(-(u1-u2)/T.s))); Lb+=[q['label'] for q in D]
    Oq=[q for q in d['queries'] if q['type']=='O']
    if Oq and 'y1' in Oq[0]:
        g1=my_g(d['task']['g'],torch.tensor([q['y1'] for q in Oq])).numpy(); g2=my_g(d['task']['g'],torch.tensor([q['y2'] for q in Oq])).numpy()
        PO+=list(1/(1+np.exp(-(g1-g2)/T.s))); LO+=[q['label'] for q in Oq]
    elif Oq and not PO: print('O query keys',list(Oq[0].keys()))
for nm,p,l in (('design duels',np.array(P),np.array(Lb)),('outcome duels',np.array(PO),np.array(LO))):
    if len(p)==0: continue
    print(nm,'n=%d'%len(p),'label values',np.unique(l,return_counts=True))
    for lo,hi in [(0,.1),(.1,.3),(.3,.45),(.45,.55),(.55,.7),(.7,.9),(.9,1.0001)]:
        k=(p>=lo)&(p<hi)
        if k.sum(): print('   P(x1 better) in [%.2f,%.2f): n=%6d mean p=%.3f  freq(label==1)=%.3f  freq(label==0)=%.3f'%(lo,hi,k.sum(),p[k].mean(),(l[k]==1).mean(),(l[k]==0).mean()))
