"""Diagnosis step 1 (logs only): regret split into g∘h part and a part, query counts, where simulations/duels sit.
Uses a private copy of the snapshot package (code_v5) only for Task ground truth."""
import json, glob, sys, os, collections
sys.path.insert(0, '/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521')
import numpy as np, torch
torch.set_num_threads(1)
from pmpbo.task import Task, TaskConfig
R='/pscratch/sd/i/istewart/prefbo_runs/'
cells=[('suite_lift','RE37_chebyshev_bump_lam3.93_dnat_*',100),('suite_lift','RE37_chebyshev_bump_lam3.45_L10_*',100),('suite_lift','RE37_chebyshev_bump_lam3.14_L20_*',100),
       ('v2_E2_dim_NS0','RE37_chebyshev_bump_lam1_L20_*',60),('v2_E2_dim_NS0','RE37_chebyshev_bump_lam1_L50_*',60),('v2_E2_dim_NS0','RE33_chebyshev_bump_lam1_L50_*',60),('v2_E5_da1','RE37_chebyshev_bump_lam2_L50_*',150)]
tasks={}
def T(cfg):
    k=json.dumps(cfg,sort_keys=True)
    if k not in tasks: tasks[k]=Task(TaskConfig(**cfg))
    return tasks[k]
for d,pat,b in cells:
    agg=collections.defaultdict(list)
    for f in sorted(glob.glob(R+d+'/'+pat+'.json')):
        j=json.load(open(f)); t=T(j['task']); s=j['noise_scale_s']; m=j['method']['name']
        xo=torch.tensor(j['x_opt']).double()[None] if 'x_opt' in j else None
        with torch.no_grad():
            gho=float(t.g(t.h(xo))); ao=float(t.a(xo))
            row={}
            for c in j['checkpoints']:
                if c['n_human'] in (20,60,b):
                    x=torch.tensor(c['x_rec']).double()[None]
                    row[c['n_human']]=((gho-float(t.g(t.h(x))))/s,(ao-float(t.a(x)))/s,c['regret']/s)
            # where are queries? true g∘h deficit of duel designs / simulated designs (adaptive only)
            qs=j['queries']
            Xd=[q[k] for q in qs if q['type']=='D' for k in('x1','x2')]
            Xs=[q['x'] for q in qs if q['type']=='S' and q['how']!='sobol_init']
            ghd=np.nan if not Xd else float(((gho-t.g(t.h(torch.tensor(Xd).double())))/s).median())
            ghdmin=np.nan if not Xd else float(((gho-t.g(t.h(torch.tensor(Xd).double())))/s).min())
            ghs=np.nan if not Xs else float(((gho-t.g(t.h(torch.tensor(Xs).double())))/s).median())
            ghsmin=np.nan if not Xs else float(((gho-t.g(t.h(torch.tensor(Xs).double())))/s).min())
            Xi=[q['x'] for q in qs if q['type']=='S' and q['how']=='sobol_init']
            ghi=np.nan if not Xi else float(((gho-t.g(t.h(torch.tensor(Xi).double())))/s).min())
        agg[m].append(dict(row=row,NS=j['counts']['N_S'],NO=j['counts']['N_O'],ND=j['counts']['N_D'],nad=len(Xs),ghd=ghd,ghdmin=ghdmin,ghs=ghs,ghsmin=ghsmin,ghi=ghi,wall=j['timing'].get('total',np.nan) if isinstance(j['timing'],dict) else np.nan))
    print(f'\n== {d} {pat} (budget {b}); regret in s: total = g∘h part + a part; mean over seeds')
    for m,L in sorted(agg.items()):
        out=f'{m:40s} n={len(L):2d} N_S={np.mean([l["NS"] for l in L]):6.1f} (adaptive {np.mean([l["nad"] for l in L]):5.1f}) N_O={np.mean([l["NO"] for l in L]):5.1f} N_D={np.mean([l["ND"] for l in L]):5.1f} |'
        for n in (20,60,b):
            v=np.array([l['row'][n] for l in L if n in l['row']])
            if len(v): out+=f' @{n}: {v[:,2].mean():5.2f}±{v[:,2].std(ddof=1)/len(v)**.5:4.2f} = gh {v[:,0].mean():5.2f} + a {v[:,1].mean():5.2f} |'
        out+=f' duel-design gh-deficit median {np.nanmean([l["ghd"] for l in L]):5.2f} best {np.nanmean([l["ghdmin"] for l in L]):5.2f}; adaptive-sim median {np.nanmean([l["ghs"] for l in L]):5.2f} best {np.nanmean([l["ghsmin"] for l in L]):5.2f}; init-sim best {np.nanmean([l["ghi"] for l in L]):5.2f}'
        print(out)
