"""Offline choice of the inclusion charge kappa for methods/select_S.py (selection on development data, 2 candidates).
Rebuilt duel data (no method run). Prints per (arm, seed, c, kappa) the selected S."""
import json, sys, time, glob, math
sys.path.insert(0, '.')
import torch
torch.set_num_threads(1)
from helpers import data_upto
from pmpbo.methods.select_S import select_S
srcs = ['/pscratch/sd/i/istewart/prefbo_runs/v5_R3_dev/', '/global/u2/i/istewart/prefBO/results_v5/dev_r1/']
arm = sys.argv[1]; seeds = [int(a) for a in sys.argv[2:]]
for sd in seeds:
    f = [g for p in srcs for g in glob.glob(p + f'RE37_*L50_*__{arm}__b100__s{sd}.json')][0]
    j = json.load(open(f))
    for kname in ('BIC', 'AIC'):
        S = []
        for c in (40, 60, 100):
            t0 = time.time(); t, Zw, Zl, nO, nD = data_upto(j, c)
            kap = 0.5 * math.log(nD) if kname == 'BIC' else 1.0
            S, th, lg = select_S(Zw, Zl, t.m, t.D, S, None, n_inform=nD, kappa=kap, max_moves=5)
            print(f"RES arm={arm} seed={sd} kappa={kname} c={c} S={S} exact={int(S == [0, 1, 2])} false={len(set(S) - {0, 1, 2})} missed={len({0, 1, 2} - set(S))} fits={lg['n_fits']} secs={time.time() - t0:.1f}", flush=True)
