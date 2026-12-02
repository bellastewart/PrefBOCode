from a2 import *
ms=['oracle','ours_v2_beta1','sim_design_composite_v2_beta1','ours_v2_beta1_exacth','sim_design_composite_v2_beta1_exacth','pbo_v2_beta1','pbo_eubo','bope']
print("== mean regret curve (s), mean over 8 problems of task means")
cur={}
for m in ms:
    pt={t:np.mean([reg(C[(t,m)][s]) for s in range(20)],axis=0) for t in tasks}
    pp=pd.DataFrame(pt).T.groupby(lambda t:t[0]).mean(); cur[m]=pt
    print('%-40s'%m,np.round(pp.mean().values,2))
print("== median over all 480 runs")
for m in ms: print('%-40s'%m,np.round(np.median([reg(r) for r in B if r['method']==m],axis=0),2))
print("== fraction of runs with regret<=1 s at each checkpoint")
for m in ms: print('%-40s'%m,np.round(np.mean([reg(r)<=1 for r in B if r['method']==m],axis=0),2))
print("== fraction <=3 s")
for m in ms: print('%-40s'%m,np.round(np.mean([reg(r)<=3 for r in B if r['method']==m],axis=0),2))
print("== per task: first checkpoint at which MEAN regret <=1 s (ours, simdesign, pbo_v2, eubo); and N1 median/censored")
rows=[]
for t in tasks:
    row=dict(task='%s/%s/%s'%(t[0],t[1][:4],t[2][:4]))
    for m,k in [('ours_v2_beta1','ours'),('sim_design_composite_v2_beta1','sd'),('pbo_v2_beta1','pbo'),('pbo_eubo','eubo')]:
        c=cur[m][t]; i=np.where(c<=1)[0]; row[k+'_n1mean']=(i[0]+1)*10 if len(i) else 999
        n1=np.array([Nt(C[(t,m)][s],1) for s in range(20)]); row[k+'_N1med']=np.median(n1); row[k+'_cens']=np.isinf(n1).sum()
        row[k+'_R40']=c[3]; row[k+'_R100']=c[9]
    rows.append(row)
df=pd.DataFrame(rows); print(df.round(2).to_string())
print('tasks where ours & pbo mean<=1 by 40:',((df.ours_n1mean<=40)&(df.pbo_n1mean<=40)).sum(), ' by 50:',((df.ours_n1mean<=50)&(df.pbo_n1mean<=50)).sum(),' by 60:',((df.ours_n1mean<=60)&(df.pbo_n1mean<=60)).sum())
# share of AUC difference variance / where is the signal: early-AUC (10..40) vs late (50..100)
M['AUC_early']=lambda r: np.minimum(reg(r),10)[:4].mean(); M['AUC_late']=lambda r: np.minimum(reg(r),10)[4:].mean()
M['AUC_nocap']=lambda r: reg(r).mean(); M['AUC_10_30']=lambda r: np.minimum(reg(r),10)[:3].mean(); M['logR100']=lambda r: np.log10(max(reg(r)[-1],1e-3))
for A,Bm in [('ours_v2_beta1','pbo_v2_beta1'),('sim_design_composite_v2_beta1','pbo_v2_beta1'),('ours_v2_beta1','pbo_eubo'),('pbo_v2_beta1','pbo_eubo')]:
  for met in ['AUC_early','AUC_10_30','AUC_late','AUC_nocap','logR100']:
    o,df2,Dp=summary(A,Bm,met); print(A,'-',Bm,met,'mean %.3f [%.3f,%.3f] probs A better %d/8 p=%.4f'%(o['mean'],o['lo'],o['hi'],o['nprob_A'],o['p']), Dp.round(2).to_dict())
# capped fraction
print('share of ours/pbo checkpoints capped at 10:',np.mean([reg(r)>10 for r in B if r['method'] in('ours_v2_beta1','pbo_v2_beta1')],axis=0).round(3))
# N1 problem-level with censoring → sign counts pooled
for A,Bm in [('ours_v2_beta1','pbo_v2_beta1'),('ours_v2_beta1','pbo_eubo')]:
  for tau in (1,3):
    e=l=ti=0
    for t in tasks:
        for s in range(20):
            a,b=Nt(C[(t,A)][s],tau),Nt(C[(t,Bm)][s],tau); e+=a<b; l+=a>b; ti+=a==b
    print(A,Bm,'N%d earlier/tie/later over 480 pairs'%tau,e,ti,l)
