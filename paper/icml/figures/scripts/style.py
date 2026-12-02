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


# =====================================================================================================================
# ICML 2027 extension (paper/icml/figures, 2026-11-30). Copied from figures/style.py and extended; the original is not
# edited. Everything below overrides the pilot-era definitions above for the five main-paper figures.
# Palette: Okabe-Ito based (colour-blind safe). Checked with the dataviz validator (--pairs all): the six hues of Fig. 2
# pass every hard gate (worst CVD dE 7.6, legal with the per-method markers and line styles used here); the Fig. 4 set
# (ours, refine, residual lin, oracle-g residual, PBO) passes likewise. A "lighter shade" marks the variant of a method
# family that has less of something (sim. + design duels = ours without outcome duels; PBO not told S).
# =====================================================================================================================
OURS, OURS_LIGHT = "#0072B2", "#56B4E9"
PBO, PBO_LIGHT = "#D55E00", "#F0A070"

# method -> (label, colour, marker, linestyle, zorder, linewidth). Dict order = legend order (ours first).
M = {
    "ours_v3_knownS": ("Ours (with hint $\\mathcal{J}$)", OURS, "o", "-", 10, 1.8),
    "ours_v2_beta1": ("Ours", OURS, "o", "-", 10, 1.8),
    "sim_design_composite_v3_knownS": ("Ours without outcome comparisons (with hint)", OURS_LIGHT, "v", (0, (4, 1.5)), 9, 1.3),
    "bope_then_refine_knownS": ("BOPE, then refine on hint $\\mathcal{J}$", "#009E73", "D", "-", 7, 1.2),
    "bope_then_refine_knownS_o40": ("BOPE, then refine, 40 outcome comp. (sensitivity)", "#5CC0A0", "d", (0, (3, 1.5)), 7, 1.1),
    "residual_two_phase_lin_knownS": ("Proxy + residual, with hint $\\mathcal{J}$ (guessed $g$)", "#6A3D9A", "P", (0, (5, 1.5, 1, 1.5)), 6, 1.2),
    "residual_two_phase_trueg_knownS": ("Proxy + residual, with hint $\\mathcal{J}$ (oracle trade-off)", "#882255", "X", (0, (1, 1)), 6, 1.2),
    "residual_two_phase_lin": ("Proxy + residual (guessed $g$)", "#6A3D9A", "P", (0, (5, 1.5, 1, 1.5)), 6, 1.2),
    "pbo_v3_knownS": ("Preference-only BO, with hint $\\mathcal{J}$", PBO, "s", "--", 5, 1.2),
    "pbo_v2_beta1": ("Preference-only BO (matched)", PBO, "s", "--", 5, 1.2),
    "pbo_v3": ("Preference-only BO, no hint", PBO_LIGHT, "s", (0, (2, 1.5)), 4, 1.1),
    "pbo_eubo": ("PBO-EUBO (BoTorch)", "#CC79A7", "^", "--", 4, 1.1),
    "bope": ("BOPE", "#E69F00", "^", (0, (6, 2)), 4, 1.2),
    "mobo_pick_refine": ("Pareto pick, then refine", "#999933", "h", "--", 3, 1.1),
    "oracle": ("Oracle (BO on true $U$)", "#000000", None, "-", 2, 1.0),
}
REF_GREY = "#8a8a8a"
BAND_ALPHA_ICML = 0.15


def apply_icml() -> None:
    """Times-like serif (STIX) at print size: 8 pt labels, 7 pt ticks / legend (body text is 10 pt Times)."""
    apply()
    mpl.rcParams.update({
        "font.family": "STIXGeneral", "mathtext.fontset": "stix", "font.size": 8, "axes.titlesize": 8,
        "axes.labelsize": 8, "legend.fontsize": 7, "xtick.labelsize": 7, "ytick.labelsize": 7,
        "pdf.fonttype": 42, "ps.fonttype": 42, "savefig.pad_inches": 0.02, "axes.titlepad": 3,
        "xtick.major.size": 2.5, "ytick.major.size": 2.5, "xtick.major.pad": 2, "ytick.major.pad": 2,
        "axes.labelpad": 2, "legend.handlelength": 2.6, "legend.columnspacing": 1.2,
    })
    # Sub/superscripts: matplotlib shrinks them to 0.7 x the base size (5.6 pt at 8 pt), below the 7 pt print minimum.
    # 0.875 puts a subscript in an 8 pt label at 7.0 pt (figure/abstract pass, 2026-11-30).
    import matplotlib._mathtext as _mt
    _mt.SHRINK_FACTOR = 0.875


def lkw(method: str, **over) -> dict:
    label, color, marker, ls, z, lw = M[method]
    kw = dict(label=label, color=color, marker=marker, linestyle=ls, zorder=z, linewidth=lw, markersize=3.4,
              markeredgecolor="white", markeredgewidth=0.4)
    kw.update(over)
    return kw


def _tight_size(fig):
    import io
    buf = io.BytesIO()
    fig.savefig(buf, format="pdf", bbox_inches="tight", pad_inches=0.02)
    bb = fig.get_tightbbox(fig.canvas.get_renderer())
    return bb.width + 0.04, bb.height + 0.04


def save(fig, path_noext: str, width: float | None = None) -> None:
    """Save PDF + PNG with a tight bounding box whose WIDTH equals `width` (ICML column or text width), so the figure is
    included at 100 % and the fonts print at their nominal size. The figure width is adjusted iteratively for the
    overhang of labels / legends outside the axes."""
    if width is not None:
        for _ in range(10):
            w, _h = _tight_size(fig)
            if abs(w - width) < 0.005:
                break
            fig.set_figwidth(fig.get_figwidth() + (width - w))
    fig.savefig(path_noext + ".pdf")
    fig.savefig(path_noext + ".png", dpi=300)
    w, h = _tight_size(fig)
    print(f"[save] {path_noext}: {w:.2f} x {h:.2f} in (target width {width})")


# =====================================================================================================================
# r10 (2026-12-01, notes/80): BOPE Figure 3 family for EVERY results graph. Rows of small panels, one per problem,
# two-line titles (problem + key setting / trade-off), lines with +/- 2 SE error bars at each checkpoint (no bands),
# black oracle line, dashed grey weak baseline (BOPE), one framed legend below the row, DejaVu Sans as in Fig. 1,
# left + bottom spines only, no grid. One colour per method FAMILY in every results figure (the given / not-given
# variants of a method share the family colour; the figure says which variant is drawn).
# Colours: ours saturated blue and thickest; baselines muted Okabe-Ito-derived tones.
# =====================================================================================================================
BOPE_BLUE, BOPE_BLUE_LIGHT = "#0060B0", "#6FB3E0"
# key -> (label, colour, marker, linestyle, zorder, linewidth). Dict order = legend order (ours first, oracle last).
B = {
    "sd": ("PM-PBO-SD (ours)", BOPE_BLUE, "o", "-", 10, 1.6),
    "pm": ("PM-PBO (ours, with outcome comp.)", BOPE_BLUE_LIGHT, "v", "-", 9, 1.2),
    "pbo": ("Preference-only BO", "#C8743A", "s", "-", 6, 1.0),
    "pbo_not": ("Preference-only BO, not given rel. var.", "#E3B48E", "s", (0, (3, 1.5)), 5, 1.0),
    "btr": ("BOPE, then refine", "#4E9A7E", "D", "-", 7, 1.0),
    "hyb": ("Proxy + residual, guessed trade-off", "#9A7BB5", "P", "-", 6, 1.0),
    "bope": ("BOPE", "#8a8a8a", None, (0, (5, 2.5)), 4, 1.0),
    "oracle": ("Proxy + residual, true trade-off (oracle)", "#000000", None, "-", 3, 1.0),
}
# log method name -> family key
FAMILY = {
    "sim_design_composite_v3_knownS": "sd", "sim_design_composite_v3": "sd",
    "ours_v3_knownS": "pm", "pbo_v3_knownS": "pbo", "pbo_v2_beta1": "pbo", "pbo_v3": "pbo_not",
    "bope_then_refine_knownS": "btr", "bope_then_refine": "btr",
    "residual_two_phase_lin_knownS": "hyb", "residual_two_phase_lin": "hyb",
    "residual_two_phase_trueg_knownS": "oracle", "residual_two_phase_trueg": "oracle", "bope": "bope",
}
G_NAME = {"chebyshev": "Chebyshev", "target_then_min": "Target-then-minimize", "priority": "Priority"}


def apply_bope() -> None:
    """BOPE Fig. 3 look: DejaVu Sans (as Fig. 1), 8 pt everywhere, light axes."""
    mpl.rcdefaults()
    mpl.rcParams.update({
        "font.family": "DejaVu Sans", "mathtext.fontset": "dejavusans", "font.size": 8, "axes.titlesize": 8,
        "axes.labelsize": 8, "legend.fontsize": 8, "xtick.labelsize": 8, "ytick.labelsize": 8,
        "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 0.6, "axes.grid": False,
        "axes.edgecolor": "#333333", "xtick.color": "#333333", "ytick.color": "#333333",
        "xtick.major.size": 2.5, "ytick.major.size": 2.5, "xtick.minor.size": 1.5, "ytick.minor.size": 1.5,
        "xtick.major.width": 0.6, "ytick.major.width": 0.6, "xtick.minor.width": 0.5, "ytick.minor.width": 0.5,
        "xtick.major.pad": 1.5, "ytick.major.pad": 1.5, "axes.labelpad": 1.5, "axes.titlepad": 3,
        "lines.linewidth": 1.0, "legend.frameon": True, "legend.edgecolor": "#cccccc", "legend.fancybox": False,
        "legend.handlelength": 2.2, "legend.columnspacing": 1.4, "legend.handletextpad": 0.5,
        "legend.borderpad": 0.4, "legend.labelspacing": 0.3,
        "pdf.fonttype": 42, "ps.fonttype": 42, "savefig.dpi": 300, "savefig.bbox": "tight",
        "savefig.pad_inches": 0.02, "figure.dpi": 150,
    })


def bkw(key: str, **over) -> dict:
    """Errorbar kwargs: line + bar in the method colour, small marker (none for references), no caps (as BOPE)."""
    label, color, marker, ls, z, lw = B[key]
    kw = dict(label=label, color=color, linestyle=ls, linewidth=lw, zorder=z, marker=None, markersize=2.6,
              markeredgewidth=0, elinewidth=0.7, capsize=0)
    kw.update(over)
    return kw
