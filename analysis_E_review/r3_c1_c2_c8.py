from rv import *
df=load()
O='ours_v2_beta1';P='pbo_v2_beta1';B='bope';SD='sim_design_composite_v2_beta1'
def show(tag,st,s):
    print(f"{tag}: n={st['n']} mean={st['mean']:+.5f}±{st['se']:.5f} ({st['mean']/s:+.3f}±{st['se']/s:.3f} s) med={st['median']/s:+.3f}s t={st['t']:+.2f} p_t={st['p_t']:.4f} wilc={st['p_wilc']:.4f} sign={st['p_sign']:.4f} perm={st['p_perm']:.4f} [{st['neg']}/{st['pos']}/{st['tie']}] shapiro={st['shapiro']:.3f} LOO mean range [{st['loo_min']/s:+.3f},{st['loo_max']/s:+.3f}]s")
print("=== C1: ours - BOPE in every cell (final budget), cells where BOPE's own mean regret or floor >= 3 s ===")
cells=sorted(set(df.cell[df.method==O]))
tot=0;win=0;rows=[]
for c in cells:
    sub=df[df.cell==c]
    if B not in set(sub.method): 
        # BOPE at default NS for NS arms within E5 NS10d dirs absent
        continue
    n=sub.budget.iloc[0]; s=sub.s.iloc[0]
    seeds,ra,rb=pair(df,c,O,c,B,n)
    if len(seeds)==0: continue
    floor=sub.refs.iloc[0]['bope_floor']/s
    st=pstats(ra-rb)
    rows.append(dict(cell=c,n=len(seeds),floor=floor,bope=rb.mean()/s,ours=ra.mean()/s,diff=st['mean']/s,se=st['se']/s,wins=st['neg'],frac_removed=1-ra.mean()/rb.mean(),min_bope_seed=rb.min()/s, incomplete=len(seeds)<sub[sub.method==O].seed.nunique()))
R=pd.DataFrame(rows)
pd.set_option('display.width',250); pd.set_option('display.max_colwidth',90)
print(R.to_string(float_format=lambda v:f"{v:.2f}"))
q=R[R.floor>=3]; print('cells floor>=3:',len(q),'seed-cells',q.n.sum(),'wins',q.wins.sum(),'frac removed range',q.frac_removed.min(),q.frac_removed.max())
q2=q[~q.incomplete]; print(' excluding incomplete: cells',len(q2),'seed-cells',q2.n.sum(),'wins',q2.wins.sum())
# unique (non-duplicated) cells: drop E4cost1 (same as E1) and E3@0.3 partially
print("losses:"); print(q[q.wins<q.n][['cell','n','wins']].to_string())
# also the 60-checkpoint
print("\n=== lam=0 (E1) ours - BOPE and PBO - BOPE ===")
for prob in ('RE37','RE33'):
    c=('v2_E1_confirm',prob,'bump[0,1,2,3]',0.0,4,0.3,60,-1,1.0); s=df[df.cell==c].s.iloc[0]
    for m in (O,P,SD,'pbo_eubo'):
        seeds,ra,rb=pair(df,c,m,c,B,60); show(f"{prob} lam0 {m}-bope",pstats(ra-rb),s)
    print('   BOPE sims',df[(df.cell==c)&(df.method==B)].N_S.mean(),'ours sims',df[(df.cell==c)&(df.method==O)].N_S.mean())
print("\n=== C2: native ours - PBO v2 ===")
for prob in ('RE37','RE33'):
    for lam in (1.0,0.0):
        c=('v2_E1_confirm',prob,'bump[0,1,2,3]',lam,4,0.3,60,-1,1.0); s=df[df.cell==c].s.iloc[0]
        for n in (20,30,40,60):
            seeds,ra,rb=pair(df,c,O,c,P,n); st=pstats(ra-rb); show(f"E1 {prob} lam={lam:g} @{n}",st,s)
        seeds,ra,rb=pair(df,c,O,c,P,60); d=(ra-rb)/s; print('   sorted diffs (s):',np.round(np.sort(d),2)); print('   ours regs',np.round(np.sort(ra/s),2)); print('   pbo regs',np.round(np.sort(rb/s),2))
        # log-regret test
        st=pstats(np.log10(ra+1e-6)-np.log10(rb+1e-6)); print(f"   log10 regret diff mean={st['mean']:+.3f}±{st['se']:.3f} t={st['t']:+.2f} wilc={st['p_wilc']:.3f}")
    for te in (0.2,0.3,0.4):
        c=('v2_E3_noise',prob,'bump[0,1,2,3]',1.0,4,te,120,-1,1.0); s=df[df.cell==c].s.iloc[0]
        for n in (20,60,120):
            seeds,ra,rb=pair(df,c,O,c,P,n); show(f"E3 {prob} err={te} @{n}",pstats(ra-rb),s)
# pooled over the two tasks at lam=1 @60 in s units (standardised)
print("\n=== C8: identity checks ===")
a=df[df.dir=='v2_E1_confirm'].set_index(['task_key','method','seed']); 
for c in (1,):
    b=df[df.dir=='v2_E4_cost1'].set_index(['task_key','method','seed'])
    k=[i for i in b.index if i in a.index]; print('E4cost1 runs',len(b),'matched in E1',len(k),'identical qhash',sum(a.loc[i].qhash==b.loc[i].qhash for i in k),'identical final regret',sum(a.loc[i].final_regret==b.loc[i].final_regret for i in k))
b=df[(df.dir=='v2_E3_noise')&(df.target_err==0.3)].set_index(['task_key','method','seed'])
k=[i for i in b.index if i in a.index]; print('E3@0.3 runs',len(b),'matched',len(k))
same60=sum(reg_at(a.loc[i],60)==reg_at(b.loc[i],60) for i in k); samepre=sum(all(reg_at(a.loc[i],n)==reg_at(b.loc[i],n) for n in range(5,65,5)) for i in k)
print('identical regret@60',same60,'identical all ckpts<=60',samepre)
for i in k:
    if reg_at(a.loc[i],60)!=reg_at(b.loc[i],60): print('  differs:',i[1],i[2],reg_at(a.loc[i],60),reg_at(b.loc[i],60),[n for n in range(5,65,5) if reg_at(a.loc[i],n)!=reg_at(b.loc[i],n)])
print(pd.Series([i[1] for i in k]).value_counts().to_dict())
# E5 da4 lam1 vs E2: same tasks?
a2=df[df.dir=='v2_E2_dim_NS0'].set_index(['task_key','method','seed']); b2=df[df.dir=='v2_E5_da4'].set_index(['task_key','method','seed'])
k=[i for i in b2.index if i in a2.index]; print('E5 da4 lam1 runs sharing key with E2:',len(k),'identical regret@60',sum(reg_at(a2.loc[i],60)==reg_at(b2.loc[i],60) for i in k), 'identical @10..60 by 10',sum(all(reg_at(a2.loc[i],n)==reg_at(b2.loc[i],n) for n in range(10,70,10)) for i in k))
print(pd.Series([i[1] for i in k if reg_at(a2.loc[i],60)==reg_at(b2.loc[i],60)]).value_counts().to_dict())
# BOPE identical across E5 arms / lam
bb=df[(df.method==B)&(df.dir.isin(['v2_E5_da1','v2_E5_da2','v2_E5_da4','v2_E5_da4_lam2']))]; print('BOPE E5 bump arms: distinct qhash per (d,seed):',bb.groupby(['d','seed']).qhash.nunique().value_counts().to_dict())
bb=df[(df.method==B)&(df.dir=='v2_E1_confirm')]; print('BOPE E1 across lam distinct qhash per (problem,seed):',bb.groupby(['problem','seed']).qhash.nunique().value_counts().to_dict())
