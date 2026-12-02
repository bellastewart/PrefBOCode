"""Shared plotting style for every figure of the paper (import, never copy).

Rules implemented here (proposal, "Style specification"):
* one fixed colour + marker + label per method, in every figure;
* our methods first in the legend, in saturated colours; baselines muted;
  the oracle is a solid black line;
* curves are the mean over seeds with a +/- 2 standard-error band;
* the number of seeds goes into the panel title or caption (plot scripts);
* figures are built at print size (ICML two-column template: 3.25 in column,
  6.75 in full width) with 8 pt text.
"""
from __future__ import annotations

import matplotlib as mpl

COL_W, FULL_W = 3.25, 6.75  # inches, ICML template

# method -> (label, colour, marker, linestyle, zorder). Dict order = legend order.
METHODS = {
    # v2 (notes/13): same colour family as the pilot method they replace; fixed for every figure
    "ours_v2_beta1": ("Ours v2 (joint model, three-action rule)", "#1f6fd0", "o", "-", 10),
    "ours_v2": (r"Ours v2, wide band ($\beta=2$, as pre-registered)", "#6a4ce2", "D", "-.", 8),
    "sim_design_composite_v2_beta1": ("Sim. + design comparisons v2 (ours minus outcome duels)", "#3aa58d", "v", "--", 6),
    "pbo_v2_beta1": ("PBO v2 (same model and pair rule, no simulator)", "#e8590c", "s", "--", 5),
    "ours_joint": ("Ours (joint model, two-phase)", "#1f6fd0", "o", "-", 9),
    "ours_joint_interleaved": ("Ours (joint model, interleaved)", "#6a4ce2", "D", "-.", 8),
    "ours_two_phase": ("Ours (offset model, two-phase)", "#e8590c", "s", "-", 7),
    "ours_two_phase_fixedhp": ("Ours (offset model, fixed hyperparameters)", "#e8590c", "s", ":", 6),
    "sim_design_composite": ("Sim. + design comparisons (composite)", "#3aa58d", "v", "--", 5),
    "bope": ("BOPE", "#b8922e", "^", "--", 4),
    "pbo_eubo": ("PBO (EUBO)", "#c77aa8", "X", "--", 4),
    "separate_sum": ("BOPE + PBO, summed", "#6f7a86", "P", ":", 3),
    "oracle": ("Oracle (BO on true U)", "#000000", None, "-", 2),
}
# Nine curves cannot be separated by colour alone (checked with a CVD
# validator: several pairs fall below the all-pairs threshold), so every
# method also has its own marker and the families differ in line style
# (ours: solid / dash-dot, baselines: dashed / dotted, oracle: black solid).
ORDER = list(METHODS)
BAND_ALPHA = 0.10


def apply() -> None:
    mpl.rcParams.update({
        "font.size": 8, "axes.titlesize": 8, "axes.labelsize": 8, "legend.fontsize": 7,
        "xtick.labelsize": 7, "ytick.labelsize": 7, "font.family": "serif", "mathtext.fontset": "cm",
        "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 0.6,
        "axes.grid": True, "grid.color": "#e3e3e3", "grid.linewidth": 0.5, "axes.axisbelow": True,
        "lines.linewidth": 1.4, "lines.markersize": 3.6, "legend.frameon": False,
        "savefig.dpi": 300, "savefig.bbox": "tight", "figure.dpi": 150,
    })


def line_kwargs(method: str) -> dict:
    label, color, marker, ls, z = METHODS[method]
    return dict(label=label, color=color, marker=marker, linestyle=ls, zorder=z, markeredgecolor="white", markeredgewidth=0.4)


# reference lines (not methods): neutral greys, never a series colour
REFS = {"best_corner_regret": ("best cube corner", "#555555", ":"), "bope_floor": (r"argmax of $g\circ h$ (ignores $a$)", "#999999", (0, (5, 2, 1, 2)))}
