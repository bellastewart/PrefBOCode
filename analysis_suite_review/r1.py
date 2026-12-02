from common import *
import pandas as pd
RP=block('suite_repl'); BR=block('suite_breadth')
r=[x for x in RP if x['method']=='pbo_restricted_ts'][0]
print(r['cp_extra'][3], r['keys'], r['counts'], r['schedule'][:30], r['final'])
print({k:v for k,v in r['method_cfg'].items()})
idx={}
for x in RP+BR: idx[(x['problem'],x['g'],x['lam'],x['method'],x['seed'])]=x
tasks=[('RE41','chebyshev',5.2),('RE42','target_then_min',1.3),('RE61','chebyshev',2.76),('RE35','chebyshev',1.09)]
def regf(x): return np.array([c.get('regret_free',np.nan) for c in x['cp_extra']])/x['s']
se=lambda v: np.std(v,ddof=1)/len(v)**.5
for (p,g,lm) in tasks:
  for lam in (0.0,lm):
    print('\n== %s %s lam=%s'%(p,g,lam))
    cur={}
    for m in ['pbo_restricted_ts','pbo_v2_beta1','pbo_eubo','ours_v2_beta1','bope']:
        rs=[idx.get((p,g,lam,m,s)) for s in range(10)]
        if any(x is None for x in rs): print('  ',m,'MISSING',sum(x is None for x in rs)); continue
        A=np.array([reg(x) for x in rs]); cur[m]=A
        print('  %-20s mean R@10..100: %s | R100 %.2f±%.2f | N_S %.0f N_O %.0f N_D %.0f | code %s'%(m,np.round(A.mean(0),2),A[:,-1].mean(),se(A[:,-1]),np.mean([x['counts']['N_S'] for x in rs]),np.mean([x['counts']['N_O'] for x in rs]),np.mean([x['counts']['N_D'] for x in rs]),{x['code'][:6] for x in rs}))
        if m=='pbo_restricted_ts':
            F=np.array([regf(x) for x in rs]); cur['free']=F
            print('  %-20s mean R@10..100: %s | R100 %.2f±%.2f'%('  [free rec]',np.round(F.mean(0),2),F[:,-1].mean(),se(F[:,-1])))
    R=cur['pbo_restricted_ts']; P=cur['pbo_v2_beta1']
    for lab,RR in (('restricted',R),('free',cur['free'])):
        m40,m100=RR[:,3].mean(),RR[:,-1].mean()
        crit1=(m100>3) and (P[:,-1].mean()<1); crit2=(m100>3) and ((m40-m100)/m40<0.2)
        print('  plateau[%s]: R40 %.2f R100 %.2f drop %.0f%% ; pbo_v2 R100 %.2f -> criterion1 %s criterion2 %s'%(lab,m40,m100,100*(m40-m100)/m40,P[:,-1].mean(),crit1,crit2))
    for m in ['pbo_v2_beta1','pbo_eubo','ours_v2_beta1','bope']:
        if m in cur:
            d=R[:,-1]-cur[m][:,-1]; da=np.minimum(R,10).mean(1)-np.minimum(cur[m],10).mean(1); df=cur['free'][:,-1]-cur[m][:,-1]
            print('   restricted - %-14s R100 %.2f±%.2f (restr better %d/10) | AUC %.2f±%.2f | free-rec R100 %.2f±%.2f'%(m,d.mean(),se(d),(d<0).sum(),da.mean(),se(da),df.mean(),se(df)))
    if lam==0:
        for A_,B_ in [('ours_v2_beta1','pbo_v2_beta1'),('ours_v2_beta1','bope'),('pbo_v2_beta1','bope'),('ours_v2_beta1','pbo_eubo')]:
            d=cur[A_][:,-1]-cur[B_][:,-1]; da=np.minimum(cur[A_],10).mean(1)-np.minimum(cur[B_],10).mean(1); d2=cur[A_][:,1]-cur[B_][:,1]
            print('   lam0: %s - %s: R100 %.2f±%.2f AUC %.2f±%.2f R20 %.2f±%.2f'%(A_,B_,d.mean(),se(d),da.mean(),se(da),d2.mean(),se(d2)))
        x=idx[(p,g,0.0,'bope',0)]; print('   lam0 refs: best corner %.2f s, bope_floor %.3f s; xopt bdry coords %d/%d'%(x['refs']['best_corner_regret']/x['s'],x['refs']['bope_floor']/x['s'],sum(1 for v in x['x_opt'] if v<1e-6 or v>1-1e-6),len(x['x_opt'])))
