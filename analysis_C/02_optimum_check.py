#!/usr/bin/env python
"""Independent check of the cached feasible optima of the four C1 tasks (analyst's own search, different seeds and
settings than the author's): differential evolution on an exact penalty (6 seeds, popsize 60), then a feasible-only
shrinking Gaussian polish started from (a) the DE end points, (b) the cached optimum, (c) the best feasible design
found in any of the 840 logs. Output: optimum_check.json (excess over the cached optimum in units of s).

usage: python 02_optimum_check.py <snapshot_copy_dir>
"""
import json
import os
import sys

import numpy as np
import pandas as pd
import torch
from scipy.optimize import differential_evolution

sys.path.insert(0, sys.argv[1])
from pmpbo.task import Task, TaskConfig  # noqa: E402

torch.set_num_threads(1)
OUT = os.path.dirname(os.path.abspath(__file__))
R = pd.read_csv(f"{OUT}/runs.csv")
best_logged = json.load(open(f"{OUT}/best_feasible.json"))
res = {}
for key in sorted(R[R.setting == "main"].task_key.unique()):
    kd = key.split("|")
    cfg = json.loads(kd[0])
    lam = float(kd[1].split("=")[1])
    cfg = {k: v for k, v in cfg.items()}
    cfg["a_coords"] = tuple(cfg["a_coords"])
    T = Task(TaskConfig(**cfg, lam=lam))
    assert T.cfg.key() == key
    d, s = T.d_native, T.s
    # cached optimum of the MAIN key, read straight from the read-only snapshot (not through a writable copy)
    cached = json.load(open("/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v3_ca90ac5/pmpbo/data/optima.json"))[key]
    hid = f"{cfg['problem']}|{cfg['a']}|lam={lam:g}"

    def fU(X):
        with torch.no_grad():
            X = torch.as_tensor(X, dtype=torch.double)
            return torch.where(T.feasible(X), T.U(X), torch.full(X.shape[:-1], -float("inf"), dtype=torch.double))

    def de_obj(Z):
        with torch.no_grad():
            X = torch.tensor(Z.T)
            return (-(T.U(X) - 1e3 * s * T.constraints(X).clamp_min(0).sum(-1))).numpy()

    starts = [torch.tensor(cached["x_opt_native"]), torch.tensor(best_logged[hid]["x"])]
    de = []
    for seed in range(100, 106):
        r = differential_evolution(de_obj, [(0.0, 1.0)] * d, popsize=60, maxiter=600, tol=1e-12, seed=seed, vectorized=True, updating="deferred", polish=False,
                                   mutation=(0.4, 1.0), recombination=0.8)
        starts.append(torch.tensor(r.x))
        de.append(float(-r.fun))
    gen = torch.Generator().manual_seed(7)
    best_u, best_x = -np.inf, None
    finals = []
    for x0 in starts:
        xb = x0.clone().double()
        ub = float(fU(xb.unsqueeze(0)))
        for sd in (1e-1, 3e-2, 1e-2, 3e-3, 1e-3, 3e-4, 1e-4, 3e-5, 1e-5, 1e-6):
            for _ in range(8):
                Pn = (xb + sd * torch.randn(4096, d, generator=gen, dtype=torch.double)).clamp(0, 1)
                # also coordinate-sparse moves (boundary optima: move few coordinates at a time)
                mask = (torch.rand(4096, d, generator=gen) < 0.3).double()
                Pn = torch.cat([Pn, (xb + sd * mask * torch.randn(4096, d, generator=gen, dtype=torch.double)).clamp(0, 1)])
                up = fU(Pn)
                if float(up.max()) > ub:
                    xb, ub = Pn[up.argmax()].clone(), float(up.max())
        finals.append(ub)
        if ub > best_u:
            best_u, best_x = ub, xb
    res[hid] = {"cached_u_opt": cached["u_opt"], "analyst_best_feasible_U": best_u, "excess_over_cached_in_s": (best_u - cached["u_opt"]) / s,
                "finals_minus_cached_in_s": [(f - cached["u_opt"]) / s for f in finals], "de_penalised_minus_cached_in_s": [(v - cached["u_opt"]) / s for v in de],
                "x": best_x.tolist(), "x_cached": cached["x_opt_native"], "s": s,
                "n_coords_on_boundary_cached": int(sum((np.array(cached["x_opt_native"]) < 1e-3) | (np.array(cached["x_opt_native"]) > 1 - 1e-3)))}
    print(hid, json.dumps({k: v for k, v in res[hid].items() if k not in ("x",)}), flush=True)
json.dump(res, open(f"{OUT}/optimum_check.json", "w"), indent=1)
