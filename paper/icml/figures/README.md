# Main-paper figures (ICML 2027) — generated 2026-11-30

All figures are produced by the scripts in `scripts/` from the per-run JSON logs only (no project summariser), at ICML
print width (full width 6.75 in, single column 3.25 in; the saved tight bounding box has exactly that width, so include
them at 100 %: `\includegraphics[width=\textwidth]{...}` / `\columnwidth`). Fonts: STIX (Times-like), 7–8 pt.
Regret is in noise scales s (multiples of the Bradley–Terry scale of each task). Bands and bars are mean ± 2 SE.

Regenerate everything (Figs. 1, 2, 4, 5): `scripts/make_all.sh` (single thread, one process). Parsed logs are cached incrementally in
`scripts/_cache/` (keyed by file name, size, mtime), so new logs are picked up on rerun. Each script writes the numbers
it plots to `scripts/data_figN.csv`. Style: `scripts/style.py` (copy of `figures/style.py`, extended at the bottom:
Okabe–Ito-based colours checked with the dataviz CVD validator, one colour + marker + line style per method, ours first
and strongest). **Notation (paper revision):** the hint set is $\mathcal J$ (`\Ss` in main.tex; formerly $S$); legends
say "with hint $\mathcal J$" / "no hint" (arms "told $\mathcal J$" in the text). Lighter shades mark a variant with
less of something (ours without outcome comparisons, PBO with no hint) or a sensitivity arm (BtR with 40 outcome
comparisons); the lighter shades sit below the CVD/normal-vision floors against their parent colour by design, and are
separated by marker and line style. Log reader: `scripts/logs.py`. Reference figures and notes: `figures/references/` (`NOTES.md`).

## Fig. 1 — `fig1_concept.pdf` (single column) — `scripts/fig1_concept.py`
- **r12 (2026-12-01, notes/76): single-panel clone of BOPE Fig. 1** (RE37 outcome space, g heatmap, h(X) outline, x's at
  iterations 1/5/9 of one PM-PBO-SD run, dashed refitted outcome-model sets, star/diamond), 3.25 x 2.72 in. r11 below is superseded.
- **r11 (2026-12-01, notes/76): REPLACED by a 1-D slice line plot** (U, g(h(x)), lambda*a(x) along the line through
  argmax g∘h and argmax U on RE37; real task functions, no run data), 3.25 x 2.58 in, DejaVu Sans 8–9 pt. Everything
  below in this section describes earlier heatmap versions (scripts in `unused/`).
- **r9 restyle (2026-12-01, notes/76):** rebuilt in BOPE Fig. 1 conventions: two near-square panels in ONE column
  (3.25 × 1.57 in, `figure` at \columnwidth), DejaVu Sans (Fig. 1 only; style.py unchanged), matplotlib Reds filled
  contours (darkest 15 % cut, rasterised), no colour bars, thick blue outline of h(X), bold x markers shaded by iteration
  (k = 10, 20, 100 design comparisons: black / grey / near-white), dashed model estimates in matching shades (refitted
  from the logged queries with the frozen code, `fig1_refit.py`; cache `_cache/fig1_refit_*.npz`), one framed
  'Iteration' legend; star = optimum of U, diamond = argmax g∘h; no arrow / annotation box. Labels 8 pt, ticks/legend 7 pt.
  r9b: colour windows of 30 s (a) / 15 s (b) below each panel's max, lower values white; (a) dashed only k = 10, 100;
  larger star/diamond, (b) limits [-0.04, 1.04].
  Pre-restyle script and PNG: `unused/fig1_concept_pre_restyle_r8.*`. The bullets below describe the r8 version.
- **r8 (2026-12-01, notes/66):** dots regenerated from one PM-PBO-SD run (`v5_R3_dev/RE37_chebyshev_bump_lam3.93_dnat_fa5087__sim_design_composite_v3_knownS__b100__s0.json`, frozen code e450d3c649c72ddc; 41 simulations, 0 outcome and 100 design comparisons, final regret 0.03 s). The `ours_v2_beta1` description below is the pre-r8 version.
- **Suggested caption (finding first):** On RE37, the design that maximises the measured trade-off $g\circ h$ (diamond)
  loses 10.0 s of utility to the unmeasured part $a$; the true optimum of $U$ (star) lies inside the achievable outcome
  set, where a simulator-only method has no reason to go. (a) outcome space with $g$ (grey), the achievable set
  $h(\mathcal X)$ (blue) and one run of our method's simulations and outcome comparisons; (b) a 2-D slice of design
  space through $x^\ast_U$ with $\lambda a$ (brown) and contours of $g\circ h$.
- **Data:** task RE37, Chebyshev $g$, bump $a$ on coordinates 0–2, $\lambda=3.93$ (`suite/frozen_breadth.json`), evaluated
  with the frozen code `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v5_R3/` (Task API; no method run). $x^\ast_U$,
  $u^\ast$ from the logs of that task (cached optimum). argmax $g\circ h$ by 16,384 Sobol points + 24 L-BFGS-B starts;
  its regret (10.00 s) equals the logged `refs.bope_floor`. Queried points: `suite_breadth/RE37_chebyshev_bump_lam3.93_dnat_fa5087__ours_v2_beta1__b100__s0.json`
  (33 simulations, 2 outcome and 98 design comparisons, final regret 0.78 s). One run, so no seed count applies.
- **Slice:** coordinates $x_2, x_3$ (the two on which $x^\ast_U=(0.302, 0.710, 0.238, 0)$ and
  $x^\ast_{g\circ h}=(0.396, 0.961, 0, 0)$ differ most); $x_1=0.302$, $x_4=0$ fixed at $x^\ast_U$. The diamond is the
  projection of $x^\ast_{g\circ h}$ (its $x_1$ is 0.396, not 0.302); design-comparison points are projections too.
- **Reference:** BOPE Fig. 1 (heatmap of $g$, achievable boundary, queried pairs). We add colour bars (units) and panel (b).

- **Layout (2026-11-30 figure pass):** 6.75 × 1.89 in, included at \textwidth with no scaling; no figure legend (symbols explained in the caption); min. printed text 7.0 pt.

## Fig. 2 — `fig2_heldout_dimension.pdf` (full width) — `scripts/fig2_heldout_dimension.py`
- **Suggested caption:** Told which coordinates $a$ depends on, our method's regret after 100 comparisons stays at
  or below 1.4 s up to $d=50$ on all five held-out problems, while preference-only BO given the same information rises with
  $d$ to 3.4–6.9 s; a proxy-plus-residual baseline told $S$ and given the true trade-off is lower still (pooled 0.36 vs
  0.63 s at $d=50$), and the same baseline with a guessed trade-off fails on RE41 and RE42. Mean ± 2 SE over 10 seeds;
  dashed grey: regret of argmax $g\circ h$. **Paper caption fix needed:** 05_experiments.tex says ``told $S$'' in the
  legend means told the hint set; the legend now reads "with hint $\mathcal J$" / "no hint", so that clause can go.
- **Data:** `v5_heldout_knownS` (ours_v3_knownS, sim_design_composite_v3_knownS, pbo_v3_knownS, pbo_v3, bope),
  `v5_K6_baselines` (bope_then_refine_knownS), `v5_K7_residual_knownS` (residual_two_phase_{lin,trueg}_knownS; drawn only
  if all 460 logs are readable — they were, 460/460, at 19:55). Final regret at 100 comparisons. **10 seeds (0–9) in
  every cell** (5 problems × 4 dimensions × 8 arms). RE33 (also in the logs) is not a held-out problem and is not drawn.
- **RE35 native rescoring:** every arm of that cell is shifted by +0.0943 s (`analysis_heldout/optimum_check.csv`); this
  reproduces `analysis_heldout/runs_rescored.csv` exactly (29,900 rows, max |diff| 0) and is applied to K6/K7 as well.
  notes/31 §2 shows the true optimum is ≥ 0.168 s above the cached one, so the RE35 native absolute values are still
  ≥ 0.074 s too low (common shift; differences unaffected).
- **Reference curve:** Xu et al. Fig. 3 overlays a reference growth curve. We do **not** overlay a theoretical scaling:
  the theory (paper/main_theorem.tex, "How the design dimension d enters human effort") bounds comparisons-to-accuracy
  with unknown constants, not regret at a fixed budget, and its prediction for the told-$S$ setting is only that human
  effort does not grow through $h$ (no curve to draw). Log $y$ because regret spans 0.1–40 s; log $x$ (d = native, 10,
  20, 50). Same $y$-range in every panel.
- **No oracle:** no BO-on-true-U arm was run on the held-out cells (checked: no `oracle` logs in v5_heldout_knownS,
  _baselines, K6, K7), so no oracle line is drawn.

## (unused) Fig. 3 — `unused/fig3_decomposition.pdf`
No longer referenced by the paper (replaced by Table `tab:factorial`); moved with its script and data to `unused/`
on 2026-11-30 and removed from `make_all.sh`. Its labels use the old notation ($S$, "search") — do not include it.
The recomputed numbers it held (all matching notes/31 and the paper's factorial table) are kept below for reference.

### Former Fig. 3 notes
- **Suggested caption:** Of the 4.70 s gap at $d=50$ between preference-only BO told $S$ and our method, about 2.7 s
  comes from using a simulator at all, 1.1 s from knowing $S$ on top, 0.8 s from our method's own machinery and 0.02 s
  from outcome comparisons. Steps follow existing arms (each a paired difference, pooled over the 5 held-out problems,
  mean ± 2 SE over 10 seeds).
- **Chain:** pbo_v3_knownS 5.33 → residual_two_phase_lin (not told S; `v5_heldout_knownS_baselines`) 2.59 →
  bope_then_refine_knownS (K6) 1.45 → sim_design_composite_v3_knownS 0.65 → ours_v3_knownS 0.63. **10 seeds (0–9),
  5 problems, d = 50, 100 comparisons.**
- **Recomputed vs notes/31 §4 / §4-A (±1 SE there, ±2 SE in the figure):** total 4.700 ± 0.148 (notes 4.70 ± 0.15);
  simulator step 2.738 ± 0.133 (2.74 ± 0.13); S step 1.140 ± 0.211 (notes "≈ 1.1", from a log splice; here from the K6
  arm); btr − ours 0.822 ± 0.195 (0.82 ± 0.19); sim_design − ours 0.023 ± 0.083 (0.02 ± 0.08); pbo_knownS − btr 3.879 ±
  0.273 (3.88 ± 0.27). **No disagreement beyond rounding.** Presentation note: notes' "machinery 0.82" includes the
  outcome-comparison step; the figure splits it into 0.80 (btr → sim_design) + 0.02 (sim_design → ours).
- **Open issue (new data, not in notes/31):** with K7 complete, the S step is route-dependent. Telling the residual
  baseline $S$ does not help it on average: residual_two_phase_lin_knownS pooled 3.85 ± 0.06 (vs 2.59 not told S; it
  fails on RE41, 14.4 s, and RE42, 4.1 s), while residual_two_phase_trueg_knownS reaches **0.36 ± 0.02, better than ours
  by 0.27 ± 0.07 s** (1 SE; lower on all 5 problems: 0.21/0.16/0.11/1.10/0.21 vs ours 0.61/0.41/0.30/1.38/0.44). The
  waterfall uses the guessed-g, not-told-S arm for the simulator step, as notes/31 does; the paper should say so.

## Fig. 4 — `fig4_family.pdf` (full width) — `scripts/fig4_family.py`
- **Suggested caption:** Two-phase hybrids plateau once their trade-off estimate is frozen: BOPE-then-refine stops
  improving after about 50 comparisons (pooled 1.45 s) and proxy-plus-residual with a guessed trade-off stalls at
  3.8 s pooled, while our method keeps improving to 0.63 s; only the residual baseline given the true trade-off ends
  lower (0.36 s); freezing after 40 instead of 20 outcome comparisons (sensitivity arm) ends at 1.27 s. Regret vs human
  comparisons at $d=50$, all methods with hint $\mathcal J$, mean ± 2 SE over 10 seeds.
- **Panel rule (applied by the script):** the held-out problems with the largest, median and smallest gap
  bope_then_refine_knownS − ours_v3_knownS at 100 comparisons, d = 50: RE42 (+1.99), RE34 (+0.74), RE35 (+0.13); plus a
  pooled panel (per-seed mean over all five problems). Note: the rule does not select RE41, where the guessed-g
  residual arm plateaus at 14.4 s; that failure shows only through the pooled panel (and in Fig. 2).
- **Data:** as Fig. 2 (ours_v3_knownS, pbo_v3_knownS; K6; K7 complete) plus the K6b sensitivity arm
  bope_then_refine_knownS_o40 (`v5_K6b_btr_o40`, 230/230 logs; drawn only when complete; lighter green, dashed,
  thin-diamond markers). K6b at d = 50: pooled 1.27; per problem RE34 1.20, RE35 0.66, RE41 1.03, RE42 2.73, RE61 0.74;
  K6b − ours = +0.6455 ± 0.1387 (SE), 9/10 seeds (paper text: "0.64 ± 0.14", pooled 1.27 — agrees; 0.6455 rounds to
  0.65, a rounding difference only). **10 seeds (0–9)** at every checkpoint
  (10, 20, …, 100). Log $y$, shared range; grey dashed = argmax $g\circ h$ (≈ 10 s by task construction). No oracle arm
  exists for these cells. Ours is behind early (10–20 comparisons; see notes/31 §9) — visible, not hidden.
- **Reference:** BOPE Figs. 2/3 (row of small panels, one shared legend below, two-line titles); deviations: shaded
  bands instead of vertical error bars, shared y-range (both required by our style spec).

## Fig. 5 — `fig5_breadth.pdf` (full width) — `scripts/fig5_breadth.py`
- **Suggested caption:** At native dimension, our method is indistinguishable at 100 comparisons from matched
  preference-only BO (+0.05 ± 0.08 s), Pareto-pick-then-refine (−0.03 ± 0.09) and proxy-plus-residual with a guessed
  trade-off (−0.18 ± 0.19), and better than BoTorch PBO-EUBO (−0.51 ± 0.15) and BOPE (−10.3 ± 1.7); BO on the true
  utility is 0.43 ± 0.20 s better. Paired differences ours − other per problem (24 tasks on 8 BOCoDe problems, tasks
  averaged within problem; mean ± 2 SE over 20 seeds), and the mean of the 8 problems ± 2 SE over problems.
- **Data:** `suite_breadth` (ours_v2_beta1, pbo_v2_beta1, pbo_eubo, bope, oracle), `suite_baselines`
  (residual_two_phase_lin), `suite_baselines2` (mobo_pick_refine). Paired on full task key + seed. **24 tasks × 20 seeds
  (0–19) = 480 pairs for every comparator**; RE21 has 1 task, RE42 5, the others 3.
- **Metrics:** final regret at 100 comparisons; "area under the regret curve" = mean regret over the 10 checkpoints
  (10, …, 100), **uncapped**. BOPE and the oracle have their own x scale (grey panels); the four other comparators share
  one x range per metric. RE35's cached optimum is slightly low; paired differences are unaffected.
- **Cross-check vs notes/27 R2.5:** final regret ours − mobo_pick_refine −0.03 and ours − residual_lin −0.18 (per
  problem identical to the table). notes/27's AUC is the mean of min(r, 10); with that cap I reproduce it exactly
  (−0.46, +0.05; RE33 −2.18 …). The figure uses the uncapped mean, which gives −0.49 and +0.09 — a definition
  difference, not a data disagreement. The paper text must state which AUC it quotes.
- **Form:** dot + ±2 SE whisker per problem rather than filled bars (cleaner with 9 rows × 6 comparators).

## Mapping to the proposal's exhibit list (research-proposal, "Figures and presentation plan")
- Proposal Fig. 1 (concept, BOPE Fig. 1) → our Fig. 1, as specified.
- Proposal Fig. 2 (human comparisons vs d, Xu Fig. 3) → our Fig. 2, drawn as *final regret at a fixed budget* vs d
  (what was logged); no comparisons-to-target metric and no theory overlay (see Fig. 2 notes).
- Proposal Fig. 3 (win map over λ and d) → **not produced**: no current experiment varies λ jointly with d for the
  final method; the slot is taken by the decomposition (our Fig. 3). No data invented.
- Proposal Fig. 4 (regret vs total cost, BOPE Fig. 3 / Xu Fig. 2) → our Fig. 4, x = human comparisons only. Simulation
  counts are not on an axis: at d = 50 the simulator arms use ≈ 150 simulations and preference-only BO none
  (notes/31 §7); the caption or text should say so. A total-cost variant is not produced.
- Proposal Table 2 (final regret across BOCoDe problems) → our Fig. 5 (paired differences) for the breadth study.
- E1 padding sweep → superseded by the lifted dimension study (Fig. 2).
- Table 1 (Kayal et al. Table 1) → `table1_prior_work.tex`, a LaTeX draft built from notes/01, notes/06,
  paper/main_theorem.tex and the bounds printed in Kayal et al. Table 1; the "Ours" row must be cross-checked against
  the final theorem statements (TODO in the file). Citation keys are placeholders.
- Oracle line: drawn where an oracle was run (breadth: Fig. 5, own panel); no held-out oracle exists (Figs. 2–4).

## Open issues / pending
- Nothing is waiting on running jobs: K7 (460/460) and K6b (230/230) are complete and included in Figs. 2 and 4. If
  either set is incomplete on a rerun, the scripts drop those arms automatically.
- **Check against the paper's tables (2026-11-30, after the revision):** all 120 cells of `app_table_heldout.tex` that
  Fig. 2 plots (5 problems × 4 d × Ours, w/o O, PBO+$\mathcal J$, PBO, BtR+$\mathcal J$, BOPE) match
  `scripts/data_fig2.csv` in mean and SE to ≤ 0.006 (0 mismatches); Fig. 4 pooled levels (0.63, 1.45, 1.27, 3.85,
  0.36, 5.33) match `tab:factorial`; per-problem K7/BtR values match `app_table_family.tex`.
- Paper-level issues the figures expose (from the logs, see Fig. 3 notes): residual_two_phase_trueg_knownS beats ours at
  d = 50; "flat in d" is exploratory (notes/31 §1.4) and sim_design is equally flat.

**r9 (2026-12-01, space only; data unchanged).** Figure heights reduced to fit the new truss baseline paragraph:
Fig. 1 (`fig1_concept.py`) 1.85 → 1.72 in; Fig. 2 (`fig2_heldout_dimension.py`) 1.75 → 1.6 in; Fig. 3
(`fig_comparisons_vs_d.py`, also its ε = 1/3 appendix versions) 4.0 → 3.3 in, hspace 0.42 → 0.5, legend anchor
−0.48 → −0.62. Font sizes unchanged. `data_fig2.csv` and `data_fig_comparisons_vs_d.csv` regenerated byte-identical.

## r10 (2026-12-01, notes/80): BOPE Figure 3 family for every results graph
`scripts/fig_regret_curves.py` -> `fig_heldout_curves.pdf` (main, replaces Fig. 2), `fig_truss_curves.pdf` (main, new),
`fig_heldout_vs_d.pdf` (appendix, old Fig. 2 content restyled); `scripts/fig_comparisons_vs_d.py` -> `fig_effort_vs_d*.pdf` (old column-width `fig_comparisons_vs_d*.pdf` left in place, rebuilt by `unused/fig_comparisons_vs_d_pre_bope_r10.py`)
now a full-width row of three (figure*). Style: `style.apply_bope()`, `style.B` / `style.FAMILY` (one colour per method
family in every results figure), DejaVu Sans 8 pt, ±2 SE error bars (no bands), black oracle, dashed grey BOPE, framed
legend below. Data: `scripts/data_fig_regret_curves.csv`. Pre-r10 effort script/PNG and style.py in `unused/*_pre_bope_r10*`.
