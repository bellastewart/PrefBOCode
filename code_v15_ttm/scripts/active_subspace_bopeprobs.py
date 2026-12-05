#!/usr/bin/env python
"""Effective dimension of h and of g(h) (notes/33): eigenvalues of C = E[grad f grad f^T] over 512 Sobol designs
(active-subspace matrix, unit-cube coordinates); reports the number of eigen-directions holding 90 / 99 / 99.9 % of
trace(C). A lifted task h0(Ax) has rank(C) <= d0 exactly. Method-free.   python scripts/active_subspace_bopeprobs.py"""
import json, os, sys, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import torch
torch.set_num_threads(1)
from pmpbo.problems import sobol
from pmpbo.task import Task, TaskConfig
cells = [("TRUSS25g", None), ("TRUSS25", None), ("TRUSS72g", None), ("TRUSS72", None), ("TRUSS120", None), ("RE37", 50), ("RE37", 20)]
for p, lift in cells:
    t = Task(TaskConfig(problem=p, g="chebyshev", a="none", held_back=None if p.startswith("TRUSS") else -1, lam=0.0, lift_d=lift))
    X = sobol(512, t.D, 9).requires_grad_(True)
    H = t.h(X)
    out = {"problem": p, "d": t.D}
    for name, f in [("gh", t.g(H))] + [(f"h{j}", H[:, j]) for j in range(H.shape[1])]:
        (G,) = torch.autograd.grad(f.sum(), X, retain_graph=True)
        ev = torch.linalg.eigvalsh(G.T @ G / len(G)).flip(0).clamp_min(0)
        c = ev.cumsum(0) / ev.sum()
        out[name] = [int((c < q).sum()) + 1 for q in (0.9, 0.99, 0.999)]
    print(json.dumps(out), flush=True)
