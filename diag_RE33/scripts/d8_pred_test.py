"""Prediction test: lifted RE34 and RE41 at d=50, E2 design. ours − pbo by part, per seed."""
from common import *
import glob, pandas as pd
from scipy import stats
pd.set_option('display.width',300)
rec=[]
for f in sorted(glob.glob('/global/u2/i/istewart/prefBO/diag_RE33/runs_pred/*.json')):
    j=json.load(open(f)); T=get_task(j['task']); s=T.s
    xo=np.array(j['x_opt']); gho,ao=parts(T,xo[None])
    for c in j['checkpoints']:
        gh,a=parts(T,np.array(c['x_rec'])[None])
        rec.append(dict(problem=j['task']['problem'],method=SHORT[j['method']['name']],seed=j['seed'],n=c['n_human'],reg=c['regret']/s,gh=(gho[0]-gh[0])/s,a=(ao[0]-a[0])/s,NO=j['counts']['N_O'],NS=j['counts']['N_S'],t=j['timing']['total'],
                        corner=j['refs'].get('best_corner_regret',np.nan)/s,floor=(j['refs'].get('bope_floor') or np.nan)/s))
df=pd.DataFrame(rec); df.to_csv('../tables/t8_prediction_runs.csv',index=False)
for p,G in df.groupby('problem'):
    print('=====',p,'s-units; refs corner/floor:',G.corner.iloc[0].round(2),G.floor.iloc[0].round(2),' mean time',G.groupby('method').t.mean().round(0).to_dict(),'N_O',G[G.method=='ours'].NO.mean())
    print(G[G.n.isin([20,40,60])].pivot_table(index='method',columns='n',values=['reg','gh','a']).round(2).to_string())
    for n in (20,40,60):
        P=G[G.n==n].pivot(index='seed',columns='method',values=['reg','gh','a']).dropna()
        for part in ('reg','gh','a'):
            d=P[part]['ours']-P[part]['pbo']
            w=stats.wilcoxon(d).pvalue if len(d)>5 else np.nan
            print(f"  n={n} {part:3s} ours-pbo = {d.mean():+.2f} ± {d.std(ddof=1)/np.sqrt(len(d)):.2f}  neg {int((d<0).sum())}/{len(d)}  wilcoxon p={w:.3f}")
