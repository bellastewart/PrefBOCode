"""Regret curves from run logs (reads JSON logs only; no numbers are typed in).

    python figures/plot_regret.py --logs results/pilot_re37 --out figures/pilot_re37.png

One panel per value of lambda found in the logs. Curve = mean simple regret
(true U, raw units) of the recommended design over seeds; band = +/- 2
standard errors. The seeds used are printed in each panel title. The oracle's
x-axis is its number of direct evaluations of U after the initial design.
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


def load(logdir: str) -> dict:
    """(lam, method) -> {seed: (n_human array, regret array)}"""
    out = defaultdict(dict)
    for f in sorted(glob.glob(str(Path(logdir) / "*.json"))):
        L = json.load(open(f))
        t = L["task"]
        tag = (t["problem"], t["g"], t["a"], t.get("pad_d"), t.get("lift_d"), t.get("target_err", 0.2), L["budget"], t["lam"])
        key = (tag, L["cli"]["method"] if "cli" in L else L["method"]["name"])
        out[key][L["seed"]] = (np.array([c["n_human"] for c in L["checkpoints"]]), np.array([c["regret"] for c in L["checkpoints"]]), L)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--logs", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--methods", nargs="*", default=None)
    ap.add_argument("--linear", action="store_true")
    ap.add_argument("--allow-mixed", action="store_true")
    args = ap.parse_args()
    data = load(args.logs)
    lams = sorted({k[0] for k in data})
    style.apply()
    tasks = {l[:-1] for l in lams}
    if len(tasks) > 1 and not args.allow_mixed:
        raise SystemExit(f"{len(tasks)} different tasks in {args.logs}: one figure per task (filter the directory) or pass --allow-mixed for one panel per task")
    fig, axes = plt.subplots(1, len(lams), figsize=(style.FULL_W, 2.55), sharey=True, squeeze=False)
    floor = 1e-4
    info = None
    for ax, lam in zip(axes[0], lams):
        seeds_all = set()
        for m in style.ORDER:
            if (lam, m) not in data or (args.methods and m not in args.methods):
                continue
            runs = data[(lam, m)]
            seeds = sorted(runs)
            seeds_all.add(tuple(seeds))
            x = runs[seeds[0]][0]
            R = np.stack([runs[s][1] for s in seeds])
            info = runs[seeds[0]][2]
            mean, se = R.mean(0), R.std(0, ddof=1) / np.sqrt(len(seeds)) if len(seeds) > 1 else np.zeros(R.shape[1])
            kw = style.line_kwargs(m)
            ax.plot(x, np.maximum(mean, floor), **kw)
            ax.fill_between(x, np.maximum(mean - 2 * se, floor), np.maximum(mean + 2 * se, floor), color=kw["color"], alpha=style.BAND_ALPHA, linewidth=0, zorder=kw["zorder"] - 1)
        refs = info.get("refs") if info is not None else None
        if refs and refs.get("best_corner_regret", 0) > floor:
            lab, col, ls = style.REFS["best_corner_regret"]
            ax.axhline(refs["best_corner_regret"], color=col, linestyle=ls, linewidth=0.9, label=lab, zorder=1)
        seeds_txt = "; ".join(f"seeds {s[0]}-{s[-1]} (n={len(s)})" for s in sorted(seeds_all))
        ax.set_title(rf"$\lambda={lam[-1]:g}$   {seeds_txt}")
        ax.set_xlabel("human comparisons $N_O+N_D$")
        if not args.linear:
            ax.set_yscale("log")
    axes[0][0].set_ylabel("simple regret $U(x^\\star)-U(\\hat{x})$")
    h, l = axes[0][0].get_legend_handles_labels()
    fig.legend(h, l, loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.02), columnspacing=1.2, handlelength=2.4)
    if info is not None:
        t = info["task"]
        fig.suptitle(f"{t['problem']}, g = {t['g']}, a = {t['a']}; mean $\\pm$ 2 s.e.; noise scale s = {info['noise_scale_s']:.4f}, "
                     f"std(g$\\circ$h) = {info['std_g']:.3f}; values below $10^{{-4}}$ are drawn at $10^{{-4}}$", fontsize=7, y=1.0)
    fig.tight_layout(rect=(0, 0.17, 1, 0.97))
    fig.savefig(args.out)
    print("wrote", args.out)


if __name__ == "__main__":
    main()
