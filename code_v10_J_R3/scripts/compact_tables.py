#!/usr/bin/env python
"""Compact cross-cell tables for notes/13 (reads logs only): one row per cell, one column per method.

    python scripts/compact_tables.py ../results_v2 > ../results_v2/compact.md
"""
import glob
import json
import os
import sys
from collections import defaultdict

import numpy as np

M = ["ours_v2_beta1", "sim_design_composite_v2_beta1", "pbo_v2_beta1", "pbo_eubo", "bope"]
SHORT = {"ours_v2_beta1": "ours v2", "sim_design_composite_v2_beta1": "sim+design v2", "pbo_v2_beta1": "PBO v2", "pbo_eubo": "PBO-EUBO", "bope": "BOPE"}


def ms(v, n=True):
    v = np.asarray(v, float)
    if len(v) == 0:
        return "–"
    se = v.std(ddof=1) / np.sqrt(len(v)) if len(v) > 1 else float("nan")
    return f"{v.mean():.4f} ± {se:.4f}" + (f" ({len(v)})" if n else "")


def cell_name(L):
    t = L["task"]
    dim = f"lifted d={t['lift_d']}" if t.get("lift_d") else f"padded d={t['pad_d']}" if t.get("pad_d") else "native d=4"
    a = "held-back" if t["a"] == "held_back" else f"bump d_a={len(t['a_coords'])}"
    mc = L["method"]
    extra = []
    if mc.get("c_D", 1.0) != 1.0:
        extra.append(f"c_D={mc['c_D']:g}")
    if mc.get("n_init_sim"):
        extra.append(f"N_S init={mc['n_init_sim']}")
    return (a, t["lam"], t.get("target_err", 0.2), dim, ", ".join(extra))


def main(root):
    runs = defaultdict(lambda: defaultdict(dict))
    for f in sorted(glob.glob(f"{root}/*/*.json")):
        if "prefix_logs" in f:
            continue
        L = json.load(open(f))
        m = L["cli"]["method"]
        c = cell_name(L)
        if m in ("bope", "pbo_eubo", "pbo_v2_beta1") and c[4]:
            c = (*c[:4], "")
        runs[c][m][L["seed"]] = L
    # costs / N_S variants: baselines without such a setting are compared against the plain cell
    cells = sorted(runs, key=lambda c: (c[0], c[2], c[1], c[3].split(" d=")[0], int(c[3].split("=")[1]), c[4]))
    print("### Final regret at 60 comparisons, mean ± SE (seeds); references in raw U units\n")
    print("| a | λ | noise target | dimension | setting | " + " | ".join(SHORT[m] for m in M) + " | best corner | BOPE floor |")
    print("|" + " --- |" * (7 + len(M)))
    for c in cells:
        R = runs[c]
        if not any(m in R for m in M):
            continue
        any_log = next(iter(next(iter(R.values())).values()))
        refs = any_log.get("refs", {})
        row = [ms([R[m][s]["final"]["regret"] for s in sorted(R[m])]) if m in R else "–" for m in M]
        if "bope" in R and "derived_from" in next(iter(R["bope"].values())):
            row[-1] += " †"
        print(f"| {c[0]} | {c[1]:g} | {c[2]:g} | {c[3]} | {c[4] or '–'} | " + " | ".join(row) + f" | {refs.get('best_corner_regret', float('nan')):.4f} | {refs.get('bope_floor', float('nan')):.4f} |")
    print("\n† BOPE log derived by rescoring (same queries and recommendations; BOPE never sees a design comparison).\n")
    print("### Paired differences in final regret (negative = first better), mean ± SE, [seeds where first is better / seeds]\n")
    P = [("ours_v2_beta1", "pbo_v2_beta1"), ("ours_v2_beta1", "pbo_eubo"), ("ours_v2_beta1", "sim_design_composite_v2_beta1"), ("ours_v2_beta1", "bope"), ("sim_design_composite_v2_beta1", "pbo_v2_beta1")]
    print("| a | λ | noise | dimension | setting | " + " | ".join(f"{SHORT[x]} − {SHORT[y]}" for x, y in P) + " |")
    print("|" + " --- |" * (5 + len(P)))
    for c in cells:
        R = runs[c]
        row = []
        for x, y in P:
            if x in R and y in R:
                seeds = sorted(set(R[x]) & set(R[y]))
                if seeds:
                    d = np.array([R[x][s]["final"]["regret"] - R[y][s]["final"]["regret"] for s in seeds])
                    row.append(f"{ms(d, n=False)} [{(d < -1e-6).sum()}/{len(seeds)}]")
                    continue
            row.append("–")
        if any(r != "–" for r in row):
            print(f"| {c[0]} | {c[1]:g} | {c[2]:g} | {c[3]} | {c[4] or '–'} | " + " | ".join(row) + " |")
    print("\n### Diagnostics of ours v2 and its two nearest baselines (means over seeds, at 60 comparisons)\n")
    print("| a | λ | noise | dimension | setting | method | N_S | N_O | N_D | regret @20 | regret @40 | slope Û | slope ĝĥ | slope â | corr â | RMSE ĥ | RMSE ĥ (spread set) | wall s |")
    print("|" + " --- |" * 18)
    for c in cells:
        R = runs[c]
        for m in sorted(R):
            if not m.startswith(("ours_v2_beta1", "sim_design_composite_v2_beta1", "pbo_v2_beta1")) and m != "bope":
                continue
            Ls = [R[m][s] for s in sorted(R[m])]
            dg = [L["checkpoints"][-1].get("diag", {}) for L in Ls]
            dv = lambda k, f="{:.2f}": (f.format(np.nanmean([x[k] for x in dg if k in x])) if any(k in x for x in dg) else "–")  # noqa: E731
            at = lambda n: ms([next((c_["regret"] for c_ in L["checkpoints"] if c_["n_human"] == n), np.nan) for L in Ls], n=False)  # noqa: E731
            cnt = np.mean([[L["counts"][k] for k in ("N_S", "N_O", "N_D")] for L in Ls], 0)
            print(f"| {c[0]} | {c[1]:g} | {c[2]:g} | {c[3]} | {c[4] or '–'} | {m} ({len(Ls)}) | {cnt[0]:.0f} | {cnt[1]:.1f} | {cnt[2]:.1f} | {at(20)} | {at(40)} | {dv('slope_U')} | {dv('slope_gh')} | {dv('slope_a')} | {dv('corr_a')} | "
                  f"{dv('rmse_h', '{:.3f}')} | {dv('rmse_h_spread', '{:.3f}')} | {np.mean([L['timing']['total'] for L in Ls]):.0f} |")


if __name__ == "__main__":
    main(sys.argv[1])
