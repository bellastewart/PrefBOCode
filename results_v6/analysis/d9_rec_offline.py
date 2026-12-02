"""Offline check (log rebuild, no method run, no human query): recommendation of sim_design_composite_v4s at 100 comparisons
from (i) its own model (focused S_hat + diffuse rest) and (ii) the focused model on S_hat alone. True regret (s) of both."""
import json, glob, sys
sys.path.insert(0, '.')
import torch
torch.set_num_threads(1)
from helpers import data_upto
from pmpbo import models as M
from pmpbo.methods.v4 import Kern4
from pmpbo.methods.core import maximize_fn
from pmpbo import laplace as LP
from pmpbo.scoring import Scorer
R = '/pscratch/sd/i/istewart/prefbo_runs/v6_dev_r2/'
seeds = [int(a) for a in sys.argv[1:]]
for sd in seeds:
    j = json.load(open(glob.glob(R + f'*__sim_design_composite_v4s__b100__s{sd}.json')[0])); s = j['noise_scale_s']
    t, Zw, Zl, nO, nD = data_upto(j, 100)
    qs = j['queries']; Xs = torch.tensor([q['x'] for q in qs if q['type'] == 'S']).double()
    hm = M.fit_outcome_model(Xs, torch.tensor([q['y'] for q in qs if q['type'] == 'S']).double())
    Xd = torch.tensor([q[k] for q in qs if q['type'] == 'D' for k in ('x1', 'x2')]).double()
    S = j['v4']['S_hat_final']; sc = Scorer(t); out = {'seed': sd, 'logged': j['final']['regret'] / s}
    for name, diffuse in (('engine', True), ('S_only', False)):
        pm = LP.PairModel(Kern4(t.m, t.D, S, diffuse=diffuse), Zw, Zl); pm.fit(extra_starts=1, maxiter=100)
        fn = lambda X: pm.mean(M.aug_design(M.h_mean(hm, X), X))
        x = maximize_fn(fn, t.D, seed=1, extra=torch.cat([Xs, Xd, torch.tensor([j['final']['x_rec']]).double()]), raw=1024, restarts=6)
        p = sc.parts(x); out[name] = (round(sc.regret(x) / s, 2), round(p['regret_gh'] / s, 2), round(p['regret_a'] / s, 2))
    print(out, flush=True)
