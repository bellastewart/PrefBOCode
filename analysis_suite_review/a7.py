from a2 import *
import torch
O,P,S,X='ours_v2_beta1','pbo_v2_beta1','sim_design_composite_v2_beta1','ours_v2_beta1_exacth'
o,df,Dp=summary(O,P,'AUC')
pm={p:dict(d=[meta[t]['d'] for t in tasks if t[0]==p][0],m=[meta[t]['m'] for t in tasks if t[0]==p][0],lam=np.mean([t[3] for t in tasks if t[0]==p]),sdU=np.mean([meta[t]['sdU_s'] for t in tasks if t[0]==p]),corner=np.mean([meta[t]['corner_s'] for t in tasks if t[0]==p])) for p in Dp.index}
PM=pd.DataFrame(pm).T; PM['D_AUC']=Dp; PM['D_R20']=summary(O,P,'R20')[2]; PM['D_sd_AUC']=summary(S,P,'AUC')[2]; PM['D_exh_AUC']=summary(X,P,'AUC')[2]
PM['pboAUC']=[np.mean([auc(C[(t,P)][s]) for t in tasks if t[0]==p for s in range(20)]) for p in PM.index]
PM['oursAUC']=[np.mean([auc(C[(t,O)][s]) for t in tasks if t[0]==p for s in range(20)]) for p in PM.index]
print(PM.round(2).to_string())
for cov in ['d','m','lam','sdU','corner','pboAUC']:
    for y in ['D_AUC','D_sd_AUC']:
        r=stats.spearmanr(PM[cov],PM[y]); print('problem-level Spearman %s vs %s: rho=%.2f p=%.3f (n=8)'%(y,cov,r.statistic,r.pvalue))
# task-level
df['d']=[meta[t]['d'] for t in df.task]; df['m']=[meta[t]['m'] for t in df.task]; df['lam']=[t[3] for t in df.task]; df['share']=df.lam**2/(1+df.lam**2); df['sdU']=[meta[t]['sdU_s'] for t in df.task]; df['corner']=[meta[t]['corner_s'] for t in df.task]; df['g']=[t[1] for t in df.task]; df['hb']=[t[2]=='hb' for t in df.task]
df['bd']=[np.mean([(v<1e-6 or v>1-1e-6) for v in C[(t,O)][0]['x_opt']]) for t in df.task]
for cov in ['d','m','lam','share','sdU','corner','bd']:
    r=stats.spearmanr(df[cov],-df['mean']); print('task-level Spearman saving vs %s: rho=%.2f (nominal p=%.3f, tasks not independent)'%(cov,r.statistic,r.pvalue))
print('by g:',df.groupby('g')['mean'].agg(['mean','count']).round(3).to_dict()); print('by a kind:',df.groupby('hb')['mean'].agg(['mean','count']).round(3).to_dict()); print('by d:',df.groupby('d')['mean'].agg(['mean','count']).round(3).to_dict())
# within-problem spread vs between
print('within-problem sd of task means:',df.groupby('problem')['mean'].std().round(2).to_dict())
# pooled within-problem tests for each problem: 20 seeds x tasks ; average over tasks per seed (same seed index across tasks) then t-test
print("== per-problem: seed-level mean over the problem's tasks, t-test & Wilcoxon over 20 seeds; Holm over 8")
rows=[]
for p in Dp.index:
    ts=[t for t in tasks if t[0]==p]
    for met in ['AUC','R20','R40']:
        v=np.mean([paired(t,O,P,M[met]) for t in ts],axis=0)
        rows.append(dict(problem=p,metric=met,mean=v.mean(),se=v.std(ddof=1)/20**.5,p_t=stats.ttest_1samp(v,0).pvalue,p_w=stats.wilcoxon(v).pvalue))
R=pd.DataFrame(rows)
for met in ['AUC','R20','R40']:
    r=R[R.metric==met].copy(); r['holm_w']=holm(r.p_w.values); print(r.round(4).to_string())
# power
rng=np.random.default_rng(1)
sd=Dp.std(ddof=1); print('sd of D_p (AUC)=%.3f; SE=%.3f'%(sd,sd/8**.5))
def power(delta,sd,n=8,alpha=0.05,B=4000):
    k=0
    for _ in range(B):
        x=rng.normal(delta,sd,n); k+=wil_exact(x)<=alpha
    return k/B
import functools
for alpha in (0.05,0.025):
    for dl in (0.25,0.3,0.35,0.4,0.45,0.5):
        print('alpha=%.3f delta=%.2f power(exact Wilcoxon n=8)=%.2f | t-test power=%.2f'%(alpha,dl,power(dl,sd,alpha=alpha,B=1500),1-stats.nct.cdf(stats.t.ppf(1-alpha/2,7),7,dl/(sd/8**.5))+stats.nct.cdf(-stats.t.ppf(1-alpha/2,7),7,dl/(sd/8**.5))))
# equivalence
for met in ['AUC','R20','R40','R100','AUC_early'] if 'AUC_early' in M else ['AUC','R20','R40','R100']:
    o2,_,D=summary(O,P,met); se=D.std(ddof=1)/8**.5
    print('%s: mean %.3f; 90%% CI [%.3f, %.3f]; 95%% CI [%.3f, %.3f]; smallest TOST margin at 5%%: %.2f s; 95%% prediction interval for a new problem ±%.2f'%(met,D.mean(),D.mean()-stats.t.ppf(.95,7)*se,D.mean()+stats.t.ppf(.95,7)*se,D.mean()-stats.t.ppf(.975,7)*se,D.mean()+stats.t.ppf(.975,7)*se,max(abs(D.mean()-stats.t.ppf(.95,7)*se),abs(D.mean()+stats.t.ppf(.95,7)*se)),stats.t.ppf(.975,7)*D.std(ddof=1)*(1+1/8)**.5))
# random-effects tau
se_p=[]
for p in Dp.index:
    ts=[t for t in tasks if t[0]==p]; v=np.mean([paired(t,O,P,M['AUC']) for t in ts],axis=0); se_p.append(v.std(ddof=1)/20**.5)
se_p=np.array(se_p); w=1/se_p**2; mu=(w*Dp.values).sum()/w.sum(); Q=(w*(Dp.values-mu)**2).sum(); print('problem-level Cochran Q=%.1f df=7 p=%.2g; within-problem SEs %s; DL tau=%.2f'%(Q,stats.chi2.sf(Q,7),se_p.round(2),max(0,(Q-7)/(w.sum()-(w**2).sum()/w.sum()))**.5))
# 6 untouched
D6=Dp.drop(['RE37','RE33']); print('6 untouched problems AUC: mean %.3f, ours better %d/6, p=%.3f'%(D6.mean(),(D6<0).sum(),wil_exact(D6.values)))
# N3 problem medians criterion; N_O dose
no=[];dd=[]
for t in tasks:
    for s in range(20):
        no.append(C[(t,O)][s]['counts']['N_O']); dd.append(auc(C[(t,O)][s])-auc(C[(t,S)][s]))
no=np.array(no);dd=np.array(dd)
for lo,hi in [(0,0),(1,2),(3,5),(6,10),(11,100)]:
    k=(no>=lo)&(no<=hi); print('N_O in [%d,%d]: n=%d ours-simdesign AUC %.3f±%.3f'%(lo,hi,k.sum(),dd[k].mean(),dd[k].std(ddof=1)/k.sum()**.5))
print('mean AUC ours %.2f pbo %.2f (problem means)'%(PM.oursAUC.mean(),PM.pboAUC.mean()))
