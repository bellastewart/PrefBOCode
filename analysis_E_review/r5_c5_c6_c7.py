from rv import *
df=load(); I=Idx(df)
O='ours_v2_beta1';P='pbo_v2_beta1';X='ours_v2_beta1_exacth';SD='sim_design_composite_v2_beta1';SX=SD+'_exacth';E='pbo_eubo'
S={c:s for c,s in zip(df.cell,df.s)}
T9=stats.t.ppf(.975,9)+stats.t.ppf(.8,9); T19=stats.t.ppf(.975,19)+stats.t.ppf(.8,19)
def mde(se,n): return se*(stats.t.ppf(.975,n-1)+stats.t.ppf(.8,n-1))
ARMS={'da1':('v2_E5_da1','bump[1]',2.0),'da2':('v2_E5_da2','bump[0,1]',2.0),'da4l2':('v2_E5_da4_lam2','bump[0,1,2,3]',2.0),'da4l1':('v2_E5_da4','bump[0,1,2,3]',1.0),'held':('v2_E5_heldback','heldback',1.0)}
print("=== C5: exact-h − ours ===")
rows=[];persed={}
for arm,(dr,a,lam) in ARMS.items():
    for d in (4,10,20,50):
        c=(dr,'RE37',a,lam,d,0.3,150,-1,1.0); A=I.runs(c,X);B=I.runs(c,O)
        same=sum(A[s].qhash==B[s].qhash for s in A if s in B)
        for n in (60,150):
            seeds,ra,rb=I.pair(c,X,c,O,n); dv=(ra-rb)/S[c]; st=pstats(dv); st.update(arm=arm,d=d,nh=n,same_traj=same,exact=ra.mean()/S[c],ours=rb.mean()/S[c],mde=mde(st['se'],st['n']),NS_ours=np.mean([B[s].N_S for s in B]),NS_exact=np.mean([A[s].N_S for s in A]),
               rmse_h=np.nanmean([B[s].ck_diag[-1].get('rmse_h',np.nan) for s in B]),rmse_h_spread=np.nanmean([B[s].ck_diag[-1].get('rmse_h_spread',np.nan) for s in B]),NO_ours=np.mean([B[s].N_O for s in B]),NO_exact=np.mean([A[s].N_O for s in A]))
            rows.append(st); persed[(arm,d,n)]=dv
C5=pd.DataFrame(rows); C5.to_csv('c5_cells.csv',index=False)
pd.set_option('display.width',300)
print(C5[['arm','d','nh','n','exact','ours','mean','se','t','p_t','p_wilc','neg','pos','tie','same_traj','mde','NS_ours','rmse_h','rmse_h_spread','NO_ours','NO_exact']].to_string(float_format=lambda v:f"{v:.3f}"))
print('mean of 40 cell means',C5['mean'].mean(),'lifted (30)',C5[C5.d>4]['mean'].mean(),'screened lifted (24)',C5[(C5.d>4)&(C5.arm!='held')]['mean'].mean(),' |t|>=2:',((C5.t<=-2).sum(),(C5.t>=2).sum()),'median cell MDE',C5.mde.median(),'range',C5.mde.min(),C5.mde.max())
for sel,lab in (((C5.d>=4),'all 40'),((C5.d>4),'lifted 30'),((C5.d>4)&(C5.arm!='held')&(C5.nh==150),'screened lifted @150 (12)'),((C5.d>4)&(C5.arm!='held')&(C5.nh==60),'screened lifted @60 (12)'),((C5.d>=20)&(C5.arm!='held')&(C5.nh==150),'screened d>=20 @150 (8)')):
    keys=[(r.arm,r.d,r.nh) for r in C5[sel].itertuples()]; M=np.array([persed[k] for k in keys]).mean(0); st=pstats(M)
    print(f' seed-level pooled {lab}:',line('',st),f"95% CI [{st['mean']-stats.t.ppf(.975,9)*st['se']:+.2f},{st['mean']+stats.t.ppf(.975,9)*st['se']:+.2f}] MDE80={mde(st['se'],10):.2f}")
print("-- E2 (both problems), exact − ours @60, and ours[NS] − ours[default]")
for prob in ('RE37','RE33'):
    for d,nss in ((10,(100,300)),(20,(200,600)),(50,(500,))):
        c=('v2_E2_dim_NS0',prob,'bump[0,1,2,3]',1.0,d,0.3,60,-1,1.0); s=S[c]
        seeds,ra,rb=I.pair(c,X,c,O,60); st=pstats((ra-rb)/s); print(prob,d,line('exact−ours',st),'MDE',round(mde(st['se'],st['n']),2),'same traj',sum(I.runs(c,X)[q].qhash==I.runs(c,O)[q].qhash for q in seeds))
        seeds,ra,rb=I.pair(c,SX,c,SD,60); st=pstats((ra-rb)/s); print(prob,d,line('  exact−learned (sim+design pair)',st))
        for ns in nss:
            cA=('v2_E2_dim_NS%d'%ns,prob,'bump[0,1,2,3]',1.0,d,0.3,60,ns,1.0); seeds,ra,rb=I.pair(cA,O,c,O,60); st=pstats((ra-rb)/s); print(prob,d,line(f'  ours[NS={ns}]−ours[default]',st))
# pooled RE33: per seed mean over d=10,20,50 of exact - ours, both method pairs
for prob in ('RE37','RE33'):
    M=[]
    for d in (10,20,50):
        c=('v2_E2_dim_NS0',prob,'bump[0,1,2,3]',1.0,d,0.3,60,-1,1.0)
        for (a,b) in ((X,O),(SX,SD)):
            seeds,ra,rb=I.pair(c,a,c,b,60); M.append((ra-rb)/S[c])
    print(prob,line('E2 pooled exact−learned over 3 d x 2 method pairs (seed level)',pstats(np.array(M).mean(0))))

print("\n=== C6: ours − sim+design at final budget, every cell ===")
rows=[]
for c in sorted(set(df.cell[df.method==O])):
    A=I.runs(c,O);B=I.runs(c,SD)
    if not B: continue
    n=A[next(iter(A))].budget; seeds,ra,rb=I.pair(c,O,c,SD,n); st=pstats((ra-rb)/S[c])
    st.update(cell=str(c[0])+'|'+c[1]+'|'+c[2]+f'|lam{c[3]:g}|d{c[4]}|err{c[5]}|NS{c[7]}|cD{c[8]:g}',same=sum(A[s].qhash==B[s].qhash for s in seeds),zeroNO=sum(A[s].N_O==0 for s in seeds),NO=np.mean([A[s].N_O for s in seeds]),budget=n,mde=mde(st['se'],st['n']),ours=ra.mean()/S[c]); rows.append(st)
C6=pd.DataFrame(rows); C6.to_csv('c6_cells.csv',index=False)
print(C6[['cell','n','budget','NO','zeroNO','same','ours','mean','se','t','p_t','p_wilc','neg','pos','tie','mde']].to_string(float_format=lambda v:f"{v:.3f}"))
print('cells',len(C6),'t<=-2:',(C6.t<=-2).sum(),'t>=2:',(C6.t>=2).sum(),'neg mean',(C6['mean']<0).sum(),'Holm min',holm(C6.p_t.fillna(1).values).min(),'identical seed-cells',C6.same.sum(),'of',C6.n.sum(),'; outcome-duel share of comparisons',(C6.NO*C6.n).sum()/(C6.budget*C6.n).sum())
print('MDE: n=20 cells median',C6[C6.n==20].mde.median(),'range',C6[C6.n==20].mde.min(),C6[C6.n==20].mde.max(),'; n=10 cells median',C6[C6.n==10].mde.median(),'range',C6[C6.n==10].mde.min(),C6[C6.n==10].mde.max())
print('unique (drop E4cost1 and E3@0.3 dupes of E1):',len(C6[~C6.cell.str.startswith('v2_E4_cost1')]))
# E4 equal cost-weighted effort
print("\n-- E4: regret of the last recommendation within effort E=N_O+c_D*N_D (ours) vs sim+design at floor(E/c_D) comparisons; in s")
def reg_within(r,cD,Ebud):
    best=None
    for n,no,rg in zip(r.ck_n,r.ck_NO,r.ck_reg):
        if no+cD*(n-no)<=Ebud+1e-9: best=rg
    return best
for prob in ('RE37','RE33'):
    for cD in (1,2,4,8):
        c=('v2_E4_cost%d'%cD,prob,'bump[0,1,2,3]',1.0,4,0.3,60,-1,float(cD)); A=I.runs(c,O);B=I.runs(c,SD); s=S[c]
        eff=np.array([A[q].N_O+cD*A[q].N_D for q in A]); 
        outl=[]
        for k in (10,20,30,40,50,60):
            Eb=k*cD; dv=[];na=0
            for q in sorted(A):
                ra=reg_within(A[q],cD,Eb); rb=reg_at(B[q],k)
                if ra is None: na+=1; continue
                dv.append((ra-rb)/s)
            st=pstats(dv); outl.append(f"E={k}cD: {st['mean']:+.2f}±{st['se']:.2f}(t={st['t']:+.1f},n={st['n']},wilc={st['p_wilc']:.2f})")
        # at ours' own final effort: sim+design at the matching number of comparisons (rounded down to its 5-grid) per seed
        dv=[]
        for q in sorted(A):
            k=int((A[q].N_O+cD*A[q].N_D)//cD//5*5); dv.append((A[q].final_regret-reg_at(B[q],k))/s)
        st=pstats(dv)
        print(prob,'cD',cD,'N_O mean',np.mean([A[q].N_O for q in A]),'range',min(A[q].N_O for q in A),max(A[q].N_O for q in A),'effort ours mean',eff.mean(),'|',' '.join(outl),'| at ours final effort:',f"{st['mean']:+.2f}±{st['se']:.2f} t={st['t']:+.2f} wilc={st['p_wilc']:.2f} [{st['neg']}/{st['pos']}/{st['tie']}] MDE={mde(st['se'],st['n']):.2f}")

print("\n=== C7: comparisons to reach <=3 s and <=1 s, ours vs PBO v2: first hit and sustained hit; censored=budget(+grid step) ===")
def hit(r,thr,sustained=False):
    reg=np.array(r.ck_reg)/r.s; n=np.array(r.ck_n)
    if sustained:
        ok=reg<=thr
        if not ok[-1]: return np.inf
        j=len(ok)-1
        while j>0 and ok[j-1]: j-=1
        return n[j]
    w=np.where(reg<=thr)[0]
    return n[w[0]] if len(w) else np.inf
cells36=[]
for prob in ('RE37','RE33'):
    for lam in (0.0,1.0): cells36.append(('v2_E1_confirm',prob,'bump[0,1,2,3]',lam,4,0.3,60,-1,1.0))
    for te in (0.2,0.3,0.4): cells36.append(('v2_E3_noise',prob,'bump[0,1,2,3]',1.0,4,te,120,-1,1.0))
    for d in (10,20,50): cells36.append(('v2_E2_dim_NS0',prob,'bump[0,1,2,3]',1.0,d,0.3,60,-1,1.0))
for arm,(dr,a,lam) in ARMS.items():
    for d in (4,10,20,50): cells36.append((dr,'RE37',a,lam,d,0.3,150,-1,1.0))
for thr in (3.0,1.0):
  for sus in (False,True):
    rows=[]
    for c in cells36:
        A=I.runs(c,O);B=I.runs(c,P); seeds=sorted(set(A)&set(B)); bud=c[6]
        ha=np.array([hit(A[q],thr,sus) for q in seeds]);hb=np.array([hit(B[q],thr,sus) for q in seeds])
        ca=np.isinf(ha).sum();cb=np.isinf(hb).sum(); ha2=np.where(np.isinf(ha),bud,ha);hb2=np.where(np.isinf(hb),bud,hb)
        dv=ha2-hb2; st=pstats(dv) if dv.std()>0 else dict(mean=dv.mean(),se=0,t=0,p_wilc=1,p_sign=1,neg=int((dv<0).sum()),pos=int((dv>0).sum()),tie=int((dv==0).sum()),n=len(dv),median=0)
        # regret at first checkpoint
        st.update(cell=c[0][3:]+'|'+c[1]+'|'+c[2]+f'|lam{c[3]:g}|d{c[4]}|err{c[5]}',cens_o=ca,cens_p=cb,med_o=np.median(ha2),med_p=np.median(hb2)); rows.append(st)
    H=pd.DataFrame(rows)
    print(f"-- threshold {thr} s, {'sustained' if sus else 'first hit'}: ours earlier at t<=-2 in {(H.t<=-2).sum()} of {len(H)}, later at t>=2 in {(H.t>=2).sum()}; Wilcoxon p<0.05 & earlier: {((H.p_wilc<0.05)&(H['mean']<0)).sum()}, later: {((H.p_wilc<0.05)&(H['mean']>0)).sum()}; mean of means {H['mean'].mean():+.1f}; positive means {(H['mean']>0).sum()}; cells where both methods fully censored: {((H.cens_o==H.n)&(H.cens_p==H.n)).sum()}; Holm(t) <0.05: {(holm([2*stats.t.sf(abs(t),n-1) if t!=0 else 1 for t,n in zip(H.t,H.n)])<0.05).sum()}")
    if thr==3.0: print(H[['cell','n','med_o','med_p','cens_o','cens_p','mean','se','t','p_wilc','neg','pos','tie']].to_string(float_format=lambda v:f"{v:.2f}"))
# early checkpoints: who is ahead at 5 and 10 comparisons
print("\n-- ours − PBO at 5/10/20 comparisons (s), every cell of the 36")
for c in cells36:
    out=[]
    for n in (5,10,20,30):
        seeds,ra,rb=I.pair(c,O,c,P,n)
        if np.isnan(ra).any(): out.append(f'@{n}: n/a'); continue
        st=pstats((ra-rb)/S[c]); out.append(f"@{n}: {st['mean']:+.2f}±{st['se']:.2f} [{st['neg']}/{st['pos']}]")
    print(c[0][3:],c[1],c[2],f'lam{c[3]:g} d{c[4]} err{c[5]}',' | '.join(out))
