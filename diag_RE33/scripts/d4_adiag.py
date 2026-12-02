"""(a) why the a-part differs: signed a-coordinate errors, fitted hyperparameters, model diagnostics. E2 NS0 + E5_da4 (same RE37 task)."""
from common import *
import pandas as pd
pd.set_option('display.width',300); pd.set_option('display.max_rows',500)
rows=[r for r in load() if r['dir'] in ('v2_E2_dim_NS0','v2_E5_da4') and r['lift_d'] and r['method'] in ('ours_v2_beta1','pbo_v2_beta1','sim_design_composite_v2_beta1','ours_v2_beta1_exacth')]
out=[]
for r in rows:
    T=get_task(r['task']); d=T.D; ac=list(r['a_coords']); nona=[i for i in range(d) if i not in ac]
    c=np.array([0.3,0.7,0.3,0.7]); xo=np.array(r['x_opt'])
    # gradient of g∘h wrt a coords at optimum (direction the measured part pulls)
    Xg=torch.tensor(xo[None],dtype=torch.double,requires_grad=True); h,_=T._h_a(Xg); T.g(h).sum().backward(); gr=Xg.grad[0].numpy()/T.s
    for i,n in enumerate(r['ck_n']):
        if n not in (20,40,60,100,150): continue
        x=np.array(r['ck_x'][i]); hy=r['ck_hyper'][i]['pref']; dg=r['ck_diag'][i] or {}
        ls=np.array(hy.get('ls_a',hy.get('lengthscale')))
        e=x[ac]-xo[ac]
        out.append(dict(dir=r['dir'][3:],problem=r['problem'],d=d,method=SHORT[r['method']],seed=r['seed'],n=n,
            e0=e[0],e1=e[1],e2=e[2],e3=e[3],pull=float(np.sum(e*np.sign(gr[ac]))/4), n_a_bound=int(((x[ac]<1e-6)|(x[ac]>1-1e-6)).sum()),
            ls_a_med=np.median(ls[ac]),ls_o_med=np.median(ls[nona]),os=hy['outputscale'],rho=hy.get('rho',np.nan),
            ls_y=np.mean(hy.get('ls_y',[np.nan])),corr_a=dg.get('corr_a',np.nan),slope_a=dg.get('slope_a',np.nan),corr_gh=dg.get('corr_gh',np.nan),slope_gh=dg.get('slope_gh',np.nan),corr_U=dg.get('corr_U',np.nan),slope_U=dg.get('slope_U',np.nan),
            g0=gr[ac][0],g1=gr[ac][1],g2=gr[ac][2],g3=gr[ac][3]))
df=pd.DataFrame(out); df.to_pickle('../cache/adiag.pkl')
print('gradient of g∘h (s per unit) at optimum in the a coords:'); print(df.groupby(['problem','d'])[['g0','g1','g2','g3']].first().round(2))
g=df[df.n.isin([20,60,150])].groupby(['dir','problem','d','n','method'])[['e0','e1','e2','e3','pull','n_a_bound','ls_a_med','ls_o_med','os','rho','ls_y','corr_a','slope_a','corr_gh','slope_gh','corr_U','slope_U']].mean().round(3)
print(g.to_string()); g.to_csv('../tables/t4_a_coords_hypers.csv')
