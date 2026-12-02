from rv import *
import pickle, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
df=load(); I=Idx(df); DC=pickle.load(open('decomp.pkl','rb')); REF=pd.read_csv('ref_levels.csv').set_index('task_key')
O='ours_v2_beta1';P='pbo_v2_beta1'; COL={O:'#257de0',P:'#f47230'}; LAB={O:'ours',P:'preference-only (PBO v2)'}
fig,ax=plt.subplots(2,4,figsize=(15,6.6),sharex=True)
cells=[('RE33',20),('RE33',50),('RE37',20),('RE37',50)]
for j,(prob,d) in enumerate(cells):
    c=('v2_E2_dim_NS0',prob,'bump[0,1,2,3]',1.0,d,0.3,60,-1,1.0); tk=df[df.cell==c].task_key.iloc[0]; rr=REF.loc[tk]
    for row,key in ((0,None),(1,'a_def')):
        a=ax[row,j]
        for m in (O,P):
            R=I.runs(c,m); s=R[0].s; n=R[0].ck_n
            Y=np.array([(np.array(r.ck_reg) if key is None else DC[(r.dir,r.file)][key])/s for r in R.values()])
            for y in Y: a.plot(n,y,color=COL[m],lw=0.7,alpha=0.35)
            a.plot(n,Y.mean(0),color=COL[m],lw=2,label=LAB[m] if (row==0 and j==0) else None)
            if row==1:
                G=np.array([DC[(r.dir,r.file)]['gh_def']/s for r in R.values()]); a.plot(n,G.mean(0),color=COL[m],lw=2,ls=':')
        if row==0:
            a.axhline(rr.corner_me_s,color='#666',lw=0.8,ls='--'); a.text(60,rr.corner_me_s,' best cube corner',va='bottom',ha='right',fontsize=7,color='#444')
            a.axhline(rr.centre_s,color='#666',lw=0.8,ls='-.'); a.text(60,rr.centre_s,' cube centre',va='bottom',ha='right',fontsize=7,color='#444')
            a.set_title(f'{prob} lifted, d = {d}',fontsize=10)
        a.grid(alpha=0.2,lw=0.5); a.spines[['top','right']].set_visible(False); a.set_ylim(0,None)
        if j==0: a.set_ylabel('regret (noise scales s)' if row==0 else 'regret part (s):\nsolid = unmeasured part a, dotted = g∘h')
        if row==1: a.set_xlabel('human comparisons')
ax[0,0].legend(frameon=False,fontsize=8,loc='upper right')
fig.suptitle('E2 (λ = 1, 10 seeds, default simulations): thin = one seed, thick = mean. Reviewer recomputation from raw logs.',fontsize=10)
fig.tight_layout(); fig.savefig('R_lifted_curves_decomposition.png',dpi=140)
