#!/usr/bin/env python
"""Regret against COST-WEIGHTED human effort E = c_O * N_O + c_D * N_D (reads logs only).

    python scripts/cost_table.py ../results_v2/native:1 ../results_v2/costD2:2 ../results_v2/costD4:4 --lam 1

Each argument is DIR:c_D (c_O = 1). For every run the effort after each checkpoint is computed from the logged counts;
the regret "at effort E" is the regret of the last checkpoint whose effort is <= E (the recommendation the method
would have delivered had the human budget been E). Methods without outcome duels spend c_D per comparison, so at
c_D = 4 and E = 80 they have asked 20 comparisons.
"""
import argparse
import glob
import json
from collections import defaultdict

import numpy as np

METHODS = ["ours_v2_beta1", "sim_design_composite_v2_beta1"]


def ms(v):
    v = np.asarray(v, float)
    return f"{v.mean():.4f} ± {v.std(ddof=1) / np.sqrt(len(v)):.4f}" if len(v) > 1 else f"{v.mean():.4f}"


def at_effort(L, cD, E):
    best = None
    for c in L["checkpoints"]:
        if c["N_O"] + cD * c["N_D"] <= E + 1e-9:
            best = c["regret"]
    return best


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dirs", nargs="+")
    ap.add_argument("--lam", type=float, default=1.0)
    a = ap.parse_args()
    print("| c_D / c_O | effort E | ours: regret at E | ours N_O / N_D at 60 comparisons | sim+design: regret at E | paired diff (ours − sim+design) | ours better in |")
    print("| --- | --- | --- | --- | --- | --- | --- |")
    for spec in a.dirs:
        d, cD = spec.rsplit(":", 1)
        cD = float(cD)
        R = defaultdict(dict)
        for f in sorted(glob.glob(f"{d}/*.json")):
            L = json.load(open(f))
            t = L["task"]
            if t["lam"] == a.lam and L["cli"]["method"] in METHODS and not t.get("pad_d") and not t.get("lift_d") and t["a"] == "held_back" and abs(L["method"].get("c_D", 1.0) - cD) < 1e-9:
                R[L["cli"]["method"]][L["seed"]] = L
        if len(R) < 2:
            continue
        seeds = sorted(set(R[METHODS[0]]) & set(R[METHODS[1]]))
        split = np.mean([[R[METHODS[0]][s]["counts"]["N_O"], R[METHODS[0]][s]["counts"]["N_D"]] for s in seeds], 0)
        for frac in (1 / 3, 2 / 3, 1.0):
            E = 60 * cD * frac
            o = [at_effort(R[METHODS[0]][s], cD, E) for s in seeds]
            c = [at_effort(R[METHODS[1]][s], cD, E) for s in seeds]
            ok = [i for i in range(len(seeds)) if o[i] is not None and c[i] is not None]
            if not ok:
                continue
            o, c = np.array([o[i] for i in ok]), np.array([c[i] for i in ok])
            print(f"| {cD:g} | {E:.0f} | {ms(o)} | {split[0]:.1f} / {split[1]:.1f} | {ms(c)} | {ms(o - c)} | {(o - c < -1e-6).sum()}/{len(ok)} (seeds {','.join(str(seeds[i]) for i in ok)}) |")


if __name__ == "__main__":
    main()
