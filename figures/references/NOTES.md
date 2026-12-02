# Reference figures (viewed 2026-11-30, rendered at 150/200 dpi with PyMuPDF; pdftoppm is not installed)

PDFs in `pdfs/` (arXiv 2203.11382 BOPE, 2505.23673 Kayal et al., 2402.05367 Xu et al.). Full pages: `bope_p2/p8/p19/p20.png`,
`kayal_p2.png`, `xu_p8/p9.png`; crops: `ref_*.png`.

**BOPE Figure 1** (`ref_bope_fig1.png`, p. 2) -> our Fig. 1.
- Single square panel in one column; axes "y1 (outcome 1)", "y2 (outcome 2)", linear, plain tick labels.
- Utility g_true as a single-hue (red) sequential heatmap, darkest = best, no colour bar.
- Achievable outcome set as a thick solid blue closed curve; posterior sample sets as dashed loops in greys.
- Queried outcomes as x markers, shade = iteration, with a small framed legend titled "Iteration" in the upper right.
- Caption: first sentence names what is shown ("Preference exploration for a problem with a two-dimensional outcome space"), then decodes each mark.

**BOPE Figures 2/3 and supplement 5/6** (`ref_bope_fig2_fig3.png`, `ref_bope_fig5_supp.png`, `bope_p20.png`) -> our Figs. 2 and 4.
- One row of four small panels (one per test problem), full text width; two-line panel titles: "Problem (d=5, k=3)" / utility name.
- y label only on the leftmost panel ("Max value identified" / "Max utility achieved"); x "Number of comparisons" (or "Batch") on every panel; each panel has its own y-range (we deviate: our spec asks for a shared y-range).
- Mean with +/-2 SE as vertical error bars at every checkpoint (every 5 comparisons); solid lines for the proposed methods, dash-dot for variants; tab10 colours.
- Oracle "True Utility" drawn as a solid black line (Fig. 3/6) as an upper bound.
- One shared legend in a framed box centred below the row of panels, in 1-2 rows. Caption: what is plotted, then "CIs are +/-2 standard errors of the mean across N simulation replications".

**Xu et al. Figure 2** (`ref_xu_fig2.png`, p. 8) -> our Fig. 4 (anytime curves).
- Two stacked panels in one column: cumulative regret (top), suboptimality of reported solution (bottom), x = "Step".
- Lines with small markers at every step and shaded bands (+/-0.1 sd, unusual); bright tab colours; ours blue/green.
- Shared framed legend below both panels, 3 columns. Serif (Times) fonts throughout, small.
- Caption: one sentence stating what is shown, then the band definition and method definitions.

**Xu et al. Figure 3** (`ref_xu_fig3.png`, p. 9) -> our Fig. 2 (dimension figure).
- Two stacked panels with titles "d = 12": log-log cumulative regret with a "Linear Growth" reference line (thin), and linear-scale suboptimality with shaded bands.
- Axis labels state the scale ("Cumulative Regret in log Scale", "Step (log scale)"). Legend in a framed box below, one row.
- Caption: "Cumulative regret in log scale and the suboptimality ... for a 12-dimensional problem"; band definition at the end.

**Kayal et al. Table 1** (`ref_kayal_table1.png`, p. 2) -> our Table 1.
- Very compact: caption above ("Table 1. Comparison of regret bounds in BOHF."), one column per work (cited header), one row of O~(.) bounds, full grid lines, "This work" in bold.

## What we adopted / where we deviate (see paper/icml/figures/README.md)
- Adopted: one row of small panels per problem with one shared legend below (Figs. 2, 4); y label on the leftmost panel only;
  black oracle line where an oracle exists; heatmap + achievable boundary in Fig. 1 (single-hue sequential map, boundary as thick line);
  serif fonts; framed legend below the panels.
- Deviations required by our style spec: +/-2 SE as shaded bands (BOPE uses vertical error bars; Xu uses bands);
  shared y-range across the panels of one figure (BOPE does not).
