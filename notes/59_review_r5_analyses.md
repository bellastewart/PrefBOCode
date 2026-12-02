# 59 — Adversarial review of notes/57 (round-5 cheap analyses) (2026-12-01)

Scope: notes/57, `analysis/r5/` (incl. `PRESPEC_task1.md`), `paper/icml/figures/fig_comparisons_vs_d.pdf` and its script.
No edits to paper/notes/figures, no runs, nobody contacted.

Independent recomputation: `analysis/r5_review/recompute.py` reads the per-run JSONs directly. It does not import
`analysis/r5` or `logs.py`, and it reads 5,970 runs from v5_heldout_knownS, v5_K6_baselines, v5_K7_residual_knownS,
v5_heldout_knownS_baselines, v5_bopeprobs_B/C and v5_truss_conf. `boot_rmst.py` computes the bootstrap CIs and the
restricted mean first-hit budget. Outputs are in `analysis/r5_review/out/` (`recompute.txt`, `boot_rmst.txt`, `hits_eps2.csv`,
`task3_cells_{SD,PM}.csv`). The "method mismatch" lines in `recompute.txt` are a bug in my checker (it compared
against a dict) and should be ignored. The only real log anomaly is the `oracle` arm in v5_bopeprobs_B, which logs N_O = N_D = 0;
no analysis uses it.

Verdict: **the numbers reproduce.** The main problems are three:
- The word "flat" for PM-PBO-SD. It comes from the 10-comparison checkpoint grid and the choice ε = 2.
- An irreproducible stratified correlation in task 3, which also reverses that task's within-family conclusion.
- A LaTeX column-spec error.

---

## 1. Comparisons to reach regret ≤ ε vs d

**OK — every number in the notes/57 table reproduces exactly.** This covers all methods, ε = 1/2/3 and every d. It also
covers the not-told d = 50 counts (PM-PBO 1/8/18 and SD 0/5/15 of 50), BOPE's ≤ 2/50, and `data_fig_comparisons_vs_d.csv`.
My KM median is written from scratch: the product-limit estimate over distinct event times, taking the smallest t with S ≤ 0.5.

**OK — the counting is consistent across methods.** At every checkpoint of every run used, `n_human = N_O + N_D`:
- PM-PBO counts its outcome comparisons (about 15–17 per run).
- BtR counts its 20 outcome comparisons.
- BOPE counts 100 outcome comparisons.
- PBO and SD count design comparisons only.

Simulations are excluded everywhere. This is the quantity in Cor. 3.4 (N_O + N_D). Every log has checkpoints at
exactly 10, 20, …, 100, and n = 100 equals `final`. The RE35-native rescoring (+0.0943 s) is applied correctly. Adding
the further ≥ 0.074 s from the App. table changes no native hit count or median.

**OK — "≈10-s regret of argmax g∘h".** `refs.bope_floor` is 9.97–10.63 s in all 20 cells.

**CONFIRMED-ERROR — "the simulator methods need a flat number of comparisons from native d to d = 50" / "d-free".**
This holds for PM-PBO but not for PM-PBO-SD. SD's KM median moves only 30 → 40, but that is one checkpoint step. A
summary that does not depend on the grid shows a clear rise. Here "mean first-hit" means censored runs counted as 100;
the restricted mean is in brackets with a bootstrap CI, resampling within problem.

| ε = 2 | native | 10 | 20 | 50 | paired (50 − native) |
|---|---|---|---|---|---|
| PM-PBO-SD mean first-hit | 28.2 [26.0, 30.4] | 35.4 | 41.4 | 44.0 [41.6, 46.4] | **+15.8 ± 1.9** |
| PM-PBO mean first-hit | 39.6 | 43.2 | 39.8 | 43.8 | +4.2 ± 2.3 |
| PBO told 𝒥 | 33.8 | 53.8 | 79.2 | 99.8 | — |
| SD median regret at n = 40 | 0.41 | 0.68 | 1.26 | 1.68 | |
| SD fraction ≤ 2 at n = 30 | 0.68 | 0.48 | 0.20 | 0.10 | |

At ε = 1, SD's KM median doubles (30 → 60) and the number of runs reaching it falls from 47 to 41. At ε = 0.5 it goes
40 → 90 (45 → 27 runs). PM-PBO is flatter, but at ε = 0.5 it too goes 50 → 70 (47 → 34 runs).

PM-PBO's flat 40 is mostly its schedule. Its first-hit times pile up at 40 at every d, because comparisons 1–15 are
outcome comparisons and it recommends the g∘h maximiser until they end. Notes/57 caveat 2 already says this.

The robust result is the contrast with PBO, which holds at every ε from 0.5 to 5. Even then, PBO told 𝒥 reaches the target in at most 22 of 50
runs at d = 50, while the two simulator arms reach it in at least 27.

**CONCERN — target choice.** ε ∈ {1, 2, 3} was the referee's suggestion (notes/55 l.201), which is good. But of the
three, ε = 2 is the one where SD looks flattest (ε = 1 gives 30 → 60, ε = 3 gives 20 → 40, ε = 2 gives 30 → 40). The
caption's "targets 1 and 3 give the same picture" is **not literally true** for PM-PBO-SD.

**CONCERN — the pre-specification disclosure is incomplete.** PRESPEC says the author had seen only the d = 50
final means. In fact, checkpoint-level regrets on the held-out sweep had already been computed and read:
- `cell_regret.csv` at 20/40/60/100 comparisons for every cell (notes/30 l.87);
- the pooled d = 50 anytime numbers (notes/31 l.161);
- the RE61 early deficit at 20 comparisons at every d (notes/31 l.230).

The file times (PRESPEC 01:13:39, before extract 01:13:50 and task1 01:15:07) fit the claim that no *hitting time* had
been computed. They are not evidence about what had been seen.

**CONCERN — "simulations rise with d, as the theory says they should … partly by design".** The rise is *entirely* set
by the schedule. At n = 10, N_S is already 2(d+1) + 5; between n = 10 and n = 100 every d adds about 42–49 more. The
counts are 55/65/86/151 against initial designs of 13/22/42/102. Nothing adapts to d, so this says nothing about the
theory's N_S ∝ d² (linear-kernel) requirement.

**CONCERN — arms not in the figure.** The proxy-plus-residual hybrid told 𝒥 (v5_K7_residual_knownS) also has a
simulator and the hint. Its KM median is flat (20–30), but the share of runs that reach ε = 2 falls from 48 to 30 of 50.
BtR, also told 𝒥 and with a simulator, falls from 47 to 35, and its mean first-hit rises from 47 to 61. So "with the
hint" is not enough to be flat. The claim must name PM-PBO and PM-PBO-SD.

**OK — the scope caveats in notes/57 (lifted construction, 𝒥 exact, descriptive, not a test of the rate) are
correct.** The finding sentence contradicts them, though: "This is the d-free human effort that Cor. 3.4 predicts …
seen at experimental budgets" is a claim the caveats then withdraw.

Not independently recomputed: the "settled" times, and the suite_lift secondary. The suite_lift counts printed by
`task1_extras.txt` match the note, except that "every arm" includes BOPE, which is 0/20 at every d.

**Corrected finding sentence (notes/57 §1):**
> With the hint, PM-PBO's KM median to reach regret ≤ 2 is 40 comparisons at every d and PM-PBO-SD's is 30, 30, 40, 40;
> all 50 runs of each reach it at d = 50. PBO told 𝒥 needs 30, 50, 80 and >100 comparisons, and 1 of 50 runs reaches it
> at d = 50. At the 10-comparison checkpoint resolution PM-PBO-SD looks flat, but its mean first-hit budget rises from 28
> to 44 (paired +15.8 ± 1.9 per run) and its median at ε = 1 doubles (30 → 60). PM-PBO's mean rises from 40 to 44
> (+4.2 ± 2.3). On lifted problems, where A7 holds by construction, the simulator methods' human effort grows far less
> with d than PBO's. This is consistent with Cor. 3.4 but does not show that the effort is independent of d.

**Corrected simulations sentence:**
> Simulations rise with d only because the schedule fixes them: 2(d+1) initial simulations, then about one per two
> design comparisons (42–49 more by 100 comparisons at every d). This is not evidence about the theory's simulation
> requirement.

**Corrected PRESPEC disclosure (for the note and the appendix):**
> The targets ε ∈ {1, 2, 3} are the referee's. ε = 2 was fixed for the figure before any hitting time was computed. The
> author had already seen the d = 50 final means and per-cell mean regrets at 20/40/60 comparisons (notes/30–31). Of
> the three targets, ε = 2 gives PM-PBO-SD the flattest median.

## 2. Figure `fig_comparisons_vs_d.pdf`

**OK:**
- The data are correct (they match my recomputation).
- The PDF is 3.25 in wide. Its smallest text is 7.0 pt (ticks and legend); labels and titles are 8 pt.
- The y-axis of (a) starts at 0. Censoring is shown: open markers in a ">100" band in (a), and the fraction reached in (b).
- The native x position (4.5) is labelled "native (3–7)".

**CONCERN:**
- (a) has no uncertainty. The bootstrap 95% CI of SD's median at d = 10 is [30, 40], so the 30-vs-40 differences on
  which "flat" rests are within resampling noise *and* within one grid step.
- The line from PBO's finite point into the ">100" band has an arbitrary slope. This is acceptable because the markers are open.

Optional fix (not required): print the mean first-hit budget in the caption, or add a third row with the restricted mean.

**CONFIRMED-ERROR — the proposed caption's lead sentence is not literally true.** "With the hint, the human comparisons
needed … do not grow with d" fails in two ways:
- SD's median goes 30 → 40.
- BtR, told 𝒥, falls to 70% of runs.

There are three further problems:
- "PM-PBO-SD: \oursSD." is circular.
- The caption never says that simulations are not counted.
- "targets 1 and 3 give the same picture" is false for SD.

**Corrected caption:**
> **PM-PBO and PM-PBO-SD reached regret ≤ 2 noise scales after a median of 30–40 human comparisons at every d from
> native to 50; PBO told 𝒥 needed 30, 50, 80 and more than 100.** Exploratory, post hoc analysis on the five held-out
> *lifted* problems. In these problems 𝒥 is exact and g∘h has 2–3 effective directions by construction. 50 runs per
> point (5 problems × 10 seeds); native d = 3–7. Human comparisons = outcome + design comparisons. Simulations are not
> counted: the two simulator methods used 2(d+1) initial simulations plus about 50 more.
> (a) Kaplan–Meier median of the first checkpoint (every 10 comparisons) with regret ≤ 2, censored at 100. Open markers:
> the median is not reached by 100. At this resolution the medians hide a smaller rise for PM-PBO-SD: its mean first-hit
> budget goes from 28 to 44 between native d and d = 50 (PM-PBO: 40 to 44).
> (b) Fraction of runs that reach the target within 100 comparisons (95% Wilson intervals). BtR, also told 𝒥 and also
> using the simulator, falls to 70% at d = 50.
> PM-PBO-SD: PM-PBO without outcome comparisons. PBO: preference-only BO with the same model class. At targets 1 and 3
> PBO falls behind in the same way, but PM-PBO-SD's median also rises (30 → 60 and 20 → 40; App.~…).

## 3. PM-PBO-SD rows for Tables 3–4

**OK — arm identity.** `sim_design_composite_v3_knownS` has N_O = 0 in every held-out run and N_D = 100. It is the same
arm as the existing "w/o O" column of `app_table_heldout.tex` (0.50/0.39/0.38/1.35/0.62) and the "\oursSD keeps 4.68 of
the 4.70" in §5.

**OK — pairing and every number reproduce to the printed digit.** This includes:
- all per-problem means and the D_SD ± SE values;
- pooled D_SD = +4.68 ± 0.16 (10/10 seeds positive);
- 50/50 positive pairs, with the smallest pair +1.49;
- the problem-level 4.68 ± 1.54;
- exact Wilcoxon p = 1/1024;
- BtR − SD = +0.80 ± 0.16 and RE42 +2.01 ± 0.57;
- SD − Ours = +0.02 ± 0.08;
- the factorial rows 4.37 / 0.65 / 3.72 ± 0.28 and 1.54 ± 0.28 / 4.68 ± 0.16.

**CONFIRMED-ERROR — the LaTeX column spec.** The proposed Table 3 has 8 columns (Problem, Ours, SD, PBO, BtR, BOPE, D,
D_SD), but `@{}lcccccc@{}` has 7. Corrected: change the column spec to `@{}lccccccc@{}`. At 3.2 pt tabcolsep, also
check that the table still fits the column width.

**CONCERN — "The outcome stage helps a little without the hint and does nothing with it."** The difference is 0.54 ±
0.32, with 6 of 10 seeds positive. Corrected:
> Not told 𝒥, PM-PBO-SD is 0.54 ± 0.32 behind PM-PBO (6/10 seeds). Told 𝒥, they are level (+0.02 ± 0.08).

## 4. Hint value vs outcome-model error

**OK — reproduced:**
- the group medians (SD: +1.15/0.015/1.78; +0.07/0.009/2.47; −0.34/0.164/5.20; −0.33/0.146/3.77);
- all-cell ρ = −0.59/−0.61 (SD, 40 cells) and −0.42/−0.67 (PM-PBO, 34 cells);
- within-lifted ρ = −0.48;
- ρ(d, value) = 0.94 and ρ(d, rmse_h) = −0.37;
- truss ρ = +0.79 for SD and −0.79 for PM-PBO in the first study, and −0.49 (p = 0.33) in the confirmatory study.

The stated limits are correct: the Remark NH quantity is not logged, rmse_h is a proxy, the result is a between-family
contrast, and the TRUSS72 collapse should not be used as an effect size.

**CONFIRMED-ERROR — "Stratified within d level, ρ = −0.09 (rmse_h) and +0.33 (rmse_gh)".** The code that wrote
`task3_confound.txt` is not saved in `analysis/r5`, and the numbers do not follow from the note's own
`task3_cells.csv`. From that file (SD, lifted, 4 levels × 5 cells), the within-level Spearman values for rmse_h are
−0.4, −0.3, −0.7 and −0.9. Every summary of them is clearly negative for rmse_h:
- mean −0.57;
- pooled within-level ranks −0.58;
- partial Spearman given level −0.46;
- seed-level within level −0.24.

For rmse_gh the mean is 0.00. PM-PBO gives −0.45 for rmse_h. So the sentence "Within a family, ĥ error does not predict
the value of the hint" is **wrong for the lifted family**. Within each d level there is a weak negative association,
in the direction of the floor. Each level has only 5 cells, and rmse_h is a proxy, so this is still not evidence for
the mechanism.

**CONCERN — smaller points:**
- "rmse_h 0.13–0.26 on the trusses" is the confirmatory group only. For SD the trusses span 0.13–0.46 and the lifted
  cells 0.005–0.065; the "0.10" is PM-PBO's lifted maximum.
- "40 cells" includes RE33, which the note calls a sensitivity check. Excluding RE33 gives ρ = −0.59/−0.59.
- The truss-1 and truss-conf groups share cells (e.g. TRUSS25 λ 0.891, TRUSS72 λ 0.747), so they are not independent.

**Corrected recommended paper sentence:**
> Post hoc, the outcome model's error was about 10× larger on the trusses than on the lifted problems, where the hint
> helped. Within the lifted problems, cells with larger error at the same d gained somewhat less from the hint (5 cells
> per d). Within the trusses there was no consistent relation. These proxies do not measure the quantity in
> Remark NH, so we do not treat this as evidence for the floor.
