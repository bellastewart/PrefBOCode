from a2 import *
print(collections.Counter(str(sorted((r['fit_status'] or {}).keys())) for r in B))
ex=[r for r in B if r['fit_status'] and len(r['fit_status'])>2][:3]
for r in ex: print(r['method'],r['fit_status'])
def lim(r):
    fs=r['fit_status'] or {}; return sum(v for k,v in fs.items() if k not in('count','ok'))
print('runs with non-ok status:',sum(lim(r)>0 for r in B), collections.Counter(r['method'] for r in B if lim(r)>0))
print('by problem',collections.Counter(r['problem'] for r in B if lim(r)>0))
# is limit-stop associated with ours-pbo diff? compare ours runs w/ and w/o limit stops within task
O,P='ours_v2_beta1','pbo_v2_beta1'
d1=[];d0=[]
for t in tasks:
    for s in range(20):
        a=C[(t,O)][s]; dd=auc(a)-auc(C[(t,P)][s]); (d1 if lim(a)>0 else d0).append(dd)
print('ours-pbo AUC when ours run has limit stops: n=%d mean %.3f ; without: n=%d mean %.3f'%(len(d1),np.mean(d1) if d1 else np.nan,len(d0),np.mean(d0)))
# P1 magnitude criterion
print("== P1 magnitude: BOPE mean R100 within [cost_min-2, cost_max+2] and ours R100 < 3")
ok=0
for t in tasks:
    b=np.array([reg(C[(t,'bope')][s])[-1] for s in range(20)]); o=np.mean([reg(C[(t,O)][s])[-1] for s in range(20)])
    lo,hi=meta[t]['cost_min_s']-2,meta[t]['cost_max_s']+2; good=(lo<=b.mean()<=hi) and o<3; ok+=good
    d=np.array([reg(C[(t,O)][s])[-1]-reg(C[(t,'bope')][s])[-1] for s in range(20)])
    print('  %-28s BOPE R100 %.2f (sd %.2f, min %.2f max %.2f; #seeds==floor %d) range[%.1f,%.1f] ours %.2f  diff %.2f±%.2f  bope-ours<3:%s 2SE:%s crit=%s'%('/'.join(map(str,t[:3])),b.mean(),b.std(ddof=1),b.min(),b.max(),np.sum(abs(b-C[(t,"bope")][0]['refs']['bope_floor']/C[(t,"bope")][0]['s'])<0.05),lo+2,hi-2,o,d.mean(),d.std(ddof=1)/20**.5,(-d.mean())<3,d.mean()+2*d.std(ddof=1)/20**.5<0,good))
print('magnitude criterion holds on',ok,'/24')
# BOPE: N_O 100 -> bope uses 100 outcome duels. BOPE early: regret at 10
print('bope seeds-level wins vs ours at R100:',sum(reg(C[(t,"bope")][s])[-1]<reg(C[(t,O)][s])[-1] for t in tasks for s in range(20)),'/480')
# outliers in N_O
big=[(tid(r)[:3],r['seed'],r['counts']) for r in B if r['method']==O and r['counts']['N_O']>20]; print('ours runs with N_O>20:',len(big),big[:8])
