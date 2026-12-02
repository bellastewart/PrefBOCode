from rv import *
import pickle
df=load(); I=Idx(df); DC=pickle.load(open('decomp.pkl','rb')); REF=pd.read_csv('ref_levels.csv')
O='ours_v2_beta1';P='pbo_v2_beta1';X='ours_v2_beta1_exacth';SD='sim_design_composite_v2_beta1';E='pbo_eubo';B='bope'
pd.set_option('display.width',320); pd.set_option('display.max_columns',60)
print("=== ground truth & reference levels per task ===")
print(REF.drop(columns=['task_key']).to_string(float_format=lambda v:f"{v:.4g}"))
print('max |U_formula − U_logged| over all tasks:',REF.maxdU_formula.max(),' max |U_code − U_logged|:',REF.maxdU_code.max(),' checkpoints checked:',REF.n_ck.sum(),' largest improvement over cached optimum (raw U):',REF.beat.max(),' rel. diff s:',(REF.s_me/REF.s_log-1).abs().max(),' c_a:',(REF.c_a_me/REF.c_a_log-1).abs().max())
ref={r.task_key:r for r in REF.itertuples()}
def val(r,key,n):
    i=r.ck_n.index(n); return DC[(r.dir,r.file)][key][i]
def cellstat(c,m,n,keys=('gh_def','a_def','frac_bound','frac_bound_a','dist_a','dist_rest','dist_z')):
    R=I.runs(c,m); out={}
    if not R: return None
    s=next(iter(R.values())).s
    out['reg']=np.mean([reg_at(r,n) for r in R.values()])/s; out['reg_med']=np.median([reg_at(r,n) for r in R.values()])/s
    for k in keys:
        v=np.array([val(r,k,n) for r in R.values()]); out[k]=v.mean()/(s if k.endswith('_def') else 1)
    out['ls_a_coords']=np.nan; out['ls_rest']=np.nan
    r0=next(iter(R.values()))
    if r0.ck_lsa[r0.ck_n.index(n)] is not None:
        S_=list(r0.a_coords) if r0.a=='bump' else [0,1,2,3]
        la=[];lr=[]
        for r in R.values():
            l=np.array(r.ck_lsa[r.ck_n.index(n)]); la.append(np.median(l[S_])); lr.append(np.median(np.delete(l,S_)) if len(l)>len(S_) else np.nan)
        out['ls_a_coords']=np.mean(la); out['ls_rest']=np.mean(lr)
    for dk in ('corr_a','corr_gh','corr_U'):
        v=[r.ck_diag[r.ck_n.index(n)].get(dk,np.nan) for r in R.values()]; out[dk]=np.nanmean(v) if np.isfinite(v).any() else np.nan
    return out
print("\n=== C3: what the recommended designs look like, E2 default cells @60 (means over 10 seeds; *_def in s; dist = RMS coordinate distance to the cached optimum) ===")
rows=[]
for prob in ('RE33','RE37'):
    for d in (10,20,50):
        c=('v2_E2_dim_NS0',prob,'bump[0,1,2,3]',1.0,d,0.3,60,-1,1.0); tk=df[df.cell==c].task_key.iloc[0]; rr=ref[tk]
        for m in (O,X,SD,P,E,B):
            for n in (20,60):
                st=cellstat(c,m,n); st.update(prob=prob,d=d,method=m.replace('_v2_beta1','').replace('sim_design_composite','simdes'),n=n,centre=rr.centre_s,corner=rr.corner_me_s,rand=rr.rand_mean_s); rows.append(st)
T=pd.DataFrame(rows); T.to_csv('c3_designs.csv',index=False)
print(T[['prob','d','method','n','reg','reg_med','gh_def','a_def','frac_bound','frac_bound_a','dist_a','dist_rest','dist_z','ls_a_coords','ls_rest','corr_a','corr_gh','corr_U','centre','corner','rand']].to_string(float_format=lambda v:f"{v:.3f}"))
print("\n-- paired decomposition of the ours−PBO gap @60 (s): gap = gap in g∘h part + gap in a part")
for prob in ('RE33','RE37'):
    for d in (10,20,50):
        c=('v2_E2_dim_NS0',prob,'bump[0,1,2,3]',1.0,d,0.3,60,-1,1.0); A=I.runs(c,O);Bq=I.runs(c,P); s=A[0].s
        for n in (20,40,60):
            g=np.array([val(A[q],'gh_def',n)-val(Bq[q],'gh_def',n) for q in sorted(A)])/s; a=np.array([val(A[q],'a_def',n)-val(Bq[q],'a_def',n) for q in sorted(A)])/s
            sg=pstats(g);sa=pstats(a)
            print(f"{prob} d={d} @{n}: total {np.mean(g+a):+.2f} | g∘h part {sg['mean']:+.2f}±{sg['se']:.2f} [{sg['neg']}/{sg['pos']}] wilc={sg['p_wilc']:.3f} | a part {sa['mean']:+.2f}±{sa['se']:.2f} [{sa['neg']}/{sa['pos']}] wilc={sa['p_wilc']:.3f}")
print("\n-- per-seed regret curves (s), RE33 d=50 and d=20: ours / PBO v2")
for d in (50,20):
    c=('v2_E2_dim_NS0','RE33','bump[0,1,2,3]',1.0,d,0.3,60,-1,1.0); A=I.runs(c,O);Bq=I.runs(c,P); s=A[0].s
    print('d =',d,'checkpoints',A[0].ck_n)
    for q in sorted(A):
        print(f" seed {q} ours:",' '.join(f"{v/s:5.1f}" for v in A[q].ck_reg),'| N_O',A[q].N_O,'N_S',A[q].N_S); print(f"        pbo :",' '.join(f"{v/s:5.1f}" for v in Bq[q].ck_reg))
        print(f"        ours gh/a def @60: {val(A[q],'gh_def',60)/s:.2f}/{val(A[q],'a_def',60)/s:.2f}  pbo: {val(Bq[q],'gh_def',60)/s:.2f}/{val(Bq[q],'a_def',60)/s:.2f}   x_a ours {np.round(A[q].final_x[:4],2)} pbo {np.round(Bq[q].final_x[:4],2)}")
    print('   mean ours',' '.join(f"{v:5.2f}" for v in np.mean([np.array(A[q].ck_reg)/s for q in A],0))); print('   mean pbo ',' '.join(f"{v:5.2f}" for v in np.mean([np.array(Bq[q].ck_reg)/s for q in Bq],0)))
    print('   x_opt a-coords',np.round(A[0].x_opt[:4],3),'frac of x_opt at bounds',np.mean([(v<=1e-9 or v>=1-1e-9) for v in A[0].x_opt]))
    # monotone? fraction of checkpoint-to-checkpoint increases
    for nm,R in (('ours',A),('pbo',Bq)):
        inc=np.mean([np.mean(np.diff(R[q].ck_reg)>0) for q in R]); print(f'   {nm}: share of checkpoint steps where regret went UP: {inc:.2f}; best-so-far vs final (s): {np.mean([min(R[q].ck_reg) for q in R])/s:.2f} vs {np.mean([R[q].ck_reg[-1] for q in R])/s:.2f}')
print("\n-- share of coordinates at bounds in the design-duel QUERIES (mean over duels 31-60), E2 default")
for prob in ('RE33','RE37'):
    for d in (10,20,50):
        c=('v2_E2_dim_NS0',prob,'bump[0,1,2,3]',1.0,d,0.3,60,-1,1.0)
        print(prob,d,{m.replace('_v2_beta1',''):round(float(np.mean([np.mean(r.dq_frac_bound[len(r.dq_frac_bound)//2:]) for r in I.runs(c,m).values()])),3) for m in (O,X,P,E)})
print("\n=== C4: regret vs d and reference levels (E5, RE37) @150 and @60; all in s ===")
ARMS={'da1':('v2_E5_da1','bump[1]',2.0),'da2':('v2_E5_da2','bump[0,1]',2.0),'da4l2':('v2_E5_da4_lam2','bump[0,1,2,3]',2.0),'da4l1':('v2_E5_da4','bump[0,1,2,3]',1.0),'held':('v2_E5_heldback','heldback',1.0)}
rows=[]
for arm,(dr,a,lam) in ARMS.items():
    for d in (4,10,20,50):
        c=(dr,'RE37',a,lam,d,0.3,150,-1,1.0); tk=df[df.cell==c].task_key.iloc[0]; rr=ref[tk]
        bo=np.mean([r.final_regret for r in I.runs(c,B).values()])/rr.s_log
        for m in (O,X,P):
            for n in (60,150):
                st=cellstat(c,m,n); R=I.runs(c,m)
                first=np.mean([r.ck_reg[0] for r in R.values()])/rr.s_log
                st.update(arm=arm,d=d,method=m.replace('_v2_beta1',''),n=n,centre=rr.centre_s,rand=rr.rand_mean_s,corner=rr.corner_me_s,floor=rr.floor_log_s,bope_obs=bo,sdU=rr.sdU_s,sd_gh=rr.sd_gh_s,sd_a=rr.sd_a_s,first_ck=first,
                    r_centre=st['reg']/rr.centre_s,r_rand=st['reg']/rr.rand_mean_s,r_corner=st['reg']/rr.corner_me_s,r_bope=st['reg']/bo,r_sdU=st['reg']/rr.sdU_s,share_gh=st['gh_def']/st['reg']); rows.append(st)
C4=pd.DataFrame(rows); C4.to_csv('c4_cells.csv',index=False)
print(C4[(C4.n==150)][['arm','d','method','reg','gh_def','a_def','share_gh','centre','rand','corner','floor','bope_obs','sdU','sd_gh','sd_a','r_centre','r_rand','r_corner','r_bope','r_sdU','dist_a','dist_z','frac_bound','ls_a_coords','ls_rest','corr_a','corr_gh']].to_string(float_format=lambda v:f"{v:.3f}"))
print(C4[(C4.n==60)&(C4.method=='ours')][['arm','d','method','reg','gh_def','a_def','share_gh','r_centre','r_rand','r_corner','r_bope','r_sdU']].to_string(float_format=lambda v:f"{v:.3f}"))
# same for E2 both problems
rows=[]
for prob in ('RE33','RE37'):
    for d in (4,10,20,50):
        c=('v2_E2_dim_NS0',prob,'bump[0,1,2,3]',1.0,d,0.3,60,-1,1.0) if d>4 else ('v2_E1_confirm',prob,'bump[0,1,2,3]',1.0,4,0.3,60,-1,1.0)
        tk=df[df.cell==c].task_key.iloc[0]; rr=ref[tk]; bo=np.mean([r.final_regret for r in I.runs(c,B).values()])/rr.s_log
        for m in (O,P):
            st=cellstat(c,m,60); st.update(prob=prob,d=d,method=m.replace('_v2_beta1',''),centre=rr.centre_s,rand=rr.rand_mean_s,corner=rr.corner_me_s,bope_obs=bo,sdU=rr.sdU_s,r_centre=st['reg']/rr.centre_s,r_rand=st['reg']/rr.rand_mean_s,r_corner=st['reg']/rr.corner_me_s,r_bope=st['reg']/bo,first_ck=np.mean([r.ck_reg[0] for r in I.runs(c,m).values()])/rr.s_log); rows.append(st)
print("\n-- E1/E2 @60 by d (both problems)")
print(pd.DataFrame(rows)[['prob','d','method','reg','gh_def','a_def','first_ck','centre','rand','corner','bope_obs','sdU','r_centre','r_rand','r_corner','r_bope']].to_string(float_format=lambda v:f"{v:.3f}"))
