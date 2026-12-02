"""Independent recomputation of the notes/47 primary, S1 and criteria (reviewer, notes/50).
Reads result JSONs directly. Written without reference to analysis/analyse_truss_conf.py."""
import json, glob, os, math, sys, collections
import numpy as np
from scipy import stats
D = '/pscratch/sd/i/istewart/prefbo_runs/v5_truss_conf'
CELLS = {  # (structure, R/H): (a_coords, lam)
 ('TRUSS25','R'):((0,1,5),0.891), ('TRUSS72','R'):((0,4,12),0.747), ('TRUSS120','R'):((0,1,2),3.58),
 ('TRUSS25','H'):((9,11,13),2.27), ('TRUSS72','H'):((16,18,22),3.4), ('TRUSS120','H'):((60,61,62),1.03)}
ARMS = ['sim_design_composite_v3','pbo_v3','pbo_v2_beta1','sim_design_composite_v3_knownS','pbo_v3_knownS','ours_v3_knownS']
SEEDS = list(range(10,30)); STRUCTS=['TRUSS25','TRUSS72','TRUSS120']
R = {}; R20={}; issues=[]; meta=collections.defaultdict(set); nO={}; traj={}
files = glob.glob(D+'/*.json'); print('n files', len(files))
for f in files:
    d = json.load(open(f))
    t = d['task']; key=(t['problem'], None)
    cell=None
    for c,(ac,lam) in CELLS.items():
        if c[0]==t['problem'] and tuple(t['a_coords'])==ac and abs(t['lam']-lam)<1e-12: cell=c
    if cell is None: issues.append(('unknown cell',f)); continue
    if t['g']!='chebyshev' or t['a']!='bump' or t['held_back'] is not None or t['target_err']!=0.3: issues.append(('task',f))
    arm=d['method']['name']; s=d['seed']
    if arm!=d['cli']['method'] or s!=d['cli']['seed'] or d['cli']['budget']!=100 or d['cli']['held_back']!='none' or d['cli']['threads']!=1: issues.append(('cli',f))
    if d['code_version']!='9f44b6cd13255cf5': issues.append(('hash',f))
    cps=d['checkpoints']; ns=[c['n_human'] for c in cps]
    if ns!=list(range(10,101,10)): issues.append(('cps',f,ns))
    if abs(cps[-1]['regret']-d['final']['regret'])>1e-12: issues.append(('final!=cp100',f))
    ss=d['noise_scale_s']; meta[(cell,'uopt')].add(d['u_opt']); meta[(cell,'s')].add(ss)
    R[(cell,arm,s)] = d['final']['regret']/ss
    R20[(cell,arm,s)] = [c for c in cps if c['n_human']==20][0]['regret']/ss
    traj[(cell,arm,s)] = [c['regret']/ss for c in cps]
    # outcome-comparison count from 3 independent sources
    qO = sum(1 for q in d['queries'] if q['type'] not in ('S','D'))
    qtypes = collections.Counter(q['type'] for q in d['queries'])
    nO[(cell,arm,s)] = (d['counts']['N_O'], d['action_split'].get('O'), qO, max(c['N_O'] for c in cps), dict(qtypes), d['counts']['N_D'])
    # told S flag
    meta[(arm,'known')].add(d['method'].get('ka_known_S'))
print('issues', issues[:10], len(issues))
for c in CELLS:
    print(c, 'uopt vals', len(meta[(c,'uopt')]), 's vals', len(meta[(c,'s')]), list(meta[(c,'s')]))
for a in ARMS: print(a, 'ka_known_S', meta[(a,'known')])
miss=[(c,a,s) for c in CELLS for a in ARMS for s in SEEDS if (c,a,s) not in R]; print('missing', miss)
print('query types per arm:')
for a in ARMS:
    agg=collections.Counter(); mx=0
    for c in CELLS:
        for s in SEEDS:
            v=nO[(c,a,s)]; agg.update(v[4]); mx=max(mx, v[0], v[1] or 0, v[2], v[3])
    print('  ',a,dict(agg),'max N_O any source',mx)

def P(regs, armA, armB, cells_by_struct=None):
    """structure-weighted per-seed mean of regret(armA)-regret(armB)"""
    out=[]
    for s in SEEDS:
        sm=[]
        for st in STRUCTS:
            cs=[c for c in CELLS if c[0]==st and (cells_by_struct is None or c[1] in cells_by_struct)]
            if not cs: continue
            sm.append(np.mean([regs[(c,armA,s)]-regs[(c,armB,s)] for c in cs]))
        out.append(np.mean(sm))
    return np.array(out)
def P_structs(regs, A, B, structs, kinds=('R','H')):
    return np.array([np.mean([np.mean([regs[(c,A,s)]-regs[(c,B,s)] for c in CELLS if c[0]==st and c[1] in kinds]) for st in structs]) for s in SEEDS])
def wil(x): return stats.wilcoxon(x, alternative='greater', method='exact', zero_method='wilcox').pvalue
def summ(x): 
    m=x.mean(); se=x.std(ddof=1)/math.sqrt(len(x)); t=stats.t.ppf(.975,len(x)-1)
    return f'mean {m:+.3f} se {se:.3f} t95 [{m-t*se:+.2f},{m+t*se:+.2f}] median {np.median(x):+.3f} >0 {int((x>0).sum())}/{len(x)} p_exact {wil(x):.3g}'
SDC='sim_design_composite_v3'; SDCK='sim_design_composite_v3_knownS'
for lab,regs in (('n=100',R),('n=20',R20)):
    print('=====',lab)
    P1=P(regs,'pbo_v3',SDC); P2=P(regs,'pbo_v2_beta1',SDC); PS=P(regs,'pbo_v3_knownS',SDCK)
    for n,x in (('P1',P1),('P2',P2),('PS',PS)): print(n, summ(x))
    if lab=='n=100':
        pprim=max(wil(P1),wil(P2)); pS=wil(PS)
        ps=sorted([('prim',pprim),('S1',pS)], key=lambda z:z[1])
        adj={ps[0][0]:min(1,2*ps[0][1])}; adj[ps[1][0]]=min(1,max(2*ps[0][1], ps[1][1]))
        print('raw primary p', pprim, 'raw S1 p', pS, 'Holm adj', adj)
        print('P1 per seed', np.round(P1,2)); print('P2 per seed', np.round(P2,2)); print('PS per seed', np.round(PS,2))
        # criterion 3
        K=6; need=math.ceil(2*K/3)
        c3=[(c, np.mean([R[(c,'pbo_v3',s)]-R[(c,SDC,s)] for s in SEEDS]), np.mean([R[(c,'pbo_v2_beta1',s)]-R[(c,SDC,s)] for s in SEEDS])) for c in CELLS]
        for c,a,b in c3: print('  cell',c,f'D1 {a:+.3f} D2 {b:+.3f}')
        print('crit3 both>0 in', sum(1 for _,a,b in c3 if a>0 and b>0),'need',need)
        # criterion 4 (pooled = mean over seeds of structure-weighted)
        print('crit4 R-only D2', P_structs(R,'pbo_v2_beta1',SDC,STRUCTS,('R',)).mean(), 'H-only D2', P_structs(R,'pbo_v2_beta1',SDC,STRUCTS,('H',)).mean())
        for st in STRUCTS:
            rest=[x for x in STRUCTS if x!=st]
            print('crit5 leave out',st, 'D2', P_structs(R,'pbo_v2_beta1',SDC,rest).mean(), 'D1', P_structs(R,'pbo_v3',SDC,rest).mean(), 'DS', P_structs(R,'pbo_v3_knownS',SDCK,rest).mean())
        # S1 components
        for st in STRUCTS: print('S1c struct',st, P_structs(R,'pbo_v3_knownS',SDCK,[st]).mean())
        print('S1d R-only', P_structs(R,'pbo_v3_knownS',SDCK,STRUCTS,('R',)).mean(), 'H-only', P_structs(R,'pbo_v3_knownS',SDCK,STRUCTS,('H',)).mean())
        # HL estimate
        w=[(P2[i]+P2[j])/2 for i in range(20) for j in range(i,20)]; print('HL P2', np.median(w))
        w=[(PS[i]+PS[j])/2 for i in range(20) for j in range(i,20)]; print('HL PS', np.median(w))
        # robustness: S1 without seed 20 (exploratory)
        PSx=np.delete(PS, SEEDS.index(20)); print('PS without seed20', summ(PSx))
        # P2 robustness: sign test, t-test
        print('P2 sign test p', stats.binomtest(int((P2>0).sum()),20,alternative='greater').pvalue, 't-test 1s p', stats.ttest_1samp(P2,0,alternative='greater').pvalue)
        # P2 vs per-seed both
        print('seeds with P1>0 and P2>0', int(((P1>0)&(P2>0)).sum()))
        # descriptive: sdc vs pbo_v3_knownS
        print('sdc vs pbo_v3_knownS', summ(P(R,'pbo_v3_knownS',SDC)))
        for c in CELLS: print('  ', c, np.mean([R[(c,'pbo_v3_knownS',s)]-R[(c,SDC,s)] for s in SEEDS]))
        # ours_v3_knownS D
        for st in STRUCTS:
            dd=[R[(c,'pbo_v3_knownS',s)]-R[(c,'ours_v3_knownS',s)] for c in CELLS if c[0]==st for s in SEEDS]
            dd2=[R[(c,SDCK,s)]-R[(c,'ours_v3_knownS',s)] for c in CELLS if c[0]==st for s in SEEDS]
            # structure median of per-seed structure means
            ps_=[np.mean([R[(c,'pbo_v3_knownS',s)]-R[(c,'ours_v3_knownS',s)] for c in CELLS if c[0]==st]) for s in SEEDS]
            print('ours D',st,'median pooled runs',np.median(dd),'median per-seed struct mean',np.median(ps_),'sdcK-ours median',np.median(dd2))
        for c in CELLS: 
            x=[R[(c,'pbo_v3_knownS',s)]-R[(c,'ours_v3_knownS',s)] for s in SEEDS]; print('  ours D cell',c,f'mean {np.mean(x):+.2f} median {np.median(x):+.2f}')
print('=== mean regret per arm/cell n=100')
for a in ARMS: print(a, ' '.join(f'{c[0]}-{c[1]}:{np.mean([R[(c,a,s)] for s in SEEDS]):.2f}' for c in CELLS))
print('=== max sdc regret', max(R[(c,SDC,s)] for c in CELLS for s in SEEDS), 'min regret all', min(R.values()))
print('sdcK worst', sorted(((R[(c,SDCK,s)],c,s) for c in CELLS for s in SEEDS), reverse=True)[:4])
print('sdcK T72H s20 traj', np.round(traj[(('TRUSS72','H'),SDCK,20)],1))
