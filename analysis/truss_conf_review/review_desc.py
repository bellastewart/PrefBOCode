import json,glob,numpy as np
B='/pscratch/sd/i/istewart/prefbo_runs/v5_truss_conf/'
ST={'de7e12':'T25','121ee4':'T25','7a4185':'T72','6c0a38':'T72','254d3c':'T120','05db47':'T120'}
R={};R20={}
for f in glob.glob(B+'*.json'):
    d=json.load(open(f)); h=f.split('_dnat_')[1][:6]; k=(h,d['method']['name'],d['seed'])
    R[k]=d['final']['regret']/d['noise_scale_s']; R20[k]=[c for c in d['checkpoints'] if c['n_human']==20][0]['regret']/d['noise_scale_s']
    if k==('6c0a38','sim_design_composite_v3_knownS',20): print('seed20 gh/a', d['final']['regret_gh']/d['noise_scale_s'], d['final']['regret_a']/d['noise_scale_s'])
S=range(10,30); sdc='sim_design_composite_v3'
best={}
for h in ST:
    m={a:np.mean([R[(h,a,s)] for s in S]) for a in ['pbo_v3','pbo_v2_beta1','pbo_v3_knownS']}; best[h]=min(m,key=m.get)
print('best',best)
def P(f):
    return np.array([np.mean([np.mean([f(h,s) for h in ST if ST[h]==st]) for st in ['T25','T72','T120']]) for s in S])
x=P(lambda h,s:R[(h,best[h],s)]-R[(h,sdc,s)]); print('vs best', x.mean(), x.std(ddof=1)/20**.5, (x>0).sum())
for h in ST: print(h, np.mean([R[(h,best[h],s)]-R[(h,sdc,s)] for s in S]), 'n20 D1', np.mean([R20[(h,'pbo_v3',s)]-R20[(h,sdc,s)] for s in S]), 'n20 D2', np.mean([R20[(h,'pbo_v2_beta1',s)]-R20[(h,sdc,s)] for s in S]))
for kind,hs in (('R',['de7e12','7a4185','254d3c']),('H',['121ee4','6c0a38','05db47'])):
    for A in ['pbo_v3','pbo_v2_beta1']:
        x=np.array([np.mean([R[(h,A,s)]-R[(h,sdc,s)] for h in hs]) for s in S]); print(kind,A,x.mean(),x.std(ddof=1)/20**.5,(x>0).sum())
print('--- exploratory: S1 components without seed 20 (NOT allowed by prereg; sensitivity only)')
from scipy import stats
S2=[s for s in S if s!=20]; K='sim_design_composite_v3_knownS'
for kind,hs in (('R',['de7e12','7a4185','254d3c']),('H',['121ee4','6c0a38','05db47'])):
    x=np.array([np.mean([R[(h,'pbo_v3_knownS',s)]-R[(h,K,s)] for h in hs]) for s in S2]); print(kind, x.mean())
for st in ['T25','T72','T120']:
    print(st, np.mean([np.mean([R[(h,'pbo_v3_knownS',s)]-R[(h,K,s)] for h in ST if ST[h]==st]) for s in S2]))
