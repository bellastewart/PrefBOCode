import pandas as pd, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, os
C={'RE33':'#257de0','RE37':'#f47230','RE41':'#00b894','RE34':'#6a4ce2'}; INK='#191919'; SUB='#666666'
plt.rcParams.update({'font.size':9,'axes.edgecolor':'#bbbbbb','axes.labelcolor':INK,'xtick.color':SUB,'ytick.color':SUB,'axes.spines.top':False,'axes.spines.right':False})
o=pd.read_csv('../tables/t7_index_all_cells.csv')
fig,ax=plt.subplots(1,2,figsize=(11.5,5.2))
a=ax[0]; a.axhline(0,color='#bbbbbb',lw=1)
for p in ('RE37','RE33','RE41'):
    G=o[o.problem==p]; a.errorbar(G.n_over_d,G.gh_part,yerr=G.gh_part_se,fmt='o',ms=5,color=C[p],ecolor=C[p],elinewidth=.6,alpha=.85,mec='white',mew=.8,label=f'{p} (existing runs, {len(G)} cell-checkpoints)')
if os.path.exists('../tables/t8_prediction_runs.csv'):
    t=pd.read_csv('../tables/t8_prediction_runs.csv')
    for p in ('RE34','RE41'):
        for n in (20,40,60):
            P=t[(t.problem==p)&(t.n==n)].pivot(index='seed',columns='method',values='gh').dropna()
            if len(P)<3: continue
            d=P['ours']-P['pbo']; a.errorbar([n/50],[d.mean()],yerr=[d.std(ddof=1)/np.sqrt(len(d))],fmt='D',ms=8,color=C[p],mec=INK,mew=1.2,ecolor=INK,elinewidth=.8,label=f'{p} d=50 NEW test run' if n==60 else None)
xs=np.linspace(.4,15,100); a.plot(xs,-1.45+0.47*np.log(xs),color=SUB,lw=1.2,ls='--'); a.text(4.2,-2.15,'fit on RE33+RE37:\n−1.45 + 0.47 ln(n/d)',color=SUB,fontsize=8)
a.set_xscale('log'); a.set_xticks([.4,1,2,3,5,10,15]); a.set_xticklabels(['0.4','1','2','3','5','10','15'])
a.set_xlabel('comparisons per design variable, n/d'); a.set_ylabel('ours − preference-only BO, g∘h part of regret (noise scales s)')
a.set_title('The simulator gain sits in g∘h and shrinks with n/d; its size varies by problem',loc='left',fontsize=10,color=INK); a.legend(frameon=False,fontsize=8,loc='upper center',bbox_to_anchor=(0.5,-0.14),ncol=2)
b=ax[1]; d2=pd.read_pickle('../cache/decomp.pkl'); E=d2[(d2.dir=='v2_E2_dim_NS0')&(d2.n==60)]
sc=pd.read_csv('../tables/t6_shortcut_checks.csv'); sc=sc[(sc.dir=='dim_NS0')&(sc.method=='ours')]
rows=[(p,d) for p in ('RE33','RE37') for d in (10,20,50)]
lv=[('pbo','preference-only BO','o','#257de0'),('ours','ours','s','#f47230'),('rand','best of the N_S initial simulated designs (true g)','^','#00b894'),('bope','BOPE (outcome duels only)','D','#6a4ce2')]
for i,(p,d) in enumerate(rows):
    y=len(rows)-1-i; vals={m:E[(E.problem==p)&(E.d==d)&(E.method==m)].gh_part.mean() for m in ('pbo','ours','bope')}
    vals['rand']=sc[(sc.problem==p)&(sc.d==d)].best_init_sim_gh_part.mean()
    b.plot([min(vals.values()),max(vals.values())],[y,y],color='#dddddd',lw=1.5,zorder=1)
    for k,lab,mk,col in lv: b.scatter(vals[k],y,marker=mk,s=55,color=col,edgecolor='white',linewidth=.8,zorder=3,label=lab if i==0 else None)
b.set_yticks(range(len(rows))); b.set_yticklabels([f'{p}  d={d}' for p,d in rows][::-1]); b.axvline(0,color='#bbbbbb',lw=1)
b.set_xlabel('g∘h part of regret at 60 comparisons (s); 0 = value at the optimum'); b.set_title('On RE33 ours only reaches random-search level in g∘h',loc='left',fontsize=10,color=INK)
b.legend(frameon=False,fontsize=8,loc='upper center',bbox_to_anchor=(0.5,-0.14),ncol=2)
plt.tight_layout(); plt.savefig('../figs/fig1_gh_gain_index.png',dpi=160); print('ok')
