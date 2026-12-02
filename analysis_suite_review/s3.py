import sys, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from s2 import *
se=lambda v: np.std(v,ddof=1)/len(v)**.5
def slopes(c,fa):
    A=arms_of(c); xs=np.array([x for x,_ in A],float); return np.array([np.polyfit(xs,[fa(t,s) for x,t in A],1)[0] for s in range(10)])
for name,bl,fa,lab in [('B1','B_lambda',diff(O,P,auc),'ours-pbo AUC'),('B1sd','B_lambda',diff(S,P,auc),'simdes-pbo AUC'),('B1rel','B_lambda',None,''),('C1','C_da',single(O,auc),'ours AUC'),('C1x','C_da',single(X,auc),'exacth AUC'),('C1p','C_da',single(P,auc),'pbo AUC'),('C3','C_da',diff(O,P,auc),'ours-pbo AUC'),('D1','D_lift',diff(P,O+'+NS',auc),'pbo-ours+NS AUC')]:
    if fa is None: continue
    sl=[slopes(c,fa) for c in blk[bl]['chains']]; allsl=np.concatenate(sl); cm=np.array([s.mean() for s in sl])
    print('%s (%s): chain slopes %s; mean over chains %.3f, SE(pooled within) %.3f, SE(between chains) %.3f; pooled Wilcoxon over %d seed-slopes p=%.4f (exploratory)'%(name,lab,cm.round(3),cm.mean(),np.sqrt(sum(se(s)**2 for s in sl))/len(sl),se(cm),len(allsl),stats.wilcoxon(allsl).pvalue))
# B: low (x=-2,-1) vs high (0,1) arms; ours vs bope at x=-2 AUC and R20
print('B: per chain ours-pbo AUC pooled over arms:')
for c in blk['B_lambda']['chains']:
    A=arms_of(c)
    lo=np.mean([[auc(get(t,O,s))-auc(get(t,P,s)) for s in range(10)] for x,t in A[:2]],axis=0); hi=np.mean([[auc(get(t,O,s))-auc(get(t,P,s)) for s in range(10)] for x,t in A[2:]],axis=0)
    al=np.mean([[auc(get(t,O,s))-auc(get(t,P,s)) for s in range(10)] for x,t in A],axis=0)
    t0=A[0][1]; ob=np.array([auc(get(t0,O,s))-auc(get(t0,Bp,s)) for s in range(10)]); ob20=np.array([reg(get(t0,O,s))[1]-reg(get(t0,Bp,s))[1] for s in range(10)]); ob100=np.array([reg(get(t0,O,s))[-1]-reg(get(t0,Bp,s))[-1] for s in range(10)])
    print('  %-34s low-lam arms %.2f±%.2f (p=%.3f) | high-lam arms %.2f±%.2f | all 4 arms %.2f±%.2f (p=%.3f) || at x=-2 (cost %.1f s): ours-BOPE AUC %.2f±%.2f, R20 %.2f±%.2f, R100 %.2f±%.2f; BOPE R100 %.2f'%(c['id'],lo.mean(),se(lo),wil_exact(lo),hi.mean(),se(hi),al.mean(),se(al),wil_exact(al),t0['cost_s'],ob.mean(),se(ob),ob20.mean(),se(ob20),ob100.mean(),se(ob100),np.mean([reg(get(t0,Bp,s))[-1] for s in range(10)])))
print('C: per chain ours-pbo AUC pooled over 4 arms:')
for c in blk['C_da']['chains']:
    A=arms_of(c); al=np.mean([[auc(get(t,O,s))-auc(get(t,P,s)) for s in range(10)] for x,t in A],axis=0); sd=np.mean([[auc(get(t,S,s))-auc(get(t,P,s)) for s in range(10)] for x,t in A],axis=0); ex=np.mean([[auc(get(t,X,s))-auc(get(t,P,s)) for s in range(10)] for x,t in A],axis=0)
    print('  %-40s ours-pbo %.2f±%.2f (p=%.3f); simdes-pbo %.2f±%.2f (p=%.3f); exh-pbo %.2f±%.2f (p=%.3f); a_coords per arm %s'%(c['id'],al.mean(),se(al),wil_exact(al),sd.mean(),se(sd),wil_exact(sd),ex.mean(),se(ex),wil_exact(ex),[t['a_coords'] for x,t in A]))
# negative regrets in sweeps
print('negative-regret runs outside breadth:',collections.Counter((r['block'],r['problem']) for r in recs if r['block']!='suite_breadth' and min(r['cp_reg'])<0))
