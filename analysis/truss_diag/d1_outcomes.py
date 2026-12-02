#!/usr/bin/env python
"""Truss failure diagnosis, step 1 (log-only + true task functions; no model refits).

For every truss run of the main arms: true normalised outcomes h(x_rec) at the final recommendation, g(h) and a parts,
number of coordinates at the lower bound, and where h(x_rec) lies relative to (i) the outcomes of every SIMULATED design
of that run and (ii) the outcome profiles shown in OUTCOME duels. Also the same for the first checkpoint where the
regret exceeds the cube-centre regret.

Run: source /pscratch/sd/i/istewart/envs/prefbo/bin/activate; export BOCODE_CACHE_DIR=...;
     python analysis/truss_diag/d1_outcomes.py PKGDIR > analysis/truss_diag/d1_outcomes.out
PKGDIR = a COPY of code_snapshots/v5_bopeprobs (caches of the snapshot are never written).
"""
import glob
import json
import sys

import numpy as np
import torch

sys.path.insert(0, sys.argv[1])
from pmpbo.task import Task, TaskConfig  # noqa: E402

RUNS = "/pscratch/sd/i/istewart/prefbo_runs/v5_bopeprobs_C"
ARMS = ["ours_v3_knownS", "bope", "pbo_v3_knownS", "sim_design_composite_v3_knownS", "ours_v3", "sim_design_composite_v3"]
CELLS = ["TRUSS25_chebyshev", "TRUSS72g_chebyshev", "TRUSS72_chebyshev", "TRUSS120_chebyshev", "TRUSS72_target_then_min", "TRUSS120_target_then_min"]
CENTRE = {"TRUSS25g_chebyshev": 9.26, "TRUSS25_chebyshev": 11.30, "TRUSS72g_chebyshev": 17.97, "TRUSS72_chebyshev": 12.12,
          "TRUSS120_chebyshev": 16.78, "TRUSS72_target_then_min": 33.86, "TRUSS120_target_then_min": 36.11}
tasks = {}


def task_of(d):
    k = d["task_key"]
    if k not in tasks:
        tasks[k] = Task(TaskConfig(**{**d["task"], "a_coords": tuple(d["task"]["a_coords"])}))
    return tasks[k]


def fmt(v):
    return "[" + ", ".join(f"{x:7.2f}" for x in v) + "]"


for cell in CELLS:
    print(f"\n==================== {cell}")
    for arm in ARMS:
        files = sorted(glob.glob(f"{RUNS}/{cell}_bump_*__{arm}__b100__s*.json"))
        rows = []
        for f in files:
            d = json.load(open(f))
            T = task_of(d)
            s = d["noise_scale_s"]
            x = torch.tensor(d["final"]["x_rec"], dtype=torch.double)
            with torch.no_grad():
                y = T.h(x[None])[0]
                gh = float(T.g(y[None])[0])
            Ys = np.array([q["y"] for q in d["queries"] if q["type"] == "S"]) if any(q["type"] == "S" for q in d["queries"]) else None
            Yo = [q for q in d["queries"] if q["type"] == "O"]
            Yo = np.array([q["y1"] for q in Yo] + [q["y2"] for q in Yo]) if Yo else None
            nlb = int((x < 1e-6).sum())
            reg = d["final"]["regret"] / s
            row = dict(seed=d["seed"], reg=reg, gh=d["final"]["regret_gh"] / s, a=d["final"]["regret_a"] / s, nlb=nlb, y=y.numpy(),
                       smin=None if Ys is None else Ys.min(0), smax=None if Ys is None else Ys.max(0),
                       omin=None if Yo is None else Yo.min(0), omax=None if Yo is None else Yo.max(0),
                       NS=d["counts"]["N_S"], NO=d["counts"]["N_O"], ND=d["counts"]["N_D"])
            rows.append(row)
        if not rows:
            continue
        print(f"--- {arm}: mean regret {np.mean([r['reg'] for r in rows]):.1f} s (gh {np.mean([r['gh'] for r in rows]):.1f}, a {np.mean([r['a'] for r in rows]):.2f}); centre {CENTRE[cell]}")
        for r in rows:
            out_s = "" if r["smin"] is None else ("  y<minS:" + "".join("1" if a < b - 1e-9 else "0" for a, b in zip(r["y"], r["smin"])))
            out_o = "" if r["omin"] is None else ("  y<minO:" + "".join("1" if a < b - 1e-9 else "0" for a, b in zip(r["y"], r["omin"])))
            print(f"  s{r['seed']} reg {r['reg']:8.1f} = gh {r['gh']:8.1f} + a {r['a']:6.2f}  nLB {r['nlb']:3d}  N(S,O,D)=({r['NS']},{r['NO']},{r['ND']})  h(x_rec) {fmt(r['y'])}"
                  + ("" if r["smin"] is None else f"  S-range min {fmt(r['smin'])}")
                  + ("" if r["omin"] is None else f"  O-range min {fmt(r['omin'])} max {fmt(r['omax'])}") + out_s + out_o)
