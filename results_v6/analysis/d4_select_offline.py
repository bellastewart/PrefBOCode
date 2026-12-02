"""Offline check of methods/select_S.py on duel data rebuilt from existing logs (no method run, no new human query)."""
import json, sys, time, glob
sys.path.insert(0, '/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v6_dev')
import numpy as np, torch
torch.set_num_threads(1)
from pmpbo.methods.select_S import select_S
from helpers import data_upto
arm = sys.argv[1]; seeds = [int(a) for a in sys.argv[2:]]
srcs = ['/pscratch/sd/i/istewart/prefbo_runs/v5_R3_dev/', '/global/u2/i/istewart/prefBO/results_v5/dev_r1/']
for sd in seeds:
    f = [g for p in srcs for g in glob.glob(p + f'RE37_*L50_*__{arm}__b100__s{sd}.json')][0]
    j = json.load(open(f)); S, th = [], None
    for c in (20, 30, 40, 60, 100):
        t0 = time.time()
        t, Zw, Zl, nO, nD = data_upto(j, c)
        S, th, lg = select_S(Zw, Zl, t.m, t.D, S, None if th is None or len(th) != 2 + t.m + len(S) else th, n_inform=nD)
        print(f"{arm} s{sd} c={c} nD={nD} S={S} exact={S == [0, 1, 2]} false={len(set(S) - {0, 1, 2})} missed={len({0, 1, 2} - set(S))} "
              f"moves={[(mv['dir'], mv['S'], mv['gain']) for mv in lg['moves']]} fits={lg['n_fits']} secs={time.time() - t0:.1f}", flush=True)
