"""Round-3 development analysis (RE37 only). Regret at 100 comparisons in s; split recomputed from x_rec."""
import json, glob, sys, collections
sys.path.insert(0, '/global/u2/i/istewart/prefBO/code_v5')
import numpy as np, torch
from scipy.stats import wilcoxon
torch.set_num_threads(1)
from pmpbo.task import Task, TaskConfig
T = {}
def task(cfg):
    k = json.dumps(cfg, sort_keys=True)
    if k not in T: T[k] = Task(TaskConfig(**cfg))
    return T[k]
R = collections.defaultdict(dict); CV = collections.defaultdict(set)
files = glob.glob('/pscratch/sd/i/istewart/prefbo_runs/v5_R3_dev/*.json') + [f for f in glob.glob('../results_v5/dev_r1/*.json')]
for f in files:
    j = json.load(open(f)); t = task(j['task']); s = j['noise_scale_s']; m = j['method']['name']; d = t.D
    if j['budget'] != 100: continue
    xo = torch.tensor(j['x_opt']).double()[None]
    def parts(c):
        x = torch.tensor(c['x_rec']).double()[None]
        with torch.no_grad(): return float(t.g(t.h(xo)) - t.g(t.h(x))) / s, float(t.a(xo) - t.a(x)) / s
    NO = j['counts']['N_O']
    c1 = next(c for c in j['checkpoints'] if c['n_human'] >= max(NO, 1))  # first checkpoint at/after the end of stage 1
    fs = j.get('fit_status', {}); lim = sum(v for k, v in fs.items() if k.startswith('not_converged')); ok = fs.get('ok', 0)
    gh, a = parts(j['checkpoints'][-1]); g1, a1 = parts(c1)
    assert j['seed'] not in R[(d, m)], (d, m, j['seed'])
    R[(d, m)][j['seed']] = dict(reg=j['final']['regret'] / s, gh=gh, a=a, NO=NO, g1=g1, a1=a1, n1=c1['n_human'], lim=lim, nfit=lim + ok, wall=j['timing']['total'])
    CV[(d, m)].add(j['code_version'])
se = lambda v: np.std(v, ddof=1) / len(v) ** .5
def col(d, m, k): return np.array([R[(d, m)][s][k] for s in range(10)])
ARMS = ['ours_v3', 'sim_design_composite_v3', 'pbo_v3', 'ours_v3_sparse', 'sim_design_composite_v3_sparse', 'pbo_v3_sparse', 'ours_v3_knownS', 'sim_design_composite_v3_knownS', 'pbo_v3_knownS']
for d in (4, 20, 50):
    print(f'\n== d = {d}: regret @100 (s) = g∘h part + a part; mean ± SE over seeds 0-9')
    for m in ARMS:
        assert sorted(R[(d, m)]) == list(range(10)), (d, m, sorted(R[(d, m)]))
        r = col(d, m, 'reg')
        print(f'  {m:32s} {r.mean():5.2f} ± {se(r):4.2f} = {col(d,m,"gh").mean():5.2f} + {col(d,m,"a").mean():5.2f} | median {np.median(r):5.2f} | N_O {col(d,m,"NO").mean():4.1f} | end of stage 1 (ckpt {col(d,m,"n1").mean():4.1f}): g∘h {col(d,m,"g1").mean():5.2f} a {col(d,m,"a1").mean():5.2f} | fits at iter limit {100*col(d,m,"lim").sum()/max(col(d,m,"nfit").sum(),1):4.1f}% | wall {np.median(col(d,m,"wall")):4.0f} s | [{" ".join("%.2f"%x for x in r)}]')
    for tag, sfx in (('v3', ''), ('R3-A sparse', '_sparse'), ('R3-B knownS', '_knownS')):
        for A, B in ((f'pbo_v3{sfx}', f'ours_v3{sfx}'), (f'sim_design_composite_v3{sfx}', f'ours_v3{sfx}'), (f'pbo_v3{sfx}', f'sim_design_composite_v3{sfx}')):
            dd = col(d, A, 'reg') - col(d, B, 'reg')
            try: p = wilcoxon(dd, alternative='greater', method='exact').pvalue
            except Exception: p = float('nan')
            print(f'    [{tag:11s}] {A} − {B}: {dd.mean():+.2f} ± {se(dd):.2f} ({dd.mean()/se(dd):+.1f} SE; {(dd>0).sum()}/10 seeds; exact one-sided Wilcoxon p = {p:.4f}; leave-one-out mean {min((dd.sum()-x)/9 for x in dd):+.2f}..{max((dd.sum()-x)/9 for x in dd):+.2f})  [{" ".join("%+.2f"%x for x in dd)}]')
    for sfx in ('_sparse', '_knownS'):
        for base in ('ours_v3', 'pbo_v3', 'sim_design_composite_v3'):
            dd = col(d, base, 'reg') - col(d, base + sfx, 'reg')
            print(f'    {base} − {base+sfx}: {dd.mean():+.2f} ± {se(dd):.2f} ({(dd>0).sum()}/10)')
print('\ncode versions:', {k: v for k, v in CV.items() if len(v) > 1 or k[1] in ('ours_v3',)})
