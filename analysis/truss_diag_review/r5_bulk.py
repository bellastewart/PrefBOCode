#!/usr/bin/env python
"""Review of notes/40 claim 'outcomes flat at y~1 over ~99% of the cube': quantiles of true normalised h on uniform samples.
Usage: python r5_bulk.py PKGDIR"""
import sys, torch
sys.path.insert(0, sys.argv[1])
from pmpbo.task import Task, TaskConfig
torch.set_num_threads(1)
for prob in ["TRUSS72", "TRUSS120", "TRUSS25"]:
    t = Task(TaskConfig(problem=prob, g="chebyshev", a="bump", held_back=None, a_coords=(0, 1, 2), lam=0.5))
    X = torch.rand(20000, t.D, generator=torch.Generator().manual_seed(1), dtype=torch.double)
    with torch.no_grad():
        H = torch.cat([t.h(c) for c in X.split(2000)])
    q = torch.quantile(H, torch.tensor([0.01, 0.05, 0.25, 0.5, 0.75, 0.95], dtype=torch.double), dim=0)
    print(prob, "quantiles 1/5/25/50/75/95% per outcome:\n", q.T.numpy().round(3))
    for thr in (0.9, 0.95, 0.99):
        print(f"  frac y>{thr}:", (H > thr).double().mean(0).numpy().round(3))
    print("  frac y<0:", (H < 0).double().mean(0).numpy().round(4), " max:", H.max(0).values.numpy().round(3))
