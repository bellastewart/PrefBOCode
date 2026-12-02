import json,glob,numpy as np
from scipy import stats
B='/pscratch/sd/i/istewart/prefbo_runs/v5_truss_conf/'
C={'de7e12':11.297780032056437,'7a4185':12.122697831917263,'254d3c':16.77552980708018,'121ee4':14.303815732647745,'6c0a38':17.42503130380857,'05db47':12.317944948265097}
ST={'de7e12':'T25','121ee4':'T25','7a4185':'T72','6c0a38':'T72','254d3c':'T120','05db47':'T120'}
R={}
for f in glob.glob(B+'*.json'):
    d=json.load(open(f)); h=f.split('_dnat_')[1][:6]; R[(h,d['method']['name'],d['seed'])]=d['final']['regret']/d['noise_scale_s']
arms=sorted({k[1] for k in R})
for a in arms:
    ab=[(h,s,round(R[(h,a,s)],1)) for h in C for s in range(10,30) if R[(h,a,s)]>C[h]]
    print(a,'above centre',len(ab),ab[:12])
def P(A,Bm,cap):
    out=[]
    for s in range(10,30):
        sm=[]
        for st in ['T25','T72','T120']:
            hs=[h for h in C if ST[h]==st]
            f=(lambda h,a: min(R[(h,a,s)],C[h])) if cap else (lambda h,a: R[(h,a,s)])
            sm.append(np.mean([f(h,A)-f(h,Bm) for h in hs]))
        out.append(np.mean(sm))
    return np.array(out)
for cap in (False,True):
    PS=P('pbo_v3_knownS','sim_design_composite_v3_knownS',cap)
    print('cap',cap,'PS mean',PS.mean(),'se',PS.std(ddof=1)/20**.5,'>0',(PS>0).sum(),'p',stats.wilcoxon(PS,alternative='greater',method='exact').pvalue)
    for A in ('pbo_v3','pbo_v2_beta1'):
        x=P(A,'sim_design_composite_v3',cap); print('  ',A,x.mean(),stats.wilcoxon(x,alternative='greater',method='exact').pvalue)
# cap only seed-20 collapse
