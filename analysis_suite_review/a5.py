from a2 import *
ms=['oracle','ours_v2_beta1','sim_design_composite_v2_beta1','ours_v2_beta1_exacth','sim_design_composite_v2_beta1_exacth','pbo_v2_beta1','pbo_eubo','bope']
print("== counts per method: N_S mean[min,max], N_O mean[min,max], N_D mean, human total at checkpoints ok?")
for m in ms:
    rs=[r for r in B if r['method']==m]
    ns=np.array([r['counts']['N_S'] for r in rs]); no=np.array([r['counts']['N_O'] for r in rs]); nd=np.array([r['counts']['N_D'] for r in rs])
    okc=all(all(a+b==n for a,b,n in zip(r['cp_NO'],r['cp_ND'],r['cp_n'])) for r in rs) if m!='oracle' else None
    fl=sum(1 for r in rs if (r['fit_status'] or {}).get('count',0)>0); sd=sum(r['n_selfduel'] for r in rs)
    print('%-38s NS %.1f [%d,%d]  NO %.1f [%d,%d] runs with NO=0: %d  ND %.1f  cp human ok=%s  limit-stop runs=%d selfduels=%d wall med %.0fs  jitter=%s'%(m,ns.mean(),ns.min(),ns.max(),no.mean(),no.min(),no.max(),(no==0).sum(),nd.mean(),okc,fl,sd,np.median([r['wall'] for r in rs]),sum((r['nj'] or 0) for r in rs)))
print("== N_S by d for ours / sim_design / bope (cap 2(d+1)+50)")
for m in ['ours_v2_beta1','sim_design_composite_v2_beta1','bope','oracle']:
    print(m,{d:(round(np.mean([r['counts']['N_S'] for r in B if r['method']==m and r['d']==d]),1),max(r['counts']['N_S'] for r in B if r['method']==m and r['d']==d),2*(d+1)+50) for d in (3,4,5,6,7)})
print("== ours vs sim_design identity")
O,S='ours_v2_beta1','sim_design_composite_v2_beta1'
same_all=same_q=same_cp=0; firstO=[]; pre=[]
for t in tasks:
    for s in range(20):
        a,b=C[(t,O)][s],C[(t,S)][s]
        same_all+=a['hall']==b['hall']; same_q+=a['hq']==b['hq']; same_cp+=a['cp_reg']==b['cp_reg']
        sch=a['schedule'].replace('S',''); i=sch.find('O'); firstO.append(i if i>=0 else 999)
        # how many checkpoints identical before diverging
        k=0
        for x,y in zip(a['cp_reg'],b['cp_reg']):
            if x==y: k+=1
            else: break
        pre.append(k)
firstO=np.array(firstO); pre=np.array(pre)
print('identical full query log: %d/480; identical human queries: %d; identical checkpoint regrets (all 10): %d'%(same_all,same_q,same_cp))
print('ours runs with N_O=0:',(firstO==999).sum(),'; index of first outcome duel among human queries: quartiles',np.percentile(firstO[firstO<999],[0,25,50,75,100]))
print('number of leading identical checkpoints ours vs sim_design: hist',np.bincount(pre,minlength=11))
no=np.array([C[(t,O)][s]['counts']['N_O'] for t in tasks for s in range(20)]); print('N_O ours: mean %.2f median %d max %d; share of human budget %.1f%%; hist(0..10+)'%(no.mean(),np.median(no),no.max(),no.mean()),np.bincount(np.minimum(no,10)))
print('N_O by problem',{p:round(np.mean([C[(t,O)][s]['counts']['N_O'] for t in tasks if t[0]==p for s in range(20)]),1) for p in sorted({t[0] for t in tasks})})
# when are outcome duels asked (position)
pos=[]
for t in tasks:
    for s in range(20):
        sch=C[(t,O)][s]['schedule'].replace('S',''); pos+= [i for i,c in enumerate(sch) if c=='O']
print('positions of O among human queries: share in first 10 / 20 / 40:',np.mean(np.array(pos)<10).round(2),np.mean(np.array(pos)<20).round(2),np.mean(np.array(pos)<40).round(2))
# seeds: same initial designs across methods? first D duel of pbo vs ours same seed
t=tasks[0]; print('first human query type & x1 (ours / sd / pbo):',[ (C[(t,m)][0]['schedule'][:12]) for m in (O,S,'pbo_v2_beta1')])
print("== corner share: recommendations with ALL coords in {0,1}; and share of coords on boundary, at n=20 and n=100")
def corner(x): x=np.array(x); return bool(np.all((x<=1e-9)|(x>=1-1e-9)))
def bfrac(x): x=np.array(x); return np.mean((x<=1e-9)|(x>=1-1e-9))
for m in ms:
    rs=[r for r in B if r['method']==m]
    print('%-38s vertex@20 %.3f vertex@100 %.3f | bdry-coord frac @20 %.2f @100 %.2f'%(m,np.mean([corner(r['cp_x'][1]) for r in rs]),np.mean([corner(r['cp_x'][9]) for r in rs]),np.mean([bfrac(r['cp_x'][1]) for r in rs]),np.mean([bfrac(r['cp_x'][9]) for r in rs])))
print('x_opt boundary-coord frac per task & best-corner regret (s) from logs refs:')
for t in tasks:
    r=C[(t,'oracle')][0]; xo=np.array(r['x_opt']); 
    print('  %-28s xopt bdry %d/%d corner %.1f s  (frozen %.1f) bope_floor %.2f s | vertex share@100 ours %.2f pbo %.2f eubo %.2f'%('/'.join(map(str,t[:3])),((xo<=1e-6)|(xo>=1-1e-6)).sum(),len(xo),r['refs']['best_corner_regret']/r['s'],meta[t]['corner_s'],r['refs']['bope_floor']/r['s'],*[np.mean([corner(C[(t,m)][s]['cp_x'][9]) for s in range(20)]) for m in (O,'pbo_v2_beta1','pbo_eubo')]))
