"""Transfer over a sequence of problems (notes/17): regret on problem k against the comparisons spent ON problem k.

    python figures/plot_v4_transfer.py --logs results_v4/pilot --out figures/v4_transfer.png

One row per sequence, one panel per problem k. Curve = mean over seeds of regret / s, band = +/- 2 s.e.
Reads the JSON logs only. Uses the project style; the transfer variants reuse their family's colour
(ours blue, sim+design green, PBO orange, BOPE ochre) with their own marker and line style; from-scratch runs are dotted.
"""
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

M = {  # label, colour, marker, linestyle, zorder (family colours of style.METHODS)
    "ours_v2_beta1_tr": ("Ours, $g$ carried over", "#1f6fd0", "o", "-", 10),
    "ours_v2_beta1_tr_invest": ("Ours, $g$ carried over + 12 hypothetical outcome duels in problem 1", "#1f6fd0", "D", "-.", 9),
    "ours_v2_beta1_tr_mult": (r"Ours, $g$ carried over, outcome-duel value $\times$ problems left", "#6a4ce2", "P", "-.", 8),
    "sim_design_composite_v2_beta1_tr": ("Sim. + design duels, $g$-part carried over (no outcome duels)", "#3aa58d", "v", "--", 7),
    "pbo_v2_beta1_tr": ("PBO, shared part over physical design carried over", "#e8590c", "X", "--", 6),
    "bope_tr": ("BOPE, $g$ carried over", "#b8922e", "^", "--", 4),
    "ours_v2_beta1": ("Ours from scratch", "#1f6fd0", None, ":", 5),
    "pbo_v2_beta1": ("PBO from scratch", "#e8590c", "s", ":", 5),
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--logs", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--sequences", nargs="*", default=None)
    a = ap.parse_args()
    data = defaultdict(dict)
    for f in sorted(glob.glob(str(Path(a.logs) / "seq-*.json"))):
        L = json.load(open(f))
        data[L["sequence"]][(L["method_name"], L["seed"])] = L
    seqs = a.sequences or sorted(data)
    style.apply()
    K = max(next(iter(data[s].values()))["K"] for s in seqs)
    fig, axes = plt.subplots(len(seqs), K, figsize=(style.FULL_W, 1.75 * len(seqs) + 1.0), sharex=True, sharey="row", squeeze=False)
    for r, seq in enumerate(seqs):
        runs = data[seq]
        for k in range(K):
            ax = axes[r][k]
            nseed = {}
            for m, (label, col, mk, ls, z) in M.items():
                seeds = sorted(s for (mm, s) in runs if mm == m)
                if not seeds:
                    continue
                nseed[m] = len(seeds)
                s_ = runs[(m, seeds[0])]["noise_scale_s"]
                x = np.array([c["n_human"] for c in runs[(m, seeds[0])]["problems"][k]["checkpoints"]])
                R = np.stack([[c["regret"] / s_ for c in runs[(m, s)]["problems"][k]["checkpoints"]] for s in seeds])
                mean = R.mean(0)
                se = R.std(0, ddof=1) / np.sqrt(len(seeds)) if len(seeds) > 1 else np.zeros_like(mean)
                fl = 0.05
                ax.plot(x, np.maximum(mean, fl), label=label, color=col, marker=mk, linestyle=ls, zorder=z, markeredgecolor="white", markeredgewidth=0.4)
                ax.fill_between(x, np.maximum(mean - 2 * se, fl), np.maximum(mean + 2 * se, fl), color=col, alpha=style.BAND_ALPHA, linewidth=0, zorder=z - 1)
            refs = next(iter(runs.values()))["problems"][k]["refs"]
            lab, col, ls = style.REFS["bope_floor"]
            ax.axhline(refs["bope_floor"] / refs["s"], color=col, linestyle=ls, linewidth=0.9, label=lab, zorder=1)
            ax.set_yscale("log")
            ns = sorted(set(nseed.values()))
            ax.set_title(f"{seq.replace('_', ' ')}: problem {k + 1}" + (f"  (n = {ns[0]}" + (f"–{ns[-1]}" if len(ns) > 1 else "") + " seeds)" if k == 0 else ""))
            if r == len(seqs) - 1:
                ax.set_xlabel(f"comparisons spent on problem {k + 1}")
        axes[r][0].set_ylabel("regret / noise scale $s$")
    h, l = [], []
    for ax in axes.ravel():
        for hh, ll in zip(*ax.get_legend_handles_labels()):
            if ll not in l:
                h.append(hh), l.append(ll)
    fig.legend(h, l, loc="lower center", ncol=2, bbox_to_anchor=(0.5, 0.0), columnspacing=1.2, handlelength=2.6)
    fig.suptitle("One person, three related problems (design envelopes of one simulator); mean $\\pm$ 2 s.e.; values below 0.05 drawn at 0.05", fontsize=7, y=0.995)
    fig.tight_layout(rect=(0, 0.78 / fig.get_figheight(), 1, 0.985))
    fig.savefig(a.out)
    print("wrote", a.out)


if __name__ == "__main__":
    main()
