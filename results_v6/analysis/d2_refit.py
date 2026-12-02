"""Diagnosis 2 (model rebuild from logs; no method run, no query to the simulated human). ours_v3_sparse, lifted RE37
d = 50, comparisons c in {40, 100}. For the duel data up to c:
 (i)  SAAS-MAP neg. log posterior (nlp) at the logged hyperparameters, after a 500-iteration refit from them, and after a
      500-iteration fit from an 'S switched on' start (l_S = 0.5, others 1e4, tau 1e-3). Lower nlp = better MAP.
 (ii) known-S kernel (dim-scaled LogNormal prior on |S| lengthscales) fitted with the TRUE S = {0,1,2} and with 5 random
      3-subsets of the other 47 variables: rank of the true S by penalised Laplace evidence (1 = best)."""
import json, sys, time, glob
sys.path.insert(0, '/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v6_dev')
import numpy as np, torch
torch.set_num_threads(1)
from pmpbo.task import Task, TaskConfig
from pmpbo import models as M, laplace as LP
R = '/pscratch/sd/i/istewart/prefbo_runs/v5_R3_dev/'

def data_upto(j, c):
    t = Task(TaskConfig(**j['task'])); m, D = t.m, t.D
    Xs, Ys, O, Dq, n = [], [], [], [], 0
    for q in j['queries']:
        if q['type'] == 'S': Xs.append(q['x']); Ys.append(q['y']); continue
        if n >= c: break
        (O if q['type'] == 'O' else Dq).append(q); n += 1
    w = lambda q, a, b: (q[a], q[b]) if q['label'] == 1 else (q[b], q[a])
    Xs, Ys = torch.tensor(Xs).double(), torch.tensor(Ys).double()
    hm = M.fit_outcome_model(Xs, Ys); hmean = lambda X: M.h_mean(hm, X)
    Yw = torch.tensor([w(q, 'y1', 'y2')[0] for q in O]).double().reshape(-1, m); Yl = torch.tensor([w(q, 'y1', 'y2')[1] for q in O]).double().reshape(-1, m)
    Xw = torch.tensor([w(q, 'x1', 'x2')[0] for q in Dq]).double(); Xl = torch.tensor([w(q, 'x1', 'x2')[1] for q in Dq]).double()
    with torch.no_grad():
        Zw = torch.cat([M.aug_outcome(Yw, D), M.aug_design(hmean(Xw), Xw)]); Zl = torch.cat([M.aug_outcome(Yl, D), M.aug_design(hmean(Xl), Xl)])
    return t, Zw, Zl, len(O), len(Dq)

def nlp(pm): 
    with torch.no_grad(): return float(pm.neg_log_post(pm.theta))
def active(pm, kern):
    return [int(i) for i in np.where(pm.theta[kern.a0:kern.n_base].exp().numpy() < 5)[0]]

seeds = [int(a) for a in sys.argv[1:]] or list(range(10))
for sd in seeds:
    j = json.load(open(glob.glob(R + f'RE37_*L50_*__ours_v3_sparse__b100__s{sd}.json')[0]))
    for c in (40, 100):
        t0 = time.time()
        t, Zw, Zl, nO, nD = data_upto(j, c); m, D = t.m, t.D
        h = [cp for cp in j['checkpoints'] if cp['n_human'] == c][0]['hyper']['pref']
        th_log = torch.tensor([h['outputscale'], h['rho']] + h['ls_y'] + h['ls_a'] + [h['tau']]).double().log()
        ks = LP.Kern('joint', m=m, D=D, saas=True)
        pm0 = LP.PairModel(ks, Zw, Zl, theta=th_log)
        r = {'seed': sd, 'c': c, 'nO': nO, 'nD': nD, 'nlp_logged': nlp(pm0), 'act_logged': active(pm0, ks)}
        pm1 = LP.PairModel(ks, Zw, Zl, theta=th_log); pm1.fit(extra_starts=0, maxiter=500)
        r.update(nlp_refit=nlp(pm1), act_refit=active(pm1, ks), tau_refit=float(pm1.theta[-1].exp()))
        th_s = th_log.clone(); th_s[ks.a0:ks.n_base] = np.log(1e4); th_s[ks.a0:ks.a0 + 3] = np.log(0.5); th_s[-1] = np.log(1e-3)
        pm2 = LP.PairModel(ks, Zw, Zl, theta=th_s); pm2.fit(extra_starts=0, maxiter=500)
        r.update(nlp_Sstart=nlp(pm2), act_Sstart=active(pm2, ks))
        rng = np.random.default_rng(1000 + sd)
        sets = [[0, 1, 2]] + [sorted(rng.choice(np.arange(3, D), 3, replace=False).tolist()) for _ in range(5)]
        ev = []
        for S in sets:
            kk = LP.Kern('joint', m=m, D=D, a_dims=S)
            pm = LP.PairModel(kk, Zw, Zl); pm.fit(extra_starts=1, maxiter=200); ev.append(nlp(pm))
        r.update(nlp_knownS_true=ev[0], nlp_knownS_rand=[round(e, 1) for e in ev[1:]], rank_true=int(1 + sum(e < ev[0] for e in ev[1:])), secs=round(time.time() - t0, 1))
        print({k: (round(v, 2) if isinstance(v, float) else v) for k, v in r.items()}, flush=True)
