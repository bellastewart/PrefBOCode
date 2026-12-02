from common import *
import pandas as pd
pd.set_option('display.width',250)
FS=json.load(open('/global/u2/i/istewart/prefBO/suite/frozen_sweeps.json'))
idx={}
for r in recs:
    idx.setdefault((r['task_key'],r['lift_d'],mname(r),r['seed']),r)
def get(task,m,s): return idx.get((task['key'],task.get('lift_d'),m,s))
def R100(r): return reg(r)[-1]
def Rn(n): return lambda r: reg(r)[n//10-1]
def N3(r): return Nt(r,3)
def N1(r): return Nt(r,1)
def arms_of(chain):
    xs=sorted({a['x'] for a in chain['arms']}); out=[]
    for x in xs:
        t=[a for a in chain['arms'] if a['x']==x][0]['task']; out.append((x,t))
    return out
def vals(chain,m,f):
    A=arms_of(chain); return np.array([[f(get(t,m,s)) for (x,t) in A] for s in range(10)]),np.array([x for x,_ in A])
def slope_test(chain,fa,name,pred):
    # fa: function(task, seed) -> metric
    A=arms_of(chain); xs=np.array([x for x,_ in A],float)
    Y=np.array([[fa(t,s) for (x,t) in A] for s in range(10)])
    sl=np.array([np.polyfit(xs,y,1)[0] for y in Y]); p=wil_exact(sl)
    return dict(test=name,chain=chain['id'],pred=pred,slope=sl.mean(),se=sl.std(ddof=1)/10**.5,npos=(sl>0).sum(),p=p,arm_means=np.round(Y.mean(0),2).tolist(),arm_se=np.round(Y.std(0,ddof=1)/10**.5,2).tolist())
def diff(mA,mB,f): return lambda t,s: f(get(t,mA,s))-f(get(t,mB,s))
def single(m,f): return lambda t,s: f(get(t,m,s))
O,P,S,X,Bp='ours_v2_beta1','pbo_v2_beta1','sim_design_composite_v2_beta1','ours_v2_beta1_exacth','bope'
T=[]
blk={b['name']:b for b in FS['blocks']}
for c in blk['B_lambda']['chains']:
    T.append(slope_test(c,diff(O,P,auc),'B1','+')); T.append(slope_test(c,diff(O,Bp,R100),'B2','-'))
for c in blk['C_da']['chains']:
    T.append(slope_test(c,single(O,auc),'C1','+')); T.append(slope_test(c,diff(O,P,auc),'C3','+'))
for c in blk['D_lift']['chains']:
    T.append(slope_test(c,diff(P,O+'+NS',auc),'D1','+'))
df=pd.DataFrame(T); df['holm14']=holm(df.p.values)
print(df[['test','chain','pred','slope','se','npos','p','holm14','arm_means','arm_se']].round(4).to_string())
df.to_csv('sweep_tests.csv',index=False)
if __name__=='__main__':
    print("\n== B extra: per arm ours-pbo AUC, relative saving, R20 diff, N3 medians, exacth-ours, simdesign-pbo, ours-bope 2SE at x=1")
    for c in blk['B_lambda']['chains']:
        print(c['id'])
        for x,t in arms_of(c):
            d=np.array([auc(get(t,O,s))-auc(get(t,P,s)) for s in range(10)]); ds=np.array([auc(get(t,S,s))-auc(get(t,P,s)) for s in range(10)])
            d20=np.array([Rn(20)(get(t,O,s))-Rn(20)(get(t,P,s)) for s in range(10)])
            pa=np.mean([auc(get(t,P,s)) for s in range(10)]); oa=np.mean([auc(get(t,O,s))for s in range(10)])
            e=np.array([auc(get(t,X,s))-auc(get(t,O,s)) for s in range(10)]); eP=np.array([auc(get(t,X,s))-auc(get(t,P,s)) for s in range(10)])
            b=np.array([R100(get(t,O,s))-R100(get(t,Bp,s)) for s in range(10)])
            n3=[np.median([N3(get(t,m,s)) for s in range(10)]) for m in (O,P,X)]; n1=[np.median([N1(get(t,m,s)) for s in range(10)]) for m in (O,P,X)]
            se=lambda v: v.std(ddof=1)/len(v)**.5
            print('  x=%+d lam=%-5s cost=%.1f sdU=%.1f | AUC ours %.2f pbo %.2f | ours-pbo %.2f±%.2f (rel saving %+.0f%%) [sd-pbo %.2f±%.2f; exh-pbo %.2f±%.2f] | R20 diff %.2f±%.2f | N3 med o/p/x %s N1 %s | exh-ours AUC %.2f±%.2f | ours-bope R100 %.2f±%.2f'%(x,t['lam'],t['cost_s'],t['sdU_s'],oa,pa,d.mean(),se(d),100*(pa-oa)/pa,ds.mean(),se(ds),eP.mean(),se(eP),d20.mean(),se(d20),n3,n1,e.mean(),se(e),b.mean(),se(b)))
    print("\n== C extra")
    for c in blk['C_da']['chains']:
        print(c['id'])
        for m in (O,P,X,S):
            r=slope_test(c,single(m,auc),'AUC slope','')
            n3=[np.median([N3(get(t,m,s)) for s in range(10)]) for x,t in arms_of(c)]; n1=[np.median([N1(get(t,m,s)) for s in range(10)]) for x,t in arms_of(c)]
            print('  %-32s AUC by d_a %s slope %.3f±%.3f p=%.3f | N3 med %s N1 med %s | R100 %s'%(m,r['arm_means'],r['slope'],r['se'],r['p'],n3,n1,np.round([np.mean([R100(get(t,m,s)) for s in range(10)]) for x,t in arms_of(c)],2)))
        print('   lam per arm',[t['lam'] for x,t in arms_of(c)],'cost',[round(t['cost_s'],1) for x,t in arms_of(c)],'sdU/s',[round(t['sdU_s'],1) for x,t in arms_of(c)],'corner',[round(t['corner_s'],1) for x,t in arms_of(c)])
    print("\n== D extra")
    for c in blk['D_lift']['chains']:
        print(c['id'],'x=',[round(2**x) for x,_ in arms_of(c)])
        for m in (O,O+'+NS',S,S+'+NS',P,X,S+'_exacth',Bp):
            r=slope_test(c,single(m,auc),'','')
            A=arms_of(c)
            print('  %-40s AUC %s (se %s) slope %.2f±%.2f | R100 %s | N3 med %s | N_S %s'%(m,r['arm_means'],r['arm_se'],r['slope'],r['se'],np.round([np.mean([R100(get(t,m,s)) for s in range(10)]) for x,t in A],2),[np.median([N3(get(t,m,s)) for s in range(10)]) for x,t in A],[round(np.mean([get(t,m,s)['counts']['N_S'] for s in range(10)])) for x,t in A]))
        A=arms_of(c)
        for mA,mB,lab in [(P,O+'+NS','pbo - ours+NS'),(P,O,'pbo - ours'),(P,S,'pbo - simdes'),(P,S+'+NS','pbo - simdes+NS'),(X,O+'+NS','exh - ours+NS'),(X,P,'exh - pbo'),(P,S+'_exacth','pbo - sd_exh')]:
            for f,fn in ((auc,'AUC'),(R100,'R100')):
                D=np.array([[f(get(t,mA,s))-f(get(t,mB,s)) for x,t in A] for s in range(10)])
                sl=np.array([np.polyfit([x for x,_ in A],y,1)[0] for y in D])
                print('    %-18s %-4s per arm %s ± %s ; slope %.3f±%.3f p=%.3f'%(lab,fn,np.round(D.mean(0),2),np.round(D.std(0,ddof=1)/10**.5,2),sl.mean(),sl.std(ddof=1)/10**.5,wil_exact(sl)))
        # D2
        d2=np.array([auc(get(A[-1][1],O+'+NS',s))-auc(get(A[0][1],O+'+NS',s)) for s in range(10)]); print('    D2: ours+NS AUC(d=20)-AUC(native) = %.2f±%.2f ; N3 med %s -> %s'%(d2.mean(),d2.std(ddof=1)/10**.5,np.median([N3(get(A[0][1],O+'+NS',s)) for s in range(10)]),np.median([N3(get(A[-1][1],O+'+NS',s)) for s in range(10)])))
        print('    fit-limit runs by arm (ours+NS / pbo):',[(sum(1 for s in range(10) if any(k.startswith('not_conv') for k in (get(t,O+'+NS',s)['fit_status'] or {}))),sum(1 for s in range(10) if any(k.startswith('not_conv') for k in (get(t,P,s)['fit_status'] or {})))) for x,t in A])
