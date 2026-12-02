#!/usr/bin/env python
"""v4 task table for the sequences of pmpbo/sequence.py: screening numbers per problem (rule of notes/13, section 7),
a check of the centre-selection rule, and the overlap of the achievable outcome regions. No method is run.

    python scripts/transfer_tasks.py RE33_far RE33_shift RE37_far > results_v4/task_table.md
"""
import os
import sys
import warnings
from dataclasses import replace

warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import torch  # noqa: E402

from pmpbo.problems import sobol  # noqa: E402
from pmpbo.scoring import get_optimum, get_refs  # noqa: E402
from pmpbo.sequence import CENTERS, SEQUENCES, sequence_tasks  # noqa: E402
from pmpbo.task import Task  # noqa: E402

torch.set_num_threads(1)
R = 0.1  # outcome-space radius (normalised outcome units) for "covered"


def screen(cfg):
    t = Task(cfg)
    o, r = get_optimum(t), get_refs(t)
    U = t.U(sobol(4096, t.D, 5))
    xo = torch.tensor(o["x_opt_native"])
    d = dict(s=t.s, sd=float(U.std() / t.s), floor=r["bope_floor"] / t.s, corner=r["best_corner_regret"] / t.s,
             nb=int(((xo < 1e-6) | (xo > 1 - 1e-6)).sum()), u_opt=o["u_opt"], x_opt=xo)
    d["keep"] = d["floor"] >= 3 and d["corner"] >= 3 and 2 <= d["sd"] <= 30
    return t, d


def main(names):
    for name in names:
        cfgs = sequence_tasks(name)
        print(f"\n### Sequence `{name}` ({cfgs[0].problem}, g = {cfgs[0].g}, lambda = {cfgs[0].lam:g}, K = {len(cfgs)})\n")
        print("| k | envelope (native unit cube) | bump centre | s | sd(U)/s | BOPE floor / s | best corner / s | optimum coords on boundary | keep | centre = first passing from index k-1 |")
        print("| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
        Ts, Sc = [], []
        for k, cfg in enumerate(cfgs):
            t, d = screen(cfg)
            Ts.append(t), Sc.append(d)
            first = None
            for j in range(len(CENTERS)):
                c = CENTERS[(k + j) % len(CENTERS)] if False else (CENTERS[k + j] if k + j < len(CENTERS) else None)
                if c is None:
                    break
                if screen(replace(cfg, a_center=c))[1]["keep"]:
                    first = c
                    break
            box = "[" + ", ".join(f"{a:g}" for a in cfg.box_lo) + "] – [" + ", ".join(f"{a:g}" for a in cfg.box_hi) + "]"
            print(f"| {k + 1} | {box} | {cfg.a_center} | {d['s']:.4g} | {d['sd']:.1f} | {d['floor']:.1f} | {d['corner']:.1f} | {d['nb']}/{t.D} | {'yes' if d['keep'] else 'NO'} | {'yes' if first == cfg.a_center else 'NO (' + str(first) + ')'} |")
        Y = [t.h(sobol(4096, t.D, 11)) for t in Ts]
        with torch.no_grad():
            Yopt = [t.h(d["x_opt"].reshape(1, -1)) for t, d in zip(Ts, Sc)]
            Ytop = []
            for t in Ts:
                X = sobol(4096, t.D, 11)
                Ytop.append(t.h(X[t.U(X).topk(205).indices]))  # best 5 % by the true utility
        print(f"\nOverlap of achievable outcome regions (4096 Sobol designs per problem; a point is *covered* if an outcome vector of the other set lies within {R} in normalised outcome units, Euclidean, m = {Ts[0].m}).\n")
        print("| problem k | covered by problem(s) | share of all of k's outcomes covered | share of k's best-5 % outcomes covered | distance from h_k(x*_k) to the set |")
        print("| --- | --- | --- | --- | --- |")
        for k in range(len(Ts)):
            sets = [(str(j + 1), Y[j]) for j in range(len(Ts)) if j != k]
            if k >= 1:
                sets.append(("all earlier (" + ",".join(str(j + 1) for j in range(k)) + ")", torch.cat(Y[:k])))
            for lab, S in sets:
                cov = float((torch.cdist(Y[k], S).min(1).values < R).double().mean())
                covt = float((torch.cdist(Ytop[k], S).min(1).values < R).double().mean())
                dopt = float(torch.cdist(Yopt[k], S).min())
                print(f"| {k + 1} | {lab} | {cov:.2f} | {covt:.2f} | {dopt:.3f} |")
        print("\nOutcome means per problem: " + "; ".join(f"k={k + 1}: (" + ", ".join(f"{v:.2f}" for v in y.mean(0)) + ")" for k, y in enumerate(Y))
              + ". Outcome vector at the optimum: " + "; ".join(f"k={k + 1}: (" + ", ".join(f"{v:.2f}" for v in y[0]) + ")" for k, y in enumerate(Yopt)) + ".")


if __name__ == "__main__":
    main(sys.argv[1:] or list(SEQUENCES))
