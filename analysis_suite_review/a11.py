from a2 import *
O,P='ours_v2_beta1','pbo_v2_beta1'
for A,Bm,met in [(O,'bope','R100'),(O,P,'AUC'),(O,'pbo_eubo','R100'),(O,'pbo_eubo','AUC')]:
    o,df,Dp=summary(A,Bm,met); D=Dp.drop('RE35'); se=D.std(ddof=1)/7**.5
    print('%s-%s %s without RE35 (7 problems): mean %.3f [%.3f, %.3f], A better %d/7, exact p=%.4f'%(A,Bm,met,D.mean(),D.mean()-stats.t.ppf(.975,6)*se,D.mean()+stats.t.ppf(.975,6)*se,(D<0).sum(),wil_exact(D.values)))
o,df,Dp=summary(O,P,'AUC')
print('leave-one-problem-out mean of D_p (AUC):',{p:round(Dp.drop(p).mean(),3) for p in Dp.index})
print('without RE61 and RE33: mean %.3f, ours better %d/6, p=%.3f'%(Dp.drop(['RE61','RE33']).mean(),(Dp.drop(['RE61','RE33'])<0).sum(),wil_exact(Dp.drop(['RE61','RE33']).values)))
# median BOPE gap
o,df,Dp=summary(O,'bope','R100'); print('ours-bope R100: task median %.2f, task range [%.2f, %.2f]; problem median %.2f; problems:'%(df['mean'].median(),df['mean'].min(),df['mean'].max(),Dp.median()),Dp.round(1).to_dict())
b=np.array([np.mean([reg(C[(t,'bope')][s])[-1] for s in range(20)]) for t in tasks]); print('BOPE R100 task means: median %.2f, range %.2f..%.2f; tasks >12 s: %d ; <8 s: %d'%(np.median(b),b.min(),b.max(),(b>12).sum(),(b<8).sum()))
vb=[np.mean([all((v<=1e-9 or v>=1-1e-9) for v in C[(t,'bope')][s]['cp_x'][9]) for s in range(20)]) for t in tasks]
print('Spearman over tasks: BOPE R100 vs BOPE vertex share: %.2f'%stats.spearmanr(b,vb).statistic, 'vertex share on the 3 tasks >12 s:',[round(v,2) for v,bb in zip(vb,b) if bb>12])
