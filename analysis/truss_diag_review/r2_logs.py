#!/usr/bin/env python
"""Review of notes/40, log-only: per arm, counts (S,O,D), stage-1 checkpoint regrets, and whether DESIGN duels involved cliff designs
(true y_stress or y_disp < 0) and who won. Usage: python r2_logs.py PKGDIR"""
import glob, json, sys
import numpy as np, torch
sys.path.insert(0, sys.argv[1])
from pmpbo.task import Task, TaskConfig
torch.set_num_threads(1)
R = "/pscratch/sd/i/istewart/prefbo_runs/v5_bopeprobs_C"
T = {}
for cell in ["TRUSS72_chebyshev", "TRUSS72_target_then_min"]:
    for arm in ["ours_v3_knownS", "ours_v3", "sim_design_composite_v3_knownS", "sim_design_composite_v3", "bope"]:
        rows = []
        for f in sorted(glob.glob(f"{R}/{cell}_bump_*__{arm}__b100__s*.json")):
            d = json.load(open(f)); k = d["task_key"]
            if k not in T: T[k] = Task(TaskConfig(**{**d["task"], "a_coords": tuple(d["task"]["a_coords"])}))
            t = T[k]; s = d["noise_scale_s"]
            D = [q for q in d["queries"] if q["type"] == "D"]
            ncl = nclw = 0
            if D:
                with torch.no_grad():
                    h1 = t.h(torch.tensor([q["x1"] for q in D], dtype=torch.double)); h2 = t.h(torch.tensor([q["x2"] for q in D], dtype=torch.double))
                c1 = (h1[:, 1:] < 0).any(-1); c2 = (h2[:, 1:] < 0).any(-1); lab = torch.tensor([q["label"] for q in D])
                ncl = int((c1 | c2).sum()); nclw = int(((c1 & ~c2 & (lab == 1)) | (c2 & ~c1 & (lab != 1))).sum())
            cr = [round(c["regret"] / s) for c in d["checkpoints"]]
            nh = [c["n_human"] for c in d["checkpoints"]]
            rows.append((d["seed"], d["counts"]["N_S"], d["counts"]["N_O"], d["counts"]["N_D"], ncl, nclw, cr))
        if not rows: continue
        print(f"== {cell} {arm}  checkpoints n_human={nh}")
        print(f"   mean N(S,O,D)=({np.mean([r[1] for r in rows]):.0f},{np.mean([r[2] for r in rows]):.0f},{np.mean([r[3] for r in rows]):.0f}); design duels with a cliff design: {sum(r[4] for r in rows)} / {sum(r[3] for r in rows)}, of which the cliff design WON (vs non-cliff) {sum(r[5] for r in rows)}")
        for r in rows: print(f"   s{r[0]} S,O,D={r[1]},{r[2]},{r[3]} cliffD={r[4]} cliffWon={r[5]} regret traj={r[6]}")
