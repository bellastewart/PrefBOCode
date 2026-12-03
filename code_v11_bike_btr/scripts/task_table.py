#!/usr/bin/env python
"""Task screening table (review notes/12, items 4 and 5): for each candidate task, the numbers that decide whether it
can show the paper's effects at all. Computed from the hidden functions only; no method is run.

    python scripts/task_table.py --problems RE37 RE32 RE33 RE34 RE41 --lams 1 [--a bump --a-coords 0 1] [--lift-ds 20]

Columns (regrets in units of the noise scale s):
  sd(U)/s            latent standard deviation the preference models have to represent
  err random         Bradley-Terry error rate on random pairs of designs
  BOPE floor / s     regret of the maximiser of g(h(x)) alone: must be clearly > 0 for "ignoring a costs something"
  best corner / s    regret of the best cube vertex: must be clearly > 0, otherwise corner-seeking methods win by geometry
  on boundary        number of coordinates of the optimum within 1e-3 of a bound
Selection rule (stated before any method is run on these tasks): keep a task iff BOPE floor >= 3 s, best corner >= 3 s
and 2 <= sd(U)/s <= 30.
"""
import argparse
import os
import sys
import warnings

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
warnings.filterwarnings("ignore")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--problems", nargs="+", default=["RE37"])
    ap.add_argument("--gs", nargs="+", default=["chebyshev"])
    ap.add_argument("--lams", type=float, nargs="+", default=[1.0])
    ap.add_argument("--a", default="held_back")
    ap.add_argument("--a-coords", type=int, nargs="*", default=[0, 1])
    ap.add_argument("--lift-ds", type=int, nargs="*", default=[0])
    ap.add_argument("--target-err", type=float, default=0.3)
    a = ap.parse_args()
    import torch

    from pmpbo.problems import sobol
    from pmpbo.scoring import get_optimum, get_refs
    from pmpbo.task import Task, TaskConfig

    print("| task | d | s | sd(U)/s | err random | BOPE floor / s | best corner / s | on boundary | keep |")
    print("| --- | --- | --- | --- | --- | --- | --- | --- | --- |")
    for p in a.problems:
        for g in a.gs:
            for lam in a.lams:
                for ld in a.lift_ds:
                    cfg = TaskConfig(problem=p, g=g, a=a.a, a_coords=tuple(a.a_coords), lam=lam, lift_d=ld or None, target_err=a.target_err)
                    try:
                        t = Task(cfg)
                        o, r = get_optimum(t), get_refs(t)
                        X = sobol(4096, t.D, 7)
                        with torch.no_grad():
                            U = t.U(X)
                        sd = U.std().item() / t.s
                        perm = torch.randperm(len(U), generator=torch.Generator().manual_seed(0))
                        err = torch.sigmoid(-(U - U[perm]).abs() / t.s).mean().item()
                        xo = torch.tensor(o["x_opt_native"])
                        nb = int(((xo < 1e-3) | (xo > 1 - 1e-3)).sum())
                        fl, bc = r["bope_floor"] / t.s, r["best_corner_regret"] / t.s
                        keep = fl >= 3 and bc >= 3 and 2 <= sd <= 30
                        tag = f"{p}, {g}, a={a.a}{list(a.a_coords) if a.a != 'held_back' else ''}, λ={lam:g}" + (f", lifted" if ld else "")
                        print(f"| {tag} | {t.D} | {t.s:.4g} | {sd:.1f} | {err:.3f} | {fl:.1f} | {bc:.1f}{'' if r['best_corner_exact'] else ' (≤)'} | {nb}/{len(xo)} | {'yes' if keep else 'no'} |")
                    except Exception as e:  # noqa: BLE001
                        print(f"| {p}, {g}, λ={lam:g} | – | error: {type(e).__name__}: {str(e)[:60]} | | | | | | no |")


if __name__ == "__main__":
    main()
