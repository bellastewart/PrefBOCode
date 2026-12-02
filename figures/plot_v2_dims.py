"""Final regret against design dimension, padded vs lifted problems (reads JSON logs only).

    python figures/plot_v2_dims.py --native results_v2/native --padded results_v2/padded --lifted results_v2/lifted --out figures/v2_re37_dims.png

Left panel: padded (extra variables are inactive). Right panel: lifted (the outcomes depend on every variable).
Point = mean final simple regret over seeds, bar = +/- 2 standard errors; the number of seeds is printed next to
each point. The native task (d = 4) is the first point of both panels. Grey lines: regret of the best cube corner
and of the maximiser of g(h(x)) alone (what a method that ignores the unmeasured part converges to).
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

METHODS = ["ours_v2_beta1", "sim_design_composite_v2_beta1", "pbo_v2_beta1", "pbo_eubo", "bope"]


def load(d, lam, target):
    out = defaultdict(lambda: defaultdict(dict))  # dim -> method -> seed -> log
    for f in sorted(glob.glob(str(Path(d) / "*.json"))):
        L = json.load(open(f))
        t = L["task"]
        if t["lam"] != lam or t.get("target_err", 0.2) != target or t["problem"] != "RE37" or t["a"] != "held_back" or L["budget"] != 60:
            continue
        dim = t.get("lift_d") or t.get("pad_d") or 4
        out[dim][L["cli"]["method"]][L["seed"]] = L
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--native", required=True)
    ap.add_argument("--padded", required=True)
    ap.add_argument("--lifted", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--lam", type=float, default=1.0)
    ap.add_argument("--target-err", type=float, default=0.3)
    a = ap.parse_args()
    nat = load(a.native, a.lam, a.target_err)
    panels = [("padded: extra variables inactive", {**nat, **load(a.padded, a.lam, a.target_err)}),
              ("lifted: outcomes depend on all variables", {**nat, **load(a.lifted, a.lam, a.target_err)})]
    style.apply()
    fig, axes = plt.subplots(1, 2, figsize=(style.FULL_W, 2.7), sharey=True)
    floor = 1e-4
    info = None
    for ax, (title, data) in zip(axes, panels):
        dims = sorted(data)
        pos = {d: i for i, d in enumerate(dims)}
        for k, m in enumerate(METHODS):
            xs, mu, se, ns = [], [], [], []
            for d in dims:
                R = data[d].get(m)
                if not R:
                    continue
                v = np.array([R[s]["final"]["regret"] for s in sorted(R)])
                info = next(iter(R.values()))
                xs.append(pos[d] + 0.07 * (k - 2))
                mu.append(v.mean())
                se.append(v.std(ddof=1) / np.sqrt(len(v)) if len(v) > 1 else 0.0)
                ns.append(len(v))
            if not xs:
                continue
            kw = style.line_kwargs(m)
            mu, se = np.array(mu), np.array(se)
            ax.plot(xs, np.maximum(mu, floor), **kw)
            ax.vlines(xs, np.maximum(mu - 2 * se, floor), np.maximum(mu + 2 * se, floor), color=kw["color"], linewidth=0.9, zorder=kw["zorder"] - 1)
            for x, y, n in zip(xs, mu, ns):
                ax.annotate(str(n), (x, max(y, floor)), textcoords="offset points", xytext=(3, 2), fontsize=5, color="#444444")
        for key in ("best_corner_regret", "bope_floor"):
            lab, col, ls = style.REFS[key]
            ys = []
            for d in dims:
                L = next((next(iter(R.values())) for R in data[d].values() if R), None)
                ys.append(max(L["refs"][key], floor) if L and "refs" in L else np.nan)
            ax.plot(range(len(dims)), ys, color=col, linestyle=ls, linewidth=0.9, label=lab, zorder=1)
        ax.set_xticks(range(len(dims)))
        ax.set_xticklabels([str(d) for d in dims])
        ax.set_xlabel("design dimension $d$")
        ax.set_title(title)
        ax.set_yscale("log")
    axes[0].set_ylabel("final simple regret (60 comparisons)")
    h, l = axes[0].get_legend_handles_labels()
    fig.legend(h, l, loc="lower center", ncol=2, bbox_to_anchor=(0.5, -0.04), columnspacing=1.2, handlelength=2.6)
    if info is not None:
        fig.suptitle(rf"RE37, $\lambda={a.lam:g}$, noise scale s = {info['noise_scale_s']:.4f}; mean $\pm$ 2 s.e.; small numbers = seeds; "
                     r"values below $10^{-4}$ drawn at $10^{-4}$", fontsize=7, y=1.0)
    fig.tight_layout(rect=(0, 0.2, 1, 0.97))
    fig.savefig(a.out)
    print("wrote", a.out)


if __name__ == "__main__":
    main()
