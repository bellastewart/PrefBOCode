#!/usr/bin/env python
"""Truss failure diagnosis, step 4: outcome-GP check for ANY arm with simulations (incl. BoTorch BOPE).

Refits the outcome GP exactly as every arm does (``models.fit_outcome_model`` on the logged simulations up to the
checkpoint) and prints, at the recommendation and at x*, the true h, the posterior mean ĥ and the posterior sd, plus the
standardised error z = (ĥ - h)/sd. One line per run file.

Usage: python d4_hmodel.py PKGDIR RUNFILE...
"""
import json
import sys

import torch

sys.path.insert(0, sys.argv[1])
from pmpbo import models as M  # noqa: E402
from pmpbo.task import Task, TaskConfig  # noqa: E402

torch.set_num_threads(1)
tasks = {}
for f in sys.argv[2:]:
    d = json.load(open(f))
    k = d["task_key"]
    if k not in tasks:
        tasks[k] = Task(TaskConfig(**{**d["task"], "a_coords": tuple(d["task"]["a_coords"])}))
    T, s = tasks[k], d["noise_scale_s"]
    cp = d["checkpoints"][-1]
    Sq = [q for q in d["queries"] if q["type"] == "S"][: cp["N_S"]]
    Xs = torch.tensor([q["x"] for q in Sq], dtype=torch.double)
    Ys = torch.tensor([q["y"] for q in Sq], dtype=torch.double)
    hm = M.fit_outcome_model(Xs, Ys)
    out = []
    with torch.no_grad():
        for name, x in (("rec", cp["x_rec"]), ("opt", d["x_opt"])):
            X = torch.tensor(x, dtype=torch.double)[None]
            ht = T.h(X)[0]
            p = hm.posterior(X.unsqueeze(1))
            hh, sd = p.mean.reshape(-1), p.variance.reshape(-1).sqrt()
            z = (hh - ht) / sd
            out.append(f"{name}: h {[round(v, 2) for v in ht.tolist()]} ĥ {[round(v, 2) for v in hh.tolist()]} sd {[round(v, 2) for v in sd.tolist()]} z {[round(v, 1) for v in z.tolist()]}")
    arm = f.split("/")[-1].split("__")[1]
    cell = f.split("/")[-1].split("_bump")[0]
    print(f"{cell:26s} {arm:32s} s{d['seed']} regret {cp['regret']/s:7.1f} nLB {sum(v < 1e-6 for v in cp['x_rec']):3d} minY_S {[round(v, 1) for v in Ys.min(0).values.tolist()]} | " + " | ".join(out), flush=True)
