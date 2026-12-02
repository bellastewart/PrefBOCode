from a2 import *
pd.set_option('display.width',250); pd.set_option('display.max_rows',500)
O,P='ours_v2_beta1','pbo_v2_beta1'
# per-task tests ours - pbo, AUC and R20, R100 ; exact Wilcoxon signed-rank over 20 seeds (scipy exact), t-test; Holm over 24
for A,Bm in [(O,P),('sim_design_composite_v2_beta1',P),('ours_v2_beta1_exacth',P),(O,'pbo_eubo'),(O,'sim_design_composite_v2_beta1')]:
  for met in ['AUC','R20','R40','R100']:
    rows=[]
    for t in tasks:
        d=paired(t,A,Bm,M[met]); 
        pw=stats.wilcoxon(d).pvalue; pt=stats.ttest_1samp(d,0).pvalue
        rows.append(dict(task='%s/%s/%s'%(t[0],t[1][:4],t[2][:4]),lam=t[3],d=meta[t]['d'],m=meta[t]['m'],mean=d.mean(),se=d.std(ddof=1)/20**.5,nA=(d<0).sum(),pw=pw,pt=pt))
    df=pd.DataFrame(rows); df['holm_w']=holm(df.pw.values); df['holm_t']=holm(df.pt.values)
    print('\n###',A,'-',Bm,met); 
    if met in('AUC','R20') or (Bm=='pbo_eubo'): print(df.round(3).to_string())
    sig=df[df.holm_w<0.05]; print('Holm-significant (Wilcoxon):',[(r.task,round(r['mean'],2)) for _,r in sig.iterrows()]); 
    sig=df[df.holm_t<0.05]; print('Holm-significant (t):',[(r.task,round(r['mean'],2)) for _,r in sig.iterrows()])
    # heterogeneity: Cochran Q over tasks & over problems
    w=1/df.se**2; mu=(w*df['mean']).sum()/w.sum(); Q=(w*(df['mean']-mu)**2).sum(); print('Cochran Q tasks=%.1f df=23 p=%.2g ; I2=%.0f%%'%(Q,stats.chi2.sf(Q,23),100*max(0,(Q-23)/Q)))
    df.to_csv('pertask_%s_minus_%s_%s.csv'%(A,Bm,met),index=False)
