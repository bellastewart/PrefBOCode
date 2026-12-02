# 76 — Fig. 1 restyled to BOPE Fig. 1 conventions (2026-12-01)

Request: Fig. 1 should match BOPE's Fig. 1 style (proposal figure plan, row 'Fig. 1').

## Reference viewed
`/global/u2/i/istewart/prefBO/figures/references/ref_bope_fig1.png` and BOPE p. 2 rendered from `pdfs/2203.11382.pdf`.
BOPE caption: the dashed loops are the achievable outcome sets under independent posterior sample paths of the outcome
model (not utility contours); x = outcome vectors shown to the DM at iterations 1/5/9.

## What changed (only figure files/scripts, Fig. 1's caption and its float environment)
- `figures/scripts/fig1_concept.py`: data part unchanged (same task RE37/Chebyshev/bump, lambda 3.93; same run
  `v5_R3_dev/RE37_chebyshev_bump_lam3.93_dnat_fa5087__sim_design_composite_v3_knownS__b100__s0.json`, PM-PBO-SD told J,
  seed 0, final regret 0.03 s; argmax g∘h regret 10.00 s = logged bope_floor). Drawing rewritten:
  - single column (3.25 x 1.57 in; was full width 6.75 x 1.79 in), two near-square panels; BOPE Fig. 1 is a single
    square in one column. Labels/titles 8 pt (subscripts 7.0 pt), ticks and legend 7 pt.
  - DejaVu Sans / dejavusans mathtext set locally in the script (style.py NOT changed; other figures stay STIX serif,
    so no other figure was regenerated). Full frame.
  - (a) g(y)/s: Reds filled contours (60 levels, darkest 15 % of the map cut so black marks stay visible), no colour
    bar; h(X) as a thick blue outline (no fill); x = simulated outcomes, shade by window: up to iteration 10 (incl. the
    10 Sobol initial points; 15), 11-20 (5), 21-100 (21); dashed = achievable set under the outcome-model posterior mean
    after iteration 10 / 20 / 100 (BOPE uses sample paths; we use the mean, one loop per iteration).
  - (b) lambda*a(x)/s on the x2-x3 slice through x*_U (x1, x4 at x*_U), same Reds map; x = the two designs compared at
    iteration 10 / 20 / 100 (BOPE convention: the pair queried at that iteration), projected onto the slice; dashed = the
    top 10 % of the slice under the model's estimate of the a-component after that iteration (scale-free level, because
    the estimate's amplitude grows with k: ranges 3.4 / 8.6 / 26 latent units vs about 70 s for the truth). Estimated
    maximiser on the slice: (0.94, 0.20) at k=10 (next to the diamond), (0.65, 0.12) at k=20, (0.75, 0.29) at k=100
    (star at (0.71, 0.24)).
  - star (yellow, black edge) = optimum of U; white diamond = argmax g∘h; no arrow, no text box. 'Iteration' legend
    (framed, 10/20/100) in the empty light corner of (b).
  - contourf rasterised (MuPDF showed white seams between bands in the vector PDF).
  - iterations 10, 20, 100 fixed by rule (first two checkpoints + end), not chosen after looking.
- `figures/scripts/fig1_refit.py` (new): iteration-wise estimates are not logged, so they are REFITTED from the logged
  queries with the frozen code v5_R3 (read-only import): V3Engine with the logged method config, given the logged
  simulations and design comparisons before comparison k+1 (logged labels; no new queries, no simulated answers),
  outcome GP fitted, `build()` called. Difference to the run: preference hyperparameters fitted from scratch at k rather
  than warm-started, so estimates may differ slightly from what the run used. Cached in `scripts/_cache/fig1_refit_*.npz`.
- `sections/01_introduction.tex`: Fig. 1 float `figure*` -> `figure`, `\columnwidth`, placeholder height 4cm; caption
  rewritten (finding first, then panels, then markers/lines). Backup of the file before the edit:
  `figures/unused/01_introduction_pre_fig1restyle.tex.bak`. Pre-restyle script/PNG: `figures/unused/fig1_concept_pre_restyle_r8.*`.
- `figures/README.md`: Fig. 1 entry updated (r9 bullet).

## Checks
- Build: TeX Live 2024 (`/global/common/software/nersc9/texlive/2024`), `latexmk -pdf -outdir=build_fig main.tex`:
  Fig. 1 on p. 2 (left column, top); Impact Statement starts on p. 8, so the main text stays within 8 pages (the page
  count of the whole PDF changed during the session because other editors are cutting appendix material).
- Renders: `renders_fig/fig1_side_by_side_bope.png` (BOPE p. 2 crop vs our p. 2 crop, same scale),
  `renders_fig/fig1_page2.png` (full page).
- Remaining deviations from BOPE (deliberate): two panels instead of one; panel labels '(a) g(y)', '(b) λa(x)';
  star/diamond for the two optima (BOPE marks no optimum); colour map truncated at 85 %; dashed loops from the posterior
  mean, not sample paths. Visual caveat: on the (b) slice the 10 s gap between diamond and star is a small colour step
  (lambda*a spans ~70 s there); the caption states the 10 noise scales explicitly.

## r9b — coordinator fixes (same day)
1. Colour normalisation: Reds, 60 levels over a fixed window below each panel's maximum, lower values white
   (extend='both'). (b) window 15 s below the slice max. A 5th–100th-percentile range (-47..0 s) would NOT show the point:
   the diamond's projection sits at -12.2 s (true lambda*a/s at x*_gh: -12.9; at x*_U: -0.3), near the slice median,
   so it would still be dark. With 15 s it sits in near-white, the star in the dark core. (a) window 30 s below the box
   max (a 15 s window topped at the best achievable g, -11.6 s, gave a heavy saturated block; rejected). Windows stated
   in the caption. g∘h/s at x*_gh -11.6 vs at x*_U -14.1 (diamond is 2.6 s better on g, 12.6 s worse on a).
2. Star s=85, diamond s=30 (white, black edge), clip_on=False; (b) limits nudged to [-0.04, 1.04] with a light-grey
   face outside [0,1]^2 so the diamond at x3=0 is fully visible.
3. (a) dashed estimates only for iterations 10 and 100 (20 omitted; it overlapped). (b) keeps all three.
4. Caption rewritten in BOPE's plain declarative style (finding first, 7 sentences, no colons).
Rebuilt: Fig. 1 on p. 2, Impact Statement on p. 8. Side by side re-saved: renders_fig/fig1_side_by_side_bope.png.

## r10 — coordinator: single-panel options (2026-12-01)
Intermediate r10 states (two-panel figure* with soft exp-normalised heatmaps, rounds 2/50/100, zoom insets for the
coinciding late queries) were superseded: the user wants ONE single-panel, column-width figure. The two-panel script
`scripts/fig1_concept.py` is left at its last state (option A, dropped); `scripts/fig1_refit.py` is unused now.
Built (all text 7-8 pt DejaVu Sans at 100 % size, fixed layout, no tight bbox):
- **B** `scripts/fig1_option_b.py` -> `figures/fig1_optB.{pdf,png}` (3.25 x 2.25 in). Real task functions: line
  x(t) = x*_gh + t (x*_U - x*_gh), t in [0, 2] (t<0 leaves the cube, x3<0). Curves g(h(x))/s, lambda*a(x)/s, U/s.
  Checks printed: argmax_t g∘h = 0, argmax_t U = 1; at t=0 g∘h -11.55, λa -12.89, U -24.45; at t=1 g∘h -14.15,
  λa -0.30, U -14.45; regret 10.00 s (= logged bope_floor). x*_gh cached in `_cache/fig1_xgh.npy`.
- **C** `scripts/fig1_option_c.py` -> `figures/fig1_optC.{pdf,png}` (3.25 x 1.80 in). Schematic, no data.
- Side by side: `renders_fig/fig1_options.png`.
Paper NOT yet switched (01_introduction.tex still holds the r9 single-column float with the old caption); finalize
after the choice.

Caption draft B: "A method that sees only the simulator optimizes the wrong thing. The figure follows a line through
the design space of the RE37 problem that passes through two designs. The dashed blue line is the measured part
g(h(x)), the dotted orange line is the unmeasured part λa(x), and the black line is their sum, the utility U. The
diamond maximizes the measured part, which is all that a method without design comparisons can learn, and the star
maximizes U. The diamond gives up 10 noise scales of utility because it ignores the unmeasured part."

Caption draft C: "The utility of a design combines a measured and an unmeasured part. A simulator h maps the design x
to outcomes y, and the engineer's trade-off g turns the outcomes into the measured part of the utility U. An
unmeasured quality a of the design adds to it. A simulation reveals h, an outcome comparison reveals g, and a design
comparison reveals U as a whole, including a."

Recommendation: B. It shows both points with real functions (the three parts, and the 10-noise-scale loss of the
simulator-only optimum); C shows the structure and the query types but not the failure.

## r11 — option B chosen and finalized (2026-12-01)
- `scripts/fig1_concept.py` is now option B (old two-panel script -> `unused/fig1_concept_optionA_r10.py`, refit helper
  -> `unused/fig1_refit_optionA.py`, option C script/outputs and intermediate PDFs/PNGs -> `unused/`). make_all.sh unchanged.
- Output `figures/fig1_concept.{pdf,png}`, 3.25 x 2.58 in, included at \columnwidth (100 %). DejaVu Sans, axis labels
  9 pt, ticks and annotations 8 pt. Top labels: "simulator-/only/optimum" (3 lines, left-aligned at t=0) and
  "true/optimum" (centred at t=1), clear of each other and of the top tick; regret label below the U curve.
- Colours avoid the method colours of style.M: U black solid, measured part grey #6b6b6b dashed, unmeasured part
  sienna #A0522D dotted (no method uses grey/sienna; PBO is #D55E00 vermilion, BOPE #E69F00 — sienna is darker and
  dotted, and the figure has no methods).
- Caption (BOPE style, finding first, no colons, 6 sentences) in sections/01_introduction.tex; float `figure`,
  \columnwidth. Numbers in the caption: 10 noise scales (= logged bope_floor 10.00 s; unchanged from before).
- Build: Fig. 1 on p. 2 (left column top), Impact Statement on p. 8 (main text within 8 pages). Page render:
  renders_fig/fig1_page.png; checked: no overlaps of labels, markers, curves or ticks.

## r12 — single-panel BOPE Fig. 1 clone (2026-12-01; option B rejected by the user)
- `scripts/fig1_concept.py` rewritten (option B -> `unused/fig1_concept_optionB_r11.py`). One panel, 3.25 x 2.72 in,
  `figure` at \columnwidth. Outcome space of RE37 (y1, y2 in [-0.15,1.15] x [-0.2,1.15]); Reds filled contours, 100
  levels, intensity ((g - min)/(max - min))^1.6 over the view (smooth fade to white at low g, no cutoff, rasterised);
  blue (#1a8cff) 2 pt outline of h(X); no colourbar; DejaVu Sans 7.5 pt (BOPE prints at about 7 pt; measured cap
  heights on the 220-dpi crop); ticks every 0.5; 'Iteration' legend upper right, framed.
- Iterations 1, 5, 9 as in BOPE (iteration k = the run's k-th simulation after its 10 Sobol initial designs; the run
  has no outcome comparisons, so the x's are simulated outcomes): (0.354, 0.859), (0.743, 0.644), (0.773, 0.523).
- Dashed loops: the reachable set under the outcome GP refitted (frozen models.fit_outcome_model, read-only) to the
  logged simulations up to iterations 1/5/9 (11/15/19 points), posterior mean on 2^14 Sobol designs; cache
  `_cache/fig1_hhat_*.npz`. The run does not log intermediate models. Mean instead of BOPE's sample paths.
- Star = h(x*_U) (0.670, 0.617), diamond = h(argmax g∘h) (0.773, 0.681). Star and diamond do not overlap. The
  iteration-5 outcome lies 0.048 from the diamond (a genuine near-coincidence, not moved); at print size the cross's
  arm touches the diamond's tip. Optima drawn on top.
- Caption replaced (BOPE style; finding first, then heatmap, blue line, x's, dashed lines, diamond, and that a moves the
  star away; number 10 noise scales unchanged).
- Build: Fig. 1 on p. 2, Impact Statement on p. 8. Renders: renders_fig/fig1_side_by_side_bope.png, renders_fig/fig1_page.png.
