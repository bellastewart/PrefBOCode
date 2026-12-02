#!/usr/bin/env python
"""v2 summary: one table per (log directory, lambda, dimension setting), reading logs only.

    python scripts/summarize_v2.py ../results_v2/native ../results_v2/lifted ... [--pairs ours_v2:pbo_eubo ...] [--at 60]

Columns: seeds, final regret (mean ± SE, median), regret at 20 / 40 comparisons, share of asked pairs that were
foregone conclusions (true utility gap > 3 noise scales; outcome and design duels separately; computed from the
logged queries with the task's hidden functions), amplitude slopes (regression slope of the estimate on the truth,
latent scale; 1 = right amplitude), corr(a_hat, a), mean action split S/O/D, mean wall time, fits not converged.
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import sys
from collections import defaultdict

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))


def ms(v):
    v = np.asarray(v, float)
    se = v.std(ddof=1) / np.sqrt(len(v)) if len(v) > 1 else float("nan")
    return f"{v.mean():.4f} ± {se:.4f}"


def dim_tag(t):
    if t.get("lift_d"):
        return f"lifted d={t['lift_d']}"
    if t.get("pad_d"):
        return f"padded d={t['pad_d']}"
    return "native d=4"


def gaps(L, task):
    import torch

    out = {}
    for typ in "OD":
        qs = [q for q in L["queries"] if q["type"] == typ]
        if not qs:
            continue
        with torch.no_grad():
            if typ == "O":
                g = (task.g(torch.tensor([q["y1"] for q in qs])) - task.g(torch.tensor([q["y2"] for q in qs]))).abs() / task.s
            else:
                g = (task.U(torch.tensor([q["x1"] for q in qs])) - task.U(torch.tensor([q["x2"] for q in qs]))).abs() / task.s
        out[typ] = g.numpy()
    return out


def load(dirs):
    runs = defaultdict(dict)
    for d in dirs:
        for f in sorted(glob.glob(f"{d}/*.json")):
            L = json.load(open(f))
            t = L["task"]
            m = L["cli"]["method"] if "cli" in L else L["method"]["name"]
            runs[(os.path.basename(os.path.normpath(d)), t["lam"], dim_tag(t), t.get("target_err", 0.2), m)][L["seed"]] = L
    return runs


def at(L, n):
    c = [c for c in L["checkpoints"] if c["n_human"] == n]
    return c[0]["regret"] if c else float("nan")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dirs", nargs="+")
    ap.add_argument("--pairs", nargs="*", default=[])
    ap.add_argument("--no-gaps", action="store_true")
    a = ap.parse_args()
    runs = load(a.dirs)
    from pmpbo.task import Task, TaskConfig

    cells = sorted({k[:4] for k in runs}, key=lambda c: (c[0], c[1], c[2].split("=")[0], int(c[2].split("=")[1]), c[3]))
    for cell in cells:
        ms_ = sorted(m for k in runs if k[:4] == cell for m in [k[4]])
        any_log = next(iter(runs[(*cell, ms_[0])].values()))
        print(f"\n### {cell[0]}: λ = {cell[1]:g}, {cell[2]}, noise rule target {cell[3]:g} (s = {any_log['noise_scale_s']:.5f}), u_opt = {any_log['u_opt']:.5f}\n")
        print("| Method | seeds | N_S / N_O / N_D (mean) | regret @20 | @40 | final @60 (mean ± SE) | median | foregone O | foregone D | median gap/s O | D | slope Û | slope ĝĥ | slope â | corr â | corr Û | wall s | fits not converged |")
        print("|" + " --- |" * 18)
        task = None
        for m in ms_:
            R = runs[(*cell, m)]
            seeds = sorted(R)
            if task is None:
                task = Task(TaskConfig(**any_log["task"]))
            fin = [R[s]["final"]["regret"] for s in seeds]
            cnt = np.mean([[R[s]["counts"][k] for k in ("N_S", "N_O", "N_D")] for s in seeds], 0)
            G = defaultdict(list)
            if not a.no_gaps and m != "oracle":
                for s in seeds:
                    for k, v in gaps(R[s], task).items():
                        G[k].extend(v.tolist())
            fg = lambda k: f"{np.mean(np.array(G[k]) > 3):.2f}" if G[k] else "–"  # noqa: E731
            mg = lambda k: f"{np.median(G[k]):.1f}" if G[k] else "–"  # noqa: E731
            dg = [R[s]["checkpoints"][-1].get("diag", {}) for s in seeds]
            dv = lambda k: (f"{np.nanmean([x[k] for x in dg if k in x]):.2f}" if any(k in x for x in dg) else "–")  # noqa: E731
            nc = np.mean([sum(v for k, v in R[s].get("fit_status", {}).items() if k.startswith("not_converged")) for s in seeds])
            print(f"| {m} | {len(seeds)} ({','.join(map(str, seeds))}) | {cnt[0]:.0f} / {cnt[1]:.1f} / {cnt[2]:.1f} | {ms([at(R[s], 20) for s in seeds])} | {ms([at(R[s], 40) for s in seeds])} | {ms(fin)} | {np.median(fin):.4f} | "
                  f"{fg('O')} | {fg('D')} | {mg('O')} | {mg('D')} | {dv('slope_U')} | {dv('slope_gh')} | {dv('slope_a')} | {dv('corr_a')} | {dv('corr_U')} | {np.mean([R[s]['timing']['total'] for s in seeds]):.0f} | {nc:.1f} |")
        if a.pairs:
            print("\n| comparison (final regret, paired by seed; negative = first better) | mean diff ± SE | first better in |")
            print("| --- | --- | --- |")
            for pr in a.pairs:
                x, y = pr.split(":")
                if (*cell, x) in runs and (*cell, y) in runs:
                    seeds = sorted(set(runs[(*cell, x)]) & set(runs[(*cell, y)]))
                    if not seeds:
                        continue
                    dl = np.array([runs[(*cell, x)][s]["final"]["regret"] - runs[(*cell, y)][s]["final"]["regret"] for s in seeds])
                    print(f"| {x} − {y} | {ms(dl)} | {(dl < -1e-6).sum()}/{len(seeds)} |")


if __name__ == "__main__":
    main()
