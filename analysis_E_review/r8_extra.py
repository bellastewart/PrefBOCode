from rv import *
df=load(); I=Idx(df)
O='ours_v2_beta1';P='pbo_v2_beta1';SD='sim_design_composite_v2_beta1';X='ours_v2_beta1_exacth'
print("=== does the ours−PBO gap WIDEN with d? per-seed contrast gap(d=50) − gap(d=10) and log-ratio ours/PBO, E2 @60 ===")
for prob in ('RE33','RE37'):
    G={};L={}
    for d in (10,20,50):
        c=('v2_E2_dim_NS0',prob,'bump[0,1,2,3]',1.0,d,0.3,60,-1,1.0); seeds,ra,rb=I.pair(c,O,c,P,60); s=I.runs(c,O)[0].s; G[d]=(ra-rb)/s; L[d]=np.log(ra/rb)
        print(prob,d,'ratio of means ours/PBO',round(ra.mean()/rb.mean(),3),line(' log ratio',pstats(L[d])))
    print(prob,line('gap(50)−gap(10)',pstats(G[50]-G[10]))); print(prob,line('gap(20)−gap(10)',pstats(G[20]-G[10]))); print(prob,line('logratio(50)−logratio(10)',pstats(L[50]-L[10])))
    print(prob,line('pooled gap over d=10,20,50 (seed level)',pstats((G[10]+G[20]+G[50])/3)), line('pooled log-ratio',pstats((L[10]+L[20]+L[50])/3)))
ARMS={'da1':('v2_E5_da1','bump[1]',2.0),'da2':('v2_E5_da2','bump[0,1]',2.0),'da4l2':('v2_E5_da4_lam2','bump[0,1,2,3]',2.0),'da4l1':('v2_E5_da4','bump[0,1,2,3]',1.0)}
for n in (60,150):
    G={};L={}
    for d in (4,10,20,50):
        g=[];l=[]
        for arm,(dr,a,lam) in ARMS.items():
            c=(dr,'RE37',a,lam,d,0.3,150,-1,1.0); seeds,ra,rb=I.pair(c,O,c,P,n); g.append((ra-rb)/0.016445); l.append(np.log(ra/rb))
        G[d]=np.mean(g,0);L[d]=np.mean(l,0)
        print(f'E5 RE37 @{n} d={d}',line('pooled gap',pstats(G[d])),'|',line('pooled log-ratio',pstats(L[d])))
    print(f'E5 RE37 @{n}',line('gap(50)−gap(10)',pstats(G[50]-G[10])),'|',line('gap(50)−gap(4)',pstats(G[50]-G[4])),'|',line('logratio(50)−logratio(10)',pstats(L[50]-L[10])))
    # d_a dependence: da1 vs da4l2 gaps at d=20,50 (paired on seed)
    for d in (20,50):
        c1=('v2_E5_da1','RE37','bump[1]',2.0,d,0.3,150,-1,1.0); c4=('v2_E5_da4_lam2','RE37','bump[0,1,2,3]',2.0,d,0.3,150,-1,1.0)
        _,a1,b1=I.pair(c1,O,c1,P,n); _,a4,b4=I.pair(c4,O,c4,P,n); print(f'  d_a effect @{n} d={d}:',line('gap(d_a=1)−gap(d_a=4,λ=2)',pstats(((a1-b1)-(a4-b4))/0.016445)))
print("\n=== E4 pooled at ours' own final effort, seed-level over the two tasks ===")
for cD in (2,4,8):
    M=[]
    for prob in ('RE37','RE33'):
        c=('v2_E4_cost%d'%cD,prob,'bump[0,1,2,3]',1.0,4,0.3,60,-1,float(cD)); A=I.runs(c,O);B=I.runs(c,SD); s=A[0].s
        M.append([(A[q].final_regret-reg_at(B[q],int((A[q].N_O+cD*A[q].N_D)//cD//5*5)))/s for q in sorted(A)])
    print('cD',cD,line('pooled',pstats(np.mean(M,0))))
print("\n=== simulation counts: ours vs BOPE vs sim+design (mean N_S), per experiment/d ===")
print(df[df.method.isin([O,'bope',SD])&(df.nis==-1)].groupby(['dir','d','method']).N_S.mean().unstack().round(1).to_string())
print("\n=== first-checkpoint regret (s): ours vs PBO vs exact, lifted ===")
for prob in ('RE33','RE37'):
    for d in (10,20,50):
        c=('v2_E2_dim_NS0',prob,'bump[0,1,2,3]',1.0,d,0.3,60,-1,1.0)
        print(prob,d,{m.split('_v2')[0]+('_x' if 'exact' in m else ''):round(float(np.mean([r.ck_reg[0]/r.s for r in I.runs(c,m).values()])),2) for m in (O,X,P,'pbo_eubo','bope')})
