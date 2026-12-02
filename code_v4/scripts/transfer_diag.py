#!/usr/bin/env python
"""v4 mechanism diagnostics from sequence logs (notes/17, section 3): shared amplitude at the end of each problem,
size of the plausible set at the end of each problem, 'stuck' runs (recommendation never within 5 s and plausible set
never below half of the candidates), outcome-duel statistics. Ground truth is used for the diagnostics only.

    python scripts/transfer_diag.py results_v4/pilot
"""
import glob
import json
import os
import sys
from collections import defaultdict

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))


def main(d):
    G = defaultdict(list)
    for f in sorted(glob.glob(os.path.join(d, "seq-*.json"))):
        L = json.load(open(f))
        G[(L["sequence"], L["method_name"])].append(L)
    seqs = sorted({k[0] for k in G})
    for seq in seqs:
        print(f"\n### `{seq}`\n\n| method | seeds | fitted amplitude s2 at the end of problem 1 / 2 / 3 (median) | plausible set at the last question, share of candidates (median) | stuck runs on problem 2 / 3 | outcome duels: share with true gap > 3 s (all problems) |\n| --- | --- | --- | --- | --- | --- |")
        for (sq, m), Ls in sorted(G.items()):
            if sq != seq or Ls[0]["problems"][0].get("engine") != "v2":
                continue
            K = Ls[0]["K"]
            s = Ls[0]["noise_scale_s"]
            os_ = [np.median([L["problems"][k]["checkpoints"][-1]["hyper"]["pref"]["outputscale"] for L in Ls]) for k in range(K)]
            pl = [np.median([L["problems"][k]["rounds"][-1]["n_plausible"] / L["problems"][k]["rounds"][-1]["n_cand"] for L in Ls]) for k in range(K)]
            stuck = []
            for k in range(1, K):
                n = 0
                for L in Ls:
                    p = L["problems"][k]
                    hum = [r for r in p["rounds"] if r["action"] != "S"]
                    n += int(min(c["regret"] for c in p["checkpoints"]) / s > 5 and min(r["n_plausible"] / r["n_cand"] for r in hum) > 0.5)
                stuck.append(n)
            fg = "–"
            qs = [(q, L["problems"][k]["task"]) for L in Ls for k in range(K) for q in L["problems"][k]["queries"] if q["type"] == "O"]
            if qs:
                import torch

                from pmpbo.task import Task, TaskConfig

                t = Task(TaskConfig(**qs[0][1]))
                g = t.g(torch.tensor([[q["y1"], q["y2"]] for q, _ in qs], dtype=torch.double))
                fg = f"{float(((g[:, 0] - g[:, 1]).abs() / s > 3).double().mean()):.2f} of {len(qs)}"
            print(f"| {m} | {len(Ls)} | " + " / ".join(f"{v:.0f}" for v in os_) + " | " + " / ".join(f"{v:.2f}" for v in pl) + " | " + " / ".join(f"{v}/{len(Ls)}" for v in stuck) + f" | {fg} |")


if __name__ == "__main__":
    main(sys.argv[1])
