from a2 import *
O,P,S='ours_v2_beta1','pbo_v2_beta1','sim_design_composite_v2_beta1'
print('map_failed run:',[(tid(r)[:3],r['method'],r['seed'],r['fit_status'],round(reg(r)[-1],2)) for r in B if 'map_failed' in (r['fit_status'] or {})])
for m in (O,S,'bope'):
    print(m,'runs at the simulation cap 2(d+1)+50: %d/480; N_S quartiles %s'%(sum(r['counts']['N_S']>=2*(r['d']+1)+50 for r in B if r['method']==m),np.percentile([r['counts']['N_S'] for r in B if r['method']==m],[25,50,75])))
# N_S at n=20 checkpoints
print('ours N_S by checkpoint (mean):',np.mean([r['cp_NS'] for r in B if r['method']==O],axis=0).round(1))
# limit stop association
def lim(r): return any(k.startswith('not_conv') or k=='map_failed' for k in (r['fit_status'] or {}))
d1=np.array([auc(C[(t,O)][s])-auc(C[(t,P)][s]) for t in tasks for s in range(20) if lim(C[(t,O)][s])]); d0=np.array([auc(C[(t,O)][s])-auc(C[(t,P)][s]) for t in tasks for s in range(20) if not lim(C[(t,O)][s])])
print('ours-pbo AUC | ours run with non-converged fit: n=%d %.2f±%.2f ; else n=%d %.2f±%.2f'%(len(d1),d1.mean(),d1.std(ddof=1)/len(d1)**.5,len(d0),d0.mean(),d0.std(ddof=1)/len(d0)**.5))
# drop those runs: recompute problem-level
rows=collections.defaultdict(list)
for t in tasks:
    v=[auc(C[(t,O)][s])-auc(C[(t,P)][s]) for s in range(20) if not lim(C[(t,O)][s])]; rows[t[0]].append(np.mean(v))
D=np.array([np.mean(v) for v in rows.values()]); print('T2 excluding ours runs with non-converged fits: mean %.3f, p=%.3f'%(D.mean(),wil_exact(D)))
# RE35 rescoring: shift
import os
if os.path.exists('gt_own_opt.json'):
    G=json.load(open('gt_own_opt.json')); sh={}
    for k,v in G.items():
        if v['meta'][2]=='RE35' and v['meta'][5]!=0: sh[(v['meta'][3])]=max(v['excess_s'],v['logged_excess_s'])
    print('RE35 shifts (s):',sh)
    if len(sh)==3:
        for t in [t for t in tasks if t[0]=='RE35']:
            dl=sh[t[1]]
            for m in (O,P,'pbo_eubo','oracle','bope'):
                R=np.array([reg(C[(t,m)][s]) for s in range(20)]); R2=R+dl
                n1=[(np.where(x<=1)[0][0]+1)*10 if (x<=1).any() else np.inf for x in R]; n1b=[(np.where(x<=1)[0][0]+1)*10 if (x<=1).any() else np.inf for x in R2]
                n3=[(np.where(x<=3)[0][0]+1)*10 if (x<=3).any() else np.inf for x in R]; n3b=[(np.where(x<=3)[0][0]+1)*10 if (x<=3).any() else np.inf for x in R2]
                print('  %s %-14s R100 %.2f -> %.2f ; AUC %.2f -> %.2f ; N1 changed in %d/20 seeds (median %s -> %s, censored %d -> %d); N3 changed in %d/20'%(t[1][:4],m,R[:,-1].mean(),R2[:,-1].mean(),np.minimum(R,10).mean(),np.minimum(R2,10).mean(),sum(a!=b for a,b in zip(n1,n1b)),np.median(n1),np.median(n1b),np.isinf(n1).sum(),np.isinf(n1b).sum(),sum(a!=b for a,b in zip(n3,n3b))))
            # paired N1 sign counts ours vs pbo before/after
            def sc(dl):
                a=np.array([Nt2(reg(C[(t,O)][s])+dl) for s in range(20)]); b=np.array([Nt2(reg(C[(t,P)][s])+dl) for s in range(20)]); return ((a<b).sum(),(a==b).sum(),(a>b).sum())
            Nt2=lambda x: (np.where(x<=1)[0][0]+1)*10 if (x<=1).any() else np.inf
            print('     N1 ours earlier/tie/later vs pbo: before',sc(0),'after',sc(dl))
