"""Independent recompute of notes/67 H1-H3 + references (review notes/72). Reads JSONs directly."""
import json, glob, os, itertools
import numpy as np
from scipy import stats
from collections import Counter
B='/pscratch/sd/i/istewart/prefbo_runs/'
CELLS=[('TRUSS25',0.891),('TRUSS25',2.27),('TRUSS72',0.747),('TRUSS72',3.4),('TRUSS120',3.58),('TRUSS120',1.03)]
ARMS={'B1':'residual_two_phase_lin','B2':'bope_then_refine','B3':'theiner_ar1_lin','R1':'residual_two_phase_trueg','R2':'theiner_ar1_trueg','R3':'fixed_weight_mobo'}
HASH={'B1':'e679bc7ecea83808','B2':'e679bc7ecea83808','R1':'e679bc7ecea83808','R3':'e679bc7ecea83808','B3':'8f7ab65da6dee973','R2':'8f7ab65da6dee973','SD':'9f44b6cd13255cf5'}
SEEDS=range(10,30)
def path(d,prob,lam,m,s):
    g=glob.glob(f'{B}{d}/{prob}_chebyshev_bump_lam{lam}_dnat_*__{m}__b100__s{s}.json'); assert len(g)==1,(d,prob,lam,m,s,g); return g[0]
def load(tag,m,d):
    R={}; R20={}; cnt=Counter(); key={}
    for ci,(p,l) in enumerate(CELLS):
        for s in SEEDS:
            j=json.load(open(path(d,p,l,m,s)))
            assert j['code_version']==HASH[tag]; assert j['cli']['method']==m and j['seed']==s and j['budget']==100
            c=j['counts'] if 'N_S' in j['counts'] else {'N_S':j['counts']['S'],'N_O':j['counts']['O'],'N_D':j['counts']['D']}
            nq=Counter(q['type'] for q in j['queries'])
            cnt[(p,c['N_S'],c['N_O'],c['N_D'],nq.get('S',0),nq.get('O',0),nq.get('D',0))]+=1
            sc=j['noise_scale_s']; R[ci,s]=j['final']['regret']/sc
            cp=[k for k in j['checkpoints'] if k['n_human']==20]
            R20[ci,s]=(cp[0]['regret']/sc) if cp else np.nan
            if tag!='R3': assert j['checkpoints'][-1]['n_human']==100
            key[ci,s]=(j['task_key'],j['u_opt'],sc)
    return R,R20,cnt,key
SD,SD20,cs,ksd=load('SD','sim_design_composite_v3','v5_truss_conf')
print('SD counts',dict(cs))
def P(D):
    return np.array([np.mean([np.mean([D[2*k,s],D[2*k+1,s]]) for k in range(3)]) for s in SEEDS])
def hl(x,conf):
    w=np.sort([(x[i]+x[j])/2 for i in range(len(x)) for j in range(i,len(x))]); n=len(x)
    # exact signed-rank critical value
    from scipy.stats import wilcoxon
    N=n*(n+1)//2
    # distribution of W+
    dist=np.zeros(N+1); dist[0]=1
    for k in range(1,n+1):
        nd=dist.copy(); nd[k:]+=dist[:-k]; dist=nd/1
    dist/=dist.sum(); cdf=np.cumsum(dist); a=(1-conf)/2
    c=int(np.max(np.where(cdf<=a)[0]))+1 if np.any(cdf<=a) else 0
    return np.median(w),w[c],w[len(w)-1-c]
res={}
for tag,m in ARMS.items():
    R,R20,cnt,k=load(tag,m,'v5_truss_simbase')
    assert all(k[x]==ksd[x] for x in k), tag
    D={x:R[x]-SD[x] for x in R}; D20={x:R20[x]-SD20[x] for x in R}
    p=P(D); p20=P(D20); n=len(p); se=p.std(ddof=1)/np.sqrt(n)
    w=stats.wilcoxon(p,alternative='two-sided',method='exact',zero_method='wilcox').pvalue
    t95=stats.t.ppf(.975,n-1)*se; t90=stats.t.ppf(.95,n-1)*se
    cellm=[np.mean([D[ci,s] for s in SEEDS]) for ci in range(6)]
    struct=[np.mean(cellm[2*k:2*k+2]) for k in range(3)]
    loso=[np.mean([struct[j] for j in range(3) if j!=k]) for k in range(3)]
    lev=np.mean([np.mean([np.mean([R[2*k+i,s] for s in SEEDS]) for i in (0,1)]) for k in range(3)])
    res[tag]=w
    print(f'\n{tag} {m} counts {dict(cnt)}')
    print(f' P={p.mean():+.3f}±{se:.3f} t95[{p.mean()-t95:+.2f},{p.mean()+t95:+.2f}] t90[{p.mean()-t90:+.2f},{p.mean()+t90:+.2f}] P>0 {np.sum(p>0)}/20 p={w:.3g} HL95 {hl(p,.95)} HL90 {hl(p,.90)}')
    print(' cells',np.round(cellm,2),'wins(SD)',[sum(D[ci,s]>0 for s in SEEDS) for ci in range(6)])
    print(' struct',np.round(struct,3),'LOSO',np.round(loso,3),'level',round(lev,2))
    print(f' n=20 P={np.nanmean(p20):+.2f}±{np.nanstd(p20,ddof=1)/np.sqrt(20):.2f} SDahead {np.sum(p20>0)}')
    if tag=='B2': pB2=p; RB2=R
    if tag=='R1': pR1=p; RR1=R
print('SD level',np.mean([np.mean([np.mean([SD[2*k+i,s] for s in SEEDS]) for i in (0,1)]) for k in range(3)]))
ps=sorted([(res[t],t) for t in ('B1','B2','B3')]); adj=[];prev=0
for i,(pv,t) in enumerate(ps):
    a=min(1,max(prev,(3-i)*pv)); prev=a; print('Holm',t,pv,a)
d=pB2-pR1; print('B2-R1',d.mean(),d.std(ddof=1)/np.sqrt(20),stats.wilcoxon(d,method='exact').pvalue)

# capped sensitivity + above-centre counts (review addition)
CEN=[11.30,14.30,12.12,17.43,16.78,12.32]  # cube-centre regret, report.txt line 368 (2 dp)
for tag in ('B1','B2','B3'):
    R,_,_,_=load(tag,ARMS[tag],'v5_truss_simbase')
    Dc={x:min(R[x],CEN[x[0]])-min(SD[x],CEN[x[0]]) for x in R}; p=P(Dc)
    cm=[np.mean([Dc[ci,s] for s in SEEDS]) for ci in range(6)]; st=[np.mean(cm[2*k:2*k+2]) for k in range(3)]
    print(tag,'capped P',round(p.mean(),3),'LOSO',[round(np.mean([st[j] for j in range(3) if j!=k]),3) for k in range(3)],
          'above-centre per cell',[sum(R[ci,s]>CEN[ci] for s in SEEDS) for ci in range(6)])
print('SD above-centre',[sum(SD[ci,s]>CEN[ci] for s in SEEDS) for ci in range(6)])
