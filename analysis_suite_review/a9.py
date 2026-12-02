from a2 import *
P=pd.read_csv('../suite/analysis_breadth/paired.csv'); mx=0; n=0
key={meta[t]['key']:t for t in tasks}
for _,r in P.iterrows():
    t=key[r.task_key]
    for met,col in [('R20','R20'),('R40','R40'),('R60','R60'),('R100','R100'),('AUC','AUC')]:
        d=paired(t,r.A,r.B,M[met]); mx=max(mx,abs(d.mean()-r[col+'_diff_mean']),abs(d.std(ddof=1)/20**.5-r[col+'_diff_se'])); n+=1
        assert (d<0).sum()==r[col+'_A_better']
    # N1/N3 counts
    for tau in (1,3):
        a=np.array([Nt(C[(t,r.A)][s],tau) for s in range(20)]); b=np.array([Nt(C[(t,r.B)][s],tau) for s in range(20)])
        assert ((a<b).sum(),(a==b).sum(),(a>b).sum())==(r['N%d_A_earlier'%tau],r['N%d_tie'%tau],r['N%d_A_later'%tau]),(t,r.A,r.B)
print('paired.csv: %d rows, %d mean/SE cells compared, max abs deviation %.2e; all better-counts and N1/N3 sign counts identical'%(len(P),n,mx))
X=pd.read_csv('../suite/analysis_breadth/cross_task.csv'); mx=0;k=0
for _,r in X.iterrows():
    if r.metric in ('R20','R40','R60','R100','AUC'):
        o,_,_=summary(r.A,r.B,r.metric); mx=max(mx,abs(o['mean']-r.mean_over_problems),abs(o['p']-r.wilcoxon_p_problems),abs(o['lo']-r.ci_lo)); k+=1
print('cross_task.csv: %d rows compared (R/AUC metrics), max abs deviation (mean, CI, exact p) %.2e'%(k,mx))
# N3 problem medians criterion (P2): problem medians of per-task median differences
O,Pm='ours_v2_beta1','pbo_v2_beta1'
for tau in (1,3):
    dm={}
    for t in tasks:
        a=np.median([min(Nt(C[(t,O)][s],tau),110) for s in range(20)]); b=np.median([min(Nt(C[(t,Pm)][s],tau),110) for s in range(20)]); dm.setdefault(t[0],[]).append(a-b)
    pmed={p:float(np.median(v)) for p,v in dm.items()}; print('N%d: problem medians of task median differences (ours - pbo):'%tau,pmed,'ours smaller on',sum(v<0 for v in pmed.values()),'/8')
