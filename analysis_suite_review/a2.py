from common import *
import pandas as pd
B=block('suite_breadth'); C=cells(B)
fz=json.load(open('/global/u2/i/istewart/prefBO/suite/frozen_breadth.json'))['tasks']
meta={}
for t in fz:
    a='hb' if t['a']!='bump' else 'bump'+''.join(map(str,t['a_coords']))
    meta[(t['problem'],t['g'],a,t['lam'],'nat')]=t
tasks=sorted({k[0] for k in C}); assert set(tasks)==set(meta), (set(tasks)^set(meta))
for t in tasks:
    r=C[(t,'bope')][0]; assert abs(r['s']-meta[t]['s'])<1e-12 and abs(r['u_opt']-meta[t]['u_opt'])<1e-12 and r['task_key']==meta[t]['key']
print("frozen list == run list; s,u_opt,key match")
M={'R%d'%n:(lambda r,n=n: reg(r)[n//10-1]) for n in range(10,101,10)}; M['AUC']=auc
def paired(t,A,Bm,f):
    return np.array([f(C[(t,A)][s])-f(C[(t,Bm)][s]) for s in range(20)])
def summary(A,Bm,metric,tasks=tasks,verbose=True):
    f=M[metric]; rows=[]
    for t in tasks:
        d=paired(t,A,Bm,f); rows.append((t,d.mean(),d.std(ddof=1)/np.sqrt(len(d)),(d<0).sum()))
    df=pd.DataFrame(rows,columns=['task','mean','se','nA']); df['problem']=[t[0] for t in df.task]
    Dp=df.groupby('problem')['mean'].mean()
    n=len(Dp); ci=stats.t.ppf(.975,n-1)*Dp.std(ddof=1)/np.sqrt(n)
    p=wil_exact(Dp.values); 
    ps=stats.wilcoxon(Dp.values,mode='exact').pvalue if n>1 else np.nan
    out=dict(A=A,B=Bm,metric=metric,mean=Dp.mean(),lo=Dp.mean()-ci,hi=Dp.mean()+ci,sd=Dp.std(ddof=1),nprob_A=(Dp<0).sum(),n=n,p=p,p_scipy=ps,ntask_A=(df['mean']<0).sum(),ptask=stats.wilcoxon(df['mean'].values).pvalue)
    return out,df,Dp
if __name__=="__main__":
    pd.set_option('display.width',250); pd.set_option('display.max_rows',500)
    res=[]
    for A,Bm in [('ours_v2_beta1','bope'),('ours_v2_beta1','pbo_v2_beta1'),('ours_v2_beta1','pbo_eubo'),('ours_v2_beta1','sim_design_composite_v2_beta1'),('ours_v2_beta1_exacth','ours_v2_beta1'),('ours_v2_beta1_exacth','pbo_v2_beta1'),('sim_design_composite_v2_beta1','pbo_v2_beta1'),('pbo_v2_beta1','pbo_eubo'),('sim_design_composite_v2_beta1_exacth','sim_design_composite_v2_beta1'),('oracle','ours_v2_beta1')]:
        for m in ['R10','R20','R30','R40','R50','R60','R80','R100','AUC']:
            o,_,Dp=summary(A,Bm,m); res.append(o)
    R=pd.DataFrame(res); print(R.round(4).to_string())
    R.to_csv('breadth_cross_problem.csv',index=False)
    for A,Bm,m in [('ours_v2_beta1','bope','R100'),('ours_v2_beta1','pbo_v2_beta1','AUC'),('ours_v2_beta1','pbo_v2_beta1','R100'),('ours_v2_beta1','pbo_v2_beta1','R20'),('ours_v2_beta1','pbo_eubo','R100'),('ours_v2_beta1','pbo_eubo','AUC')]:
        o,df,Dp=summary(A,Bm,m); print(A,Bm,m); print(Dp.round(3).to_dict())
    pT1=summary('ours_v2_beta1','bope','R100')[0]['p']; pT2=summary('ours_v2_beta1','pbo_v2_beta1','AUC')[0]['p']
    print('T1,T2 raw',pT1,pT2,'Holm',holm([pT1,pT2]))
    # diff vs project paired.csv
    P=pd.read_csv('../suite/analysis_breadth/paired.csv'); print(P.columns.tolist()); print(P.head(2).to_string())
