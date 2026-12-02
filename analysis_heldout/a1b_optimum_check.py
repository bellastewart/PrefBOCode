"""a1b: independent optimum check per cell (method-free on the hidden U): L-BFGS-B on U started from the cached x_opt and from
the 25 best final/checkpoint recommendations found in ANY log of that cell (all arms). If U is beaten by > 1e-6 s, the cell's
u_opt / x_opt are replaced (a3 rescoring). Output: optimum_check.csv."""
import json, glob, sys, csv, collections
sys.path.insert(0, '/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v5_R3')
import numpy as np, torch
from scipy.optimize import minimize
from pmpbo.task import Task, TaskConfig
torch.set_num_threads(1)
R = '/pscratch/sd/i/istewart/prefbo_runs'
cand = collections.defaultdict(list); info = {}
pats = [f'{R}/v5_heldout_knownS/*.json', f'{R}/v5_heldout_knownS_baselines/*.json', f'{R}/v5_breadth_knownS/*.json']
for pat in pats:
    for f in glob.glob(pat):
        j = json.load(open(f)); t = j['task']; ck = json.dumps({k: t[k] for k in t}, sort_keys=True)
        info.setdefault(ck, (t, j['u_opt'], j['x_opt'], j['noise_scale_s']))
        for c in j['checkpoints']: cand[ck].append((c['U_rec'], c['x_rec']))
rows = []
for ck, (t, uo, xo, s) in info.items():
    c = dict(t); c['a_coords'] = tuple(c['a_coords']); T = Task(TaskConfig(**c))
    best = sorted(cand[ck], key=lambda z: -z[0])
    starts = [xo] + [x for _, x in best[:25]]
    X0 = torch.tensor(starts).double(); r, D = X0.shape
    def f(z):
        Z = torch.tensor(z).view(r, D).requires_grad_(True); v = T.U(Z).sum(); (g,) = torch.autograd.grad(v, Z)
        return -v.item(), -g.reshape(-1).numpy()
    res = minimize(f, X0.reshape(-1).numpy(), jac=True, method='L-BFGS-B', bounds=[(0, 1)] * (r * D), options={'maxiter': 500})
    X = torch.tensor(res.x).view(r, D)
    with torch.no_grad(): U = T.U(X); Uo = float(T.U(torch.tensor(xo).double()[None]))
    i = int(U.argmax()); ub = float(U[i]); xb = X[i]
    with torch.no_grad(): gh = float(T.g(T.h(xb[None]))); a = float(T.a(xb[None]))
    row = dict(problem=t['problem'], g=t['g'], lam=t['lam'], lift_d=t.get('lift_d') or '', D=D, u_opt_cached=uo, U_at_cached_x=Uo, best_logged_U=best[0][0],
               u_polished=ub, improvement_s=(ub - uo) / s, best_logged_minus_uopt_s=(best[0][0] - uo) / s, new_gh=gh, new_a=a, s=s,
               x_new=json.dumps([round(v, 8) for v in xb.tolist()]))
    rows.append(row); print({k: v for k, v in row.items() if k != 'x_new'}, flush=True)
with open('/global/u2/i/istewart/prefBO/analysis_heldout/optimum_check.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
