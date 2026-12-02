"""Informativeness of BtR's outcome comparisons: |g(y1)-g(y2)|/s and disagreement with true g (review notes/72)."""
import json,glob,numpy as np
def g(Y,tau=.05,rho=.05):
    Y=np.asarray(Y); m=Y.shape[-1]; l=(1-Y)/m
    return -(tau*np.log(np.exp(l/tau).sum(-1))+rho*l.sum(-1))
B='/pscratch/sd/i/istewart/prefbo_runs/v5_truss_simbase/'
for prob in ('TRUSS25','TRUSS72','TRUSS120'):
    z=[];err=[];imp=[]
    for f in glob.glob(B+prob+'_*__bope_then_refine__*.json'):
        d=json.load(open(f)); s=d['noise_scale_s']
        for q in d['queries']:
            if q['type']!='O': continue
            dg=g(q['y1'])-g(q['y2']); z.append(abs(dg)/s); err.append((dg>0)!=(q['label']==1))
            imp.append(max(max(q['y1']),max(q['y2']))>1.1)
    print(prob,'n',len(z),'median |dg|/s',round(np.median(z),1),'frac |dg|/s>3',round(np.mean(np.array(z)>3),2),'answer disagrees with g',round(np.mean(err),3),'pairs with some y>1.1',round(np.mean(imp),2))
d=json.load(open(glob.glob(B.replace('v5_truss_simbase','v5_truss_conf')+'TRUSS72_*__sim_design_composite_v3__b100__s10.json')[0]))
print('SD D-query keys',[k for k in d['queries'][-1].keys()])
