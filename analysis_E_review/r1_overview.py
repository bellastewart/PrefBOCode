from rv import *
df=load()
print(len(df), df.code_version.unique(), df.beta[df.method.str.contains('beta1')].unique())
# duplicate keys
k=df.groupby(['cell','method','seed']).size(); print('dup keys',(k>1).sum())
g=df.groupby(['cell','method']).agg(n=('seed','nunique'),s=('s','nunique'),uopt=('u_opt','nunique'),sval=('s','first')).reset_index()
print(g.n.value_counts().to_dict()); print(g[g.n.isin([7])][['cell','method','n']].to_string())
print('s per problem/target', df.groupby(['problem','arm','target_err']).s.unique().to_string())
# negative regret, final==last ckpt
neg=sum((np.array(r)<0).sum() for r in df.ck_reg); tot=sum(len(r) for r in df.ck_reg); print('neg',neg,'of',tot)
print('final!=last',sum(abs(r.final_regret-r.ck_reg[-1])>1e-12 for r in df.itertuples()))
print('N_O+N_D!=budget',(df.N_O+df.N_D!=df.budget).sum())
print(df.groupby('method').agg(NS=('N_S','mean'),NO=('N_O','mean'),ND=('N_D','mean'),n=('seed','size')).to_string())
# refs per task
t=df.drop_duplicates('task_key')
for r in t.sort_values(['problem','arm','lam','d','target_err']).itertuples():
    print(f"{r.problem} {r.arm:14s} lam={r.lam:g} d={r.d:2d} err={r.target_err} s={r.s:.5f} u_opt={r.u_opt:+.5f} floor={r.refs['bope_floor']/r.s:6.2f}s corner={r.refs['best_corner_regret']/r.s:6.2f}s exact={r.refs['best_corner_exact']} sd_lat={r.refs['sd_latent']:.2f} std_g/s={r.std_g/r.s:.2f} c_a={r.c_a:.4f}")
