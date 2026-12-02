"""Constrained tasks (notes/16): regret curves and feasibility of what the human was shown (reads JSON logs only).

    python figures/plot_v3_constraints.py --logs results_v3/dev_CRE23 results_v3/eval --out figures/v3_constraints.png

One column per task (never pooled), ordered by feasible fraction. Top: regret of the recommendation under the
penalised utility U_c, in noise scales s, mean over seeds with a +/- 2 SE band (seeds per method in the legend of each
panel title). Bottom: per method, share of design duels with at least one infeasible design (filled marker) and share
of the 12 recommendations that were infeasible (open marker). Grey lines: regret of the feasible maximiser of g(h)
(ignores a) and expected regret of the best of 60 random feasible designs.
"""
from __future__ import annotations

import argparse
import glob
import json
import sys
from collections import defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import style  # noqa: E402

METHODS = ["ours_v2_beta1", "sim_design_composite_v2_beta1", "bope", "pbo_v2_beta1", "pbo_eubo", "pbo_v2_beta1_feasoracle", "oracle"]
EXTRA = {"pbo_v2_beta1_feasoracle": ("PBO v2 + feasibility oracle (uses the simulator)", "#6f7a86", "P", ":", 3)}
SHORT = {"ours_v2_beta1": "Ours", "sim_design_composite_v2_beta1": "Sim.+design", "bope": "BOPE", "pbo_v2_beta1": "PBO v2", "pbo_eubo": "PBO (EUBO)",
         "pbo_v2_beta1_feasoracle": "PBO v2 + oracle"}
FLOOR = 0.03


def kw(m):
    label, color, marker, ls, z = {**style.METHODS, **EXTRA}[m]
    label = {"ours_v2_beta1": "Ours v2 + constraint GPs", "bope": "BOPE + constraint GPs", "oracle": "Oracle (BO on true U and c)",
             "sim_design_composite_v2_beta1": "Sim. + design comparisons v2 + constraint GPs"}.get(m, label)
    return dict(label=label, color=color, marker=marker, linestyle=ls, zorder=z, markeredgecolor="white", markeredgewidth=0.4)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--logs", nargs="+", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    tasks = defaultdict(lambda: defaultdict(dict))
    for d in a.logs:
        for f in sorted(glob.glob(str(Path(d) / "*.json"))):
            L = json.load(open(f))
            if L["task"].get("constrained") and L["task"]["human"] == "penalised" and L["budget"] == 60:
                tasks[L["task_key"]][L["cli"]["method"]][L["seed"]] = L
    keys = sorted(tasks, key=lambda k: -next(iter(next(iter(tasks[k].values())).values()))["constraints"]["feasible_fraction"])
    style.apply()
    fig, axes = plt.subplots(2, len(keys), figsize=(style.FULL_W, 4.3), gridspec_kw={"height_ratios": [1.5, 1.0]}, squeeze=False)
    handles = {}
    for j, k in enumerate(keys):
        meth = tasks[k]
        L0 = next(iter(next(iter(meth.values())).values()))
        s, r, t, c0 = L0["noise_scale_s"], L0["refs"], L0["task"], L0["constraints"]
        ax = axes[0, j]
        nseed = []
        for m in METHODS:
            if m not in meth:
                continue
            logs = list(meth[m].values())
            x = [cp["n_human"] for cp in logs[0]["checkpoints"]]
            Y = np.array([[cp["regret"] / s for cp in L["checkpoints"]] for L in logs])
            mu, se = Y.mean(0), (Y.std(0, ddof=1) / np.sqrt(len(Y)) if len(Y) > 1 else np.zeros(Y.shape[1]))
            (h,) = ax.plot(x, np.maximum(mu, FLOOR), markevery=2, **kw(m))
            ax.fill_between(x, np.maximum(mu - 2 * se, FLOOR), np.maximum(mu + 2 * se, FLOOR), color=h.get_color(), alpha=style.BAND_ALPHA, linewidth=0)
            handles[m] = h
            nseed.append(len(logs))
        hf = ax.axhline(r["bope_floor"] / s, color="#999999", linestyle=(0, (5, 2, 1, 2)), linewidth=0.9, zorder=1)
        handles["_floor"] = hf
        if r.get("random_feasible_60"):
            handles["_rand"] = ax.axhline(r["random_feasible_60"] / s, color="#555555", linestyle=":", linewidth=0.9, zorder=1)
        ax.set_yscale("log")
        ax.set_ylim(FLOOR, 300)
        ax.set_xlim(5, 60)
        ax.set_xticks([20, 40, 60])
        role = "dev." if j == 0 and "dev" in " ".join(a.logs) and t["problem"] == "CRE23" else "eval."
        ax.set_title(f"{t['problem']} ({role})\n{100 * c0['feasible_fraction']:.2g}% feasible, $d$={len(L0['x_opt'])}, {len(c0['con_scale'])} constr.\n{min(nseed)}–{max(nseed)} seeds per method", fontsize=6.5)
        ax.set_xlabel("human comparisons")
        if j == 0:
            ax.set_ylabel(r"regret under $U_c$ (noise scales $s$)")
        else:
            ax.set_yticklabels([])
        bx = axes[1, j]
        rows = [m for m in METHODS if m in meth and m != "oracle"]
        for i, m in enumerate(rows):
            logs = list(meth[m].values())
            dd = [L["constraints"]["share_infeasible_design_duels"] for L in logs if L["constraints"]["share_infeasible_design_duels"] is not None]
            rec = np.mean([np.mean([not cp["feasible"] for cp in L["checkpoints"]]) for L in logs])
            col = {**style.METHODS, **EXTRA}[m][1]
            y = len(rows) - 1 - i
            bx.plot([0, 1], [y, y], color="#e3e3e3", linewidth=0.5, zorder=0)
            if dd:
                bx.plot(np.mean(dd), y, marker="o", markersize=5, color=col, markeredgecolor="white", markeredgewidth=0.5, linestyle="none", zorder=3)
                bx.text(min(np.mean(dd) + 0.05, 0.86), y + 0.12, f"{np.mean(dd):.2f}", fontsize=6, va="bottom", color="#333333")
            bx.plot(rec, y, marker="o", markersize=5, markerfacecolor="none", markeredgecolor=col, markeredgewidth=1.0, linestyle="none", zorder=4)
        bx.set_yticks(range(len(rows)))
        bx.set_yticklabels([SHORT[m] for m in rows][::-1] if j == 0 else [])
        bx.set_xlim(-0.04, 1.04)
        bx.set_ylim(-0.6, len(rows) - 0.3)
        bx.set_xticks([0, 0.5, 1])
        bx.grid(False)
        bx.set_xlabel("share infeasible")
    from matplotlib.lines import Line2D

    order = [m for m in METHODS if m in handles]
    leg = [handles[m] for m in order] + [handles["_floor"]] + ([handles["_rand"]] if "_rand" in handles else [])
    lab = [kw(m)["label"] for m in order] + [r"feasible argmax of $g\circ h$ (ignores $a$)"] + (["best of 60 random feasible designs"] if "_rand" in handles else [])
    leg += [Line2D([], [], marker="o", color="#333333", linestyle="none", markersize=5), Line2D([], [], marker="o", markerfacecolor="none", color="#333333", linestyle="none", markersize=5)]
    lab += ["bottom: design duels with an infeasible design (value printed)", "bottom: infeasible recommendations (of 12 checkpoints)"]
    fig.legend(leg, lab, loc="lower center", ncol=2, bbox_to_anchor=(0.5, -0.19), fontsize=6.5)
    fig.tight_layout(w_pad=0.6, h_pad=0.8)
    fig.savefig(a.out)
    print("wrote", a.out)


if __name__ == "__main__":
    main()
