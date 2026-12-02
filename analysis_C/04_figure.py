#!/usr/bin/env python
"""Figure C: constraints confirmation (reads analysis_C/checkpoints_rescored.csv, runs.csv, table_refs.csv).

One column per task (never pooled), ordered by feasible fraction. Top: regret of the recommendation under the penalised
utility U_c in noise scales s, mean over the 15 seeds (0-14) with a +/- 2 SE band, log axis clipped at 0.03 s.
Grey lines: BOPE floor (feasible argmax of g.h), best feasible cube corner, expected best of 60 random feasible designs.
Bottom: per method, share of design duels with at least one infeasible design (filled marker, mean over seeds +/- 2 SE)
and share of the 12 x 15 checkpoint recommendations that were infeasible (open marker).
"""
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D

sys.path.insert(0, "/global/u2/i/istewart/prefBO/figures")
import style  # noqa: E402

OUT = os.path.dirname(os.path.abspath(__file__))
C = pd.read_csv(f"{OUT}/checkpoints_rescored.csv")
R = pd.read_csv(f"{OUT}/runs.csv")
RF = pd.read_csv(f"{OUT}/table_refs.csv").set_index("task")
C, R = C[C.setting == "main"], R[R.setting == "main"]
TASKS = ["CRE23", "CRE31", "CRE32", "CRE24"]
CURVES = ["ours_v2_beta1", "sim_design_composite_v2_beta1", "ours_v2_beta1_nocon", "bope", "pbo_v2_beta1", "pbo_eubo", "pbo_v2_beta1_feasoracle", "oracle"]
ROWS = ["ours_v2_beta1", "sim_design_composite_v2_beta1", "ours_v2_beta1_noverify", "ours_v2_beta1_nocon", "bope", "pbo_v2_beta1", "pbo_eubo", "pbo_v2_beta1_feasoracle"]
EXTRA = {"pbo_v2_beta1_feasoracle": ("PBO v2 + feasibility oracle (uses the simulator)", "#6f7a86", "P", ":", 3),
         "ours_v2_beta1_nocon": ("Ours v2, constraints ignored (ablation)", "#1f6fd0", "x", ":", 7),
         "ours_v2_beta1_noverify": ("Ours v2, no simulate-before-asking (ablation)", "#1f6fd0", "D", "-.", 7)}
RELABEL = {"ours_v2_beta1": "Ours v2 + constraint GPs", "bope": "BOPE + constraint GPs", "oracle": "Oracle (BO on true U and c)",
           "sim_design_composite_v2_beta1": "Sim. + design comparisons v2 + constraint GPs (ours minus outcome duels)",
           "pbo_v2_beta1": "PBO v2 (no simulator)", "pbo_eubo": "PBO (EUBO, no simulator)"}
SHORT = {"ours_v2_beta1": "Ours", "sim_design_composite_v2_beta1": "Sim.+design", "ours_v2_beta1_noverify": "Ours, no verify", "ours_v2_beta1_nocon": "Ours, no constr.",
         "bope": "BOPE", "pbo_v2_beta1": "PBO v2", "pbo_eubo": "PBO (EUBO)", "pbo_v2_beta1_feasoracle": "PBO v2 + oracle"}
FLOOR = 0.03
ALL = {**style.METHODS, **EXTRA}


def kw(m):
    label, color, marker, ls, z = ALL[m]
    mk = dict(markeredgecolor="white", markeredgewidth=0.4) if marker != "x" else dict(markeredgewidth=0.9)
    return dict(label=RELABEL.get(m, label), color=color, marker=marker, linestyle=ls, zorder=z, **mk)


style.apply()
fig, axes = plt.subplots(2, 4, figsize=(style.FULL_W, 4.9), gridspec_kw={"height_ratios": [1.55, 1.0]})
handles = {}
for j, p in enumerate(TASKS):
    ax = axes[0, j]
    rf = RF.loc[p]
    for m in CURVES:
        c = C[(C.problem == p) & (C.method == m)]
        Y = c.pivot(index="seed", columns="n_human", values="reg")
        assert Y.shape == (15, 12)
        x, mu, se = Y.columns.values, Y.mean(0).values, Y.std(0, ddof=1).values / np.sqrt(len(Y))
        (h,) = ax.plot(x, np.maximum(mu, FLOOR), markevery=2, linewidth=1.0 if m in EXTRA else 1.4, **kw(m))
        ax.fill_between(x, np.maximum(mu - 2 * se, FLOOR), np.maximum(mu + 2 * se, FLOOR), color=h.get_color(), alpha=style.BAND_ALPHA, linewidth=0)
        handles[m] = h
    handles["_floor"] = ax.axhline(rf.bope_floor_s, color="#999999", linestyle=(0, (5, 2, 1, 2)), linewidth=0.9, zorder=1)
    handles["_rand"] = ax.axhline(rf.random_feasible_60_s, color="#555555", linestyle=":", linewidth=0.9, zorder=1)
    if not np.isnan(rf.best_feasible_corner_s):
        handles["_corner"] = ax.axhline(rf.best_feasible_corner_s, color="#555555", linestyle=(0, (1, 1, 4, 1)), linewidth=0.9, zorder=1)
    ax.set_yscale("log")
    ax.set_ylim(FLOOR, 150)
    ax.set_xlim(4, 61)
    ax.set_xticks([20, 40, 60])
    tag = {"CRE23": "development task", "CRE31": "optimum on a cube edge", "CRE32": "", "CRE24": "piecewise-constant"}[p]
    ax.set_title(f"{p}: {100 * rf.feasible_fraction:.2g}% feasible\n" + (f"({tag})" if tag else " "), fontsize=7.5)
    ax.set_xlabel("human comparisons")
    if j == 0:
        ax.set_ylabel(r"regret under $U_c$ (noise scales $s$)")
    else:
        ax.set_yticklabels([])
    # bottom: infeasible shares
    b = axes[1, j]
    for i, m in enumerate(ROWS):
        r = R[(R.problem == p) & (R.method == m)]
        col = ALL[m][1]
        y = len(ROWS) - 1 - i
        if r.n_design_duels.sum() > 0:
            sh = r.n_design_duels_infeasible / r.n_design_duels
            b.errorbar(sh.mean(), y, xerr=2 * sh.std(ddof=1) / np.sqrt(len(sh)), color=col, marker="o", markersize=3.8, capsize=0, linewidth=1.0, zorder=3,
                       markeredgecolor="white", markeredgewidth=0.4)
        c = C[(C.problem == p) & (C.method == m)]
        b.plot(1 - c.feasible.mean(), y, marker="o", markersize=5.4, markerfacecolor="none", markeredgecolor=col, markeredgewidth=0.9, linestyle="none", zorder=4)
    b.set_ylim(-0.6, len(ROWS) - 0.4)
    b.set_xlim(-0.05, 1.05)
    b.set_xticks([0, 0.5, 1])
    b.set_yticks(range(len(ROWS)))
    b.set_yticklabels([SHORT[m] for m in ROWS][::-1] if j == 0 else [])
    b.set_xlabel("share infeasible")
    b.grid(axis="y", visible=False)
ref_h = [Line2D([], [], color="#999999", linestyle=(0, (5, 2, 1, 2)), linewidth=0.9, label=r"feasible argmax of $g\circ h$ (ignores $a$: BOPE floor)"),
         Line2D([], [], color="#555555", linestyle=":", linewidth=0.9, label="best of 60 random feasible designs (expected)"),
         Line2D([], [], color="#555555", linestyle=(0, (1, 1, 4, 1)), linewidth=0.9, label="best feasible cube corner (none on CRE32)"),
         Line2D([], [], color="#333333", marker="o", markersize=3.8, linestyle="-", linewidth=1.0, label=r"bottom: design duels with an infeasible design ($\pm$2 SE)"),
         Line2D([], [], color="#333333", marker="o", markersize=5.4, markerfacecolor="none", linestyle="none", label="bottom: infeasible recommendations, all checkpoints")]
fig.legend([handles[m] for m in CURVES] + ref_h, [handles[m].get_label() for m in CURVES] + [h.get_label() for h in ref_h], loc="lower center", ncol=2,
           bbox_to_anchor=(0.5, -0.215), fontsize=6.3, columnspacing=1.2, handlelength=2.6)
fig.suptitle(r"Constrained tasks, 60 comparisons, 15 seeds (0–14) per curve: mean $\pm$ 2 SE; tasks ordered by feasible fraction, never pooled", fontsize=7.5, y=0.995)
fig.tight_layout(rect=(0, 0, 1, 0.985), w_pad=0.5, h_pad=0.8)
out = "/global/u2/i/istewart/prefBO/figures/C_constraints_confirmation.png"
fig.savefig(out)
fig.savefig(f"{OUT}/C_constraints_confirmation.png")
print("wrote", out)
