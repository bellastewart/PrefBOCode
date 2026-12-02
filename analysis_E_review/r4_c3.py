from rv import *
df=load(); I=Idx(df)
O='ours_v2_beta1';P='pbo_v2_beta1';X='ours_v2_beta1_exacth';SD='sim_design_composite_v2_beta1';SX=SD+'_exacth';E='pbo_eubo'
print("=== E2: ours[NS arm] - PBO v2[default], regret@60 in s; 16 cells ===")
rows=[]
for prob in ('RE37','RE33'):
    for d,nss in ((10,(-1,100,300)),(20,(-1,200,600)),(50,(-1,500))):
        cB=('v2_E2_dim_NS0',prob,'bump[0,1,2,3]',1.0,d,0.3,60,-1,1.0)
        for ns in nss:
            cA=('v2_E2_dim_NS%d'%max(ns,0),prob,'bump[0,1,2,3]',1.0,d,0.3,60,ns,1.0)
            seeds,ra,rb=I.pair(cA,O,cB,P,60); s=df[df.cell==cB].s.iloc[0]; st=pstats((ra-rb)/s); st.update(prob=prob,d=d,ns=ns,ours=ra.mean()/s,pbo=rb.mean()/s,ours_med=np.median(ra)/s,pbo_med=np.median(rb)/s); rows.append(st)
R=pd.DataFrame(rows)
for k in ('p_t','p_wilc','p_sign','p_perm'): R['holm_'+k]=holm(R[k].values)
pd.set_option('display.width',300)
print(R[['prob','d','ns','n','ours','pbo','ours_med','pbo_med','mean','se','median','t','p_t','holm_p_t','p_wilc','holm_p_wilc','p_sign','holm_p_sign','p_perm','holm_p_perm','neg','pos','shapiro','loo_min','loo_max']].to_string(float_format=lambda v:f"{v:.4f}"))
R.to_csv('c3_E2_cells.csv',index=False)
# default-NS only family (6 cells): the like-for-like family
R6=R[R.ns==-1].copy(); 
for k in ('p_t','p_wilc','p_sign','p_perm'): R6['h6_'+k]=holm(R6[k].values)
print("default-NS family of 6:"); print(R6[['prob','d','mean','se','p_t','h6_p_t','h6_p_wilc','h6_p_sign','h6_p_perm']].to_string(float_format=lambda v:f"{v:.4f}"))
# wider families
allp=[]
print("\n=== all pre-registered ours−PBO final/60 cells: E1(4) + E2(16) + E5 P1 (8) and E5 all lifted (5 arms x 3 d x 2 budgets) ===")
e1=[]
for prob in ('RE37','RE33'):
    for lam in (0.0,1.0):
        c=('v2_E1_confirm',prob,'bump[0,1,2,3]',lam,4,0.3,60,-1,1.0); s=df[df.cell==c].s.iloc[0]; seeds,ra,rb=I.pair(c,O,c,P,60); st=pstats((ra-rb)/s); st.update(tag=f'E1 {prob} lam{lam:g}'); e1.append(st)
e5=[]
ARMS={'da1':('v2_E5_da1','bump[1]',2.0),'da2':('v2_E5_da2','bump[0,1]',2.0),'da4l2':('v2_E5_da4_lam2','bump[0,1,2,3]',2.0),'da4l1':('v2_E5_da4','bump[0,1,2,3]',1.0),'held':('v2_E5_heldback','heldback',1.0)}
for arm,(dr,a,lam) in ARMS.items():
    for d in (4,10,20,50):
        c=(dr,'RE37',a,lam,d,0.3,150,-1,1.0); s=0.016445
        for n in (60,150):
            for (mA,mB,nm) in ((O,P,'ours-pbo'),(X,P,'exact-pbo'),(X,O,'exact-ours'),(O,SD,'ours-simdesign'),(O,E,'ours-eubo')):
                seeds,ra,rb=I.pair(c,mA,c,mB,n); st=pstats((ra-rb)/df[df.cell==c].s.iloc[0]); st.update(arm=arm,d=d,nh=n,cmp=nm,A=ra.mean()/s,B=rb.mean()/s); e5.append(st)
E5=pd.DataFrame(e5); E5.to_csv('c3_E5_cells.csv',index=False)
q=E5[(E5.cmp=='ours-pbo')]
print(q[['arm','d','nh','n','A','B','mean','se','median','t','p_t','p_wilc','p_sign','p_perm','neg','pos','loo_min','loo_max']].to_string(float_format=lambda v:f"{v:.3f}"))
p1=q[q.arm.isin(['da1','da2'])&q.d.isin([20,50])]
for k in ('p_t','p_wilc','p_perm','p_sign'): print('E5 P1 family of 8, Holm min',k,holm(p1[k].values).min(), 'second', np.sort(holm(p1[k].values))[1])
fam=list(R.p_t)+[e['p_t'] for e in e1]+list(p1.p_t); h=holm(fam); print('family 28 (E1 4 + E2 16 + E5 P1 8), t: adjusted p of RE33 cells:',np.round(h[:16][R.prob.values=='RE33'],4), 'best RE37 E2',h[:16][R.prob.values=='RE37'].min(),'E5 da1 d50 best',h[20:].min())
fam=list(R.p_perm)+[e['p_perm'] for e in e1]+list(p1.p_perm); h=holm(fam); print('family 28, exact sign-flip permutation: RE33:',np.round(h[:16][R.prob.values=='RE33'],4),'E5 best',h[20:].min())
lift=q[(q.d>4)]; fam=list(R.p_t)+[e['p_t'] for e in e1]+list(lift.p_t); h=holm(fam); print('family 50 (all lifted E5 cells), t: RE33:',np.round(h[:16][R.prob.values=='RE33'],4),'best E5',h[20:].min(), 'n E5 <0.05',(h[20:]<0.05).sum())
fam=list(R.p_perm)+[e['p_perm'] for e in e1]+list(lift.p_perm); h=holm(fam); print('family 50, perm: RE33:',np.round(h[:16][R.prob.values=='RE33'],4),'best E5',h[20:].min())
# pooled RE37 lifted: E2 and E5 da4 lam1 are the same tasks/seeds with different RNG streams -> average the two replicate runs per seed
print("\n=== RE37 lifted d_a=4 lam=1 @60: E2 and E5 replicate runs of the same task & seed (different random streams) ===")
for d in (10,20,50):
    c2=('v2_E2_dim_NS0','RE37','bump[0,1,2,3]',1.0,d,0.3,60,-1,1.0); c5=('v2_E5_da4','RE37','bump[0,1,2,3]',1.0,d,0.3,150,-1,1.0); s=0.016445
    s2,a2,b2=I.pair(c2,O,c2,P,60); s5,a5,b5=I.pair(c5,O,c5,P,60)
    d2=(a2-b2)/s; d5=(a5-b5)/s
    print(d, line('E2',pstats(d2))); print(d, line('E5',pstats(d5))); print(d, line('avg of both',pstats((d2+d5)/2)), 'corr between replicates',np.corrcoef(d2,d5)[0,1])
# pooled test across RE37 lifted cells at 60 (all arms, d=20,50): mean of per-seed differences across arms (same seeds, different tasks) 
print("\n=== RE37 E5 seed-level pooled ours−PBO (mean over arms per seed; seeds share init designs across arms) ===")
for d in (10,20,50):
    for n in (60,150):
        M=[]
        for arm,(dr,a,lam) in ARMS.items():
            if arm=='held': continue
            c=(dr,'RE37',a,lam,d,0.3,150,-1,1.0); seeds,ra,rb=I.pair(c,O,c,P,n); M.append((ra-rb)/0.016445)
        M=np.array(M); print(f'd={d} @{n} 4 screened arms pooled:',line('',pstats(M.mean(0))))
# fit-status / iteration-limit exposure in E2
print("\n=== iteration-limit stops, E2 default cells ===")
def nlim(fs): return sum(v for k,v in fs.items() if 'ITER' in k.upper() or 'LIMIT' in k.upper())
print(set(k for fs in df.fit_status for k in fs))
e2=df[df.dir=='v2_E2_dim_NS0'].copy(); e2['nlim']=e2.fit_status.apply(nlim); e2['nok']=e2.fit_status.apply(lambda f:f.get('ok',0))
print(e2.groupby(['problem','d','method']).agg(runs_with=('nlim',lambda x:(x>0).sum()),stops=('nlim','sum'),ok=('nok','sum')).to_string())
e5d=df[df.dir.str.startswith('v2_E5')].copy(); e5d['nlim']=e5d.fit_status.apply(nlim)
print(e5d[e5d.method.isin([O,P,X])].groupby(['d','method']).agg(runs=('nlim','size'),runs_with=('nlim',lambda x:(x>0).sum()),stops=('nlim','sum')).to_string())
# within-cell: does the paired diff depend on #stops of ours? (E5, d=50 & 20)
for d in (20,50):
    xs=[];ys=[]
    for arm,(dr,a,lam) in ARMS.items():
        c=(dr,'RE37',a,lam,d,0.3,150,-1,1.0); A=I.runs(c,O);B=I.runs(c,P)
        for sd in A:
            xs.append(nlim(A[sd].fit_status)-nlim(B[sd].fit_status)); ys.append((A[sd].final_regret-B[sd].final_regret)/0.016445)
    print(f'E5 d={d}: corr(stops_ours - stops_pbo, regret diff @150) = {np.corrcoef(xs,ys)[0,1]:+.3f} (Spearman {stats.spearmanr(xs,ys)[0]:+.3f}, p={stats.spearmanr(xs,ys)[1]:.3f}), n={len(xs)}')
