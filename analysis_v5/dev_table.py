"""Development table: regret at a checkpoint (s units) split into g∘h part + a part, query counts, wall time; paired differences.
    python dev_table.py [--at 100] [--seeds 0 1 2] DIR_OR_GLOB ...
The split is recomputed from x_rec with the task's hidden functions (works for logs without regret_gh / regret_a)."""
import json, glob, sys, os, collections, argparse
sys.path.insert(0, '/global/u2/i/istewart/prefBO/code_v5')
import numpy as np, torch
torch.set_num_threads(1)
from pmpbo.task import Task, TaskConfig
ap = argparse.ArgumentParser(); ap.add_argument('paths', nargs='+'); ap.add_argument('--at', type=int, default=100); ap.add_argument('--seeds', type=int, nargs='*', default=None)
ap.add_argument('--problem', default='RE37'); a = ap.parse_args()
T = {}
def task(cfg):
    k = json.dumps(cfg, sort_keys=True)
    if k not in T: T[k] = Task(TaskConfig(**cfg))
    return T[k]
rows = collections.defaultdict(dict)
for p in a.paths:
    for f in sorted(glob.glob(p if '*' in p else os.path.join(p, '*.json'))):
        j = json.load(open(f))
        if j['task']['problem'] != a.problem or (a.seeds is not None and j['seed'] not in a.seeds): continue
        cps = [c for c in j['checkpoints'] if c['n_human'] == a.at]
        if not cps: continue
        c = cps[0]; t = task(j['task']); s = j['noise_scale_s']
        with torch.no_grad():
            if 'derived_from' in j:  # rescored log: x_opt in the file is the SOURCE task's optimum
                from pmpbo.scoring import Scorer
                xo = Scorer(t).x_opt.double()[None]
            else:
                xo = torch.tensor(j['x_opt']).double()[None]
            x = torch.tensor(c['x_rec']).double()[None]
            gh = float(t.g(t.h(xo)) - t.g(t.h(x))) / s; aa = float(t.a(xo) - t.a(x)) / s
        cell = (j['task']['lift_d'] or t.D, j['task']['lam'], tuple(j['task']['a_coords']))
        name = j['method']['name'] + ('' if j['budget'] == a.at else f"[b{j['budget']}]") + (' (rescored)' if 'derived_from' in j else '')
        rows[(cell, name)][j['seed']] = dict(reg=c['regret'] / s, gh=gh, a=aa, NO=c['N_O'], NS=c['N_S'], wall=c.get('wall_s', np.nan), tot=(c.get('wall_s', np.nan) if j['budget'] != a.at else j['timing'].get('total', np.nan)))
se = lambda v: np.std(v, ddof=1) / len(v) ** .5 if len(v) > 1 else float('nan')
cells = sorted({k[0] for k in rows})
for cell in cells:
    print(f'\n== d={cell[0]} lam={cell[1]} a_coords={cell[2]}  @ {a.at} comparisons (regret in s = g∘h part + a part)')
    for (c, name), R in sorted(rows.items()):
        if c != cell: continue
        v = lambda k: np.array([R[s][k] for s in sorted(R)])
        print(f'  {name:42s} seeds {",".join(map(str, sorted(R))):20s} regret {v("reg").mean():6.2f} ± {se(v("reg")):4.2f} = {v("gh").mean():6.2f} + {v("a").mean():5.2f} | N_O {v("NO").mean():5.1f} N_S {v("NS").mean():6.1f} | wall {np.median(v("tot")):6.0f} s  [{" ".join("%.2f" % x for x in v("reg"))}]')
    for A, B in [('pbo_v3', 'ours_v3'), ('sim_design_composite_v3', 'ours_v3'), ('pbo_v3', 'sim_design_composite_v3'), ('ours_v3_O30', 'ours_v3'), ('pbo_v2_beta1', 'ours_v2_beta1'), ('ours_v2_beta1', 'ours_v3'), ('pbo_v2_beta1', 'pbo_v3'), ('bope_then_pick', 'ours_v3')]:
        if (cell, A) in rows and (cell, B) in rows:
            ss = sorted(set(rows[(cell, A)]) & set(rows[(cell, B)]))
            if len(ss) > 1:
                dd = np.array([rows[(cell, A)][s]['reg'] - rows[(cell, B)][s]['reg'] for s in ss])
                print(f'    paired {A} − {B}: {dd.mean():+.2f} ± {se(dd):.2f} s  ({(dd > 0).sum()}/{len(dd)} seeds favour {B})')
