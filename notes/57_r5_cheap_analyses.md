# 57 — Round-5 cheap analyses of existing results (referee notes/55, top-3 change #2) (2026-12-01)

**Everything in this note is EXPLORATORY: none of it was pre-registered.** No new runs, no paper-text edits, nobody
contacted. All numbers come from the per-run JSON logs, read directly (not summarize_v2.py / compact_tables.py /
cost_table.py). Login node only (about 1 CPU-minute in total).

Scripts and outputs: `analysis/r5/`
- `extract.py` reads 5,410 run JSONs (v5_heldout_knownS, v5_K6_baselines, v5_bopeprobs_B/C, v5_truss_conf,
  suite_lift) into `out/checkpoints.csv` and `out/finals.csv`. 0 were unreadable.
- `PRESPEC_task1.md` fixes the targets and summaries for task 1. **It was written before any checkpoint curve or
  hitting time was computed.** I had already seen the d = 50 final means in the paper.
- `task1_effort_to_eps.py`, `task1_extras.py`, `task2_sd_tables.py`, `task3_hint_vs_hmodel.py`, with outputs in `out/`.
- Figure: `paper/icml/figures/fig_comparisons_vs_d.pdf` (and `.png`). Its script is
  `paper/icml/figures/scripts/fig_comparisons_vs_d.py` and its data `scripts/data_fig_comparisons_vs_d.csv`. The
  script uses the paper's own JSON reader (`logs.py`) and style (`style.py`). Its numbers match the separate reader
  in `analysis/r5` exactly.

Conventions: regret is in noise scales (regret / noise_scale_s). The RE35-native rescoring (+0.0943 s, as in Fig. 2)
is applied. Held-out = RE34, RE35, RE41, RE42, RE61 with seeds 0–9. RE33 is excluded because its d = 50 cell failed.

Arm names:
- PM-PBO = `ours_v3_knownS`; not told = `ours_v3`.
- **PM-PBO-SD = `sim_design_composite_v3_knownS`**; not told = `sim_design_composite_v3`. This arm logs N_O = 0
  everywhere. It is the arm the paper and notes/44 already call PM-PBO-SD.
- PBO told 𝒥 = `pbo_v3_knownS`; PBO not told = `pbo_v3`.
- BtR = `bope_then_refine_knownS` (in v5_K6_baselines). BOPE = `bope`.

---

## 1. Comparisons needed to reach a target regret vs d (the quantity Cor. 3.4 bounds)

**Pre-specification** (in full in `analysis/r5/PRESPEC_task1.md`):
- **Targets.** ε ∈ {1, 2, 3} noise scales, with ε = 2 for the figure. Why these values:
  - 1 s is a gap the simulated engineer orders correctly 73% of the time (σ(1)), so it is about one comparison's
    resolution.
  - 3 s is 30% of the 10-s cost of ignoring a.
  - All three are far below the ≈10-s regret of argmax g∘h, so a run can reach them only by learning a.
- **Per run.** T_ε is the first checkpoint (10, 20, …, 100 human comparisons) whose recommendation has regret ≤ ε.
  It is censored at 100. A sensitivity version uses the "settled" time instead: the first checkpoint after which the
  regret stays ≤ ε.
- **Summaries.** For each method and d level (5 problems × 10 seeds = 50 runs), report the fraction that reach ε by
  100 (Wilson 95% CI) and the Kaplan–Meier median of T_ε.

**Finding.** With the hint, the simulator methods need a flat number of comparisons from native d to d = 50. The KM
median to reach regret ≤ 2 is 30–40 for both PM-PBO and PM-PBO-SD, and all 50 runs of each reach it at d = 50.
Preference-only BO told 𝒥 needs 30 → 50 → 80 → >100 comparisons, and 1 of 50 runs reaches it at d = 50. This is the
d-free human effort that Cor. 3.4 predicts under A7, seen at experimental budgets. Without the hint the flatness
disappears: not-told PM-PBO and PM-PBO-SD reach regret ≤ 2 in only 8 of 50 and 5 of 50 runs at d = 50. That is also
what the theory says, since the corollary needs A7.

Runs reaching ε by 100 comparisons (of 50) / KM median of T_ε (">100" = KM median not reached):

| method | ε | native | d=10 | d=20 | d=50 |
|---|---|---|---|---|---|
| PM-PBO (told) | 1 | 50 / 40 | 48 / 50 | 45 / 50 | 38 / 50 |
| PM-PBO-SD (told) | 1 | 47 / 30 | 47 / 40 | 37 / 50 | 41 / 60 |
| BtR (told) | 1 | 46 / 50 | 37 / 50 | 25 / 100 | 29 / 50 |
| PBO told 𝒥 | 1 | 50 / 40 | 39 / 60 | 16 / >100 | 0 / >100 |
| PBO not told | 1 | 49 / 40 | 37 / 60 | 8 / >100 | 0 / >100 |
| PM-PBO (told) | 2 | 50 / 40 | 49 / 40 | 50 / 40 | 50 / 40 |
| PM-PBO-SD (told) | 2 | 50 / 30 | 50 / 30 | 48 / 40 | 50 / 40 |
| BtR (told) | 2 | 47 / 40 | 47 / 50 | 45 / 40 | 35 / 50 |
| PBO told 𝒥 | 2 | 50 / 30 | 47 / 50 | 36 / 80 | 1 / >100 |
| PBO not told | 2 | 50 / 40 | 48 / 50 | 28 / 100 | 0 / >100 |
| PM-PBO (told) | 3 | 50 / 40 | 50 / 40 | 50 / 40 | 50 / 40 |
| PM-PBO-SD (told) | 3 | 50 / 20 | 50 / 30 | 49 / 30 | 50 / 40 |
| BtR (told) | 3 | 48 / 40 | 49 / 40 | 49 / 40 | 42 / 40 |
| PBO told 𝒥 | 3 | 50 / 30 | 48 / 40 | 40 / 60 | 4 / >100 |
| PBO not told | 3 | 50 / 30 | 49 / 40 | 37 / 70 | 2 / >100 |

Further results:
- **BOPE.** It reaches ε ≤ 3 in at most 2 of 50 runs at any d, which is its 10-s floor.
- **Not-told simulator arms at d = 50.** For ε = 1/2/3, PM-PBO reaches the target in 1/8/18 of 50 runs and
  PM-PBO-SD in 0/5/15.
- **Settled times.** They change no conclusion. The largest shift is PM-PBO-SD at ε = 1, d = 50: 60 → 70.
- **Per-problem results** are in `out/task1_per_problem.csv`.
- **Simulations rise with d, as the theory says they should.** Mean simulations per run for PM-PBO-SD are
  55 / 65 / 86 / 151 at native / 10 / 20 / 50. The cap is 2(d+1)+50, so this rise is partly by design.
- **suite_lift** (secondary; v2 arms, all not told 𝒥; RE37 was the development problem, plus RE41; d ≤ 20). At ε = 2,
  every arm falls from 18–20 of 20 runs reaching it at native d to 8–9 of 20 at d = 20, and none reaches a KM median
  by 100. This agrees with the not-told held-out arms: without the hint, no arm is flat in d.

Caveats for the writer:
1. **Checkpoint resolution is 10 comparisons**, so medians are coarse (30 vs 40 is one checkpoint).
2. **PM-PBO's flat "40" partly reflects its staged schedule.** Its outcome comparisons come first, and it is not
   anytime (§5.3).
3. **The flatness holds on the lifted construction.** There g∘h has 2–3 effective directions and 𝒥 is exactly right
   by construction. This is the same scope limit as Table 3; it is not evidence about natural problems.
4. **The x-axis "native" is d = 3–7**, which depends on the problem.
5. **This is descriptive.** It is not a test of the corollary's rate: the corollary is asymptotic, and nothing here
   estimates an exponent.

**Proposed caption** (fig_comparisons_vs_d.pdf, column width; the figure is built at 3.25 in, so include it at
`\columnwidth`):

> **With the hint, the human comparisons needed to reach a fixed regret do not grow with d; without a simulator they
> do.** Comparisons needed to reach regret ≤ 2 noise scales on the five held-out lifted problems (50 runs per point:
> 5 problems × 10 seeds; native d = 3–7). (a) Kaplan–Meier median of the first checkpoint (every 10 comparisons) with
> regret ≤ 2, censored at 100. Open markers mean the median is not reached within 100. (b) Fraction of runs that
> reach the target within 100 comparisons (95% Wilson intervals). PM-PBO-SD: \oursSD. PBO: preference-only BO with
> the same model class. Post hoc, not pre-registered. The target was fixed before the curves were computed, and
> targets 1 and 3 give the same picture (App.~…).

---

## 2. PM-PBO-SD numbers for Tables 3–4 (d = 50, 100 comparisons, seeds 0–9)

**Validation first.** Every existing entry of Table 3 (Ours, PBO, BtR, BOPE, D per problem and pooled) and Table 4
(5.91 / 5.33 / 3.83 / 0.63; 0.59 ± 0.17; 3.20 ± 0.15; 2.08 ± 0.19; 4.70 ± 0.15) was reproduced to the printed digit
by `task2_sd_tables.py`.

**How the numbers are paired.** As in the paper, pairs are matched by seed within a problem. The pooled ± is the SE
over the 10 seeds of the per-seed mean over the 5 problems. It is printed at 2 decimals; the existing rows show that
the Ours column agrees to that precision.

| Problem | Ours | **SD** | PBO | BtR | BOPE | D (PBO−Ours) | **D_SD (PBO−SD)** | SD−Ours |
|---|---|---|---|---|---|---|---|---|
| RE34 | 0.61 | **0.50** | 6.37 | 1.36 | 14.5 | +5.75±0.42 | **+5.87±0.41** | −0.12±0.13 |
| RE35 | 0.41 | **0.39** | 4.57 | 0.54 | 9.8 | +4.16±0.36 | **+4.17±0.45** | −0.02±0.16 |
| RE41 | 0.30 | **0.38** | 5.43 | 1.22 | 15.0 | +5.13±0.16 | **+5.04±0.28** | +0.09±0.18 |
| RE42 | 1.38 | **1.35** | 6.89 | 3.37 | 36.7 | +5.51±0.33 | **+5.53±0.29** | −0.02±0.08 |
| RE61 | 0.44 | **0.62** | 3.40 | 0.76 | 17.2 | +2.95±0.26 | **+2.77±0.26** | +0.18±0.15 |
| Pooled | 0.63 | **0.65** | 5.33 | 1.45 | 18.7 | +4.70±0.15 | **+4.68±0.16** | +0.02±0.08 |

Statistics for D_SD:
- It is positive in 10 of 10 seed means (exact one-sided Wilcoxon p = 0.001) and in 50 of 50 problem–seed pairs. The
  smallest pair is +1.49.
- At the problem level (n = 5) it is 4.68 ± 1.54 (95% t-interval).
- BtR − SD = +0.80 ± 0.16 pooled, and +2.01 ± 0.57 on RE42.
- SD at d = 50 uses about 151 simulations, 0 outcome comparisons and 100 design comparisons per run.

**Table 3, LaTeX-ready.** SD is a column here, because Table 3's rows are problems. Replace the tabular body with
this, and change the column spec to `@{}lcccccc@{}`:

```latex
Problem & Ours & \oursSD & PBO & BtR & BOPE & $D$ & $D_{\rm SD}$ \\
\midrule
RE34 & 0.61 & 0.50 & 6.37 & 1.36 & 14.5 & $+5.75\pm0.42$ & $+5.87\pm0.41$ \\
RE35 & 0.41 & 0.39 & 4.57 & 0.54 & 9.8 & $+4.16\pm0.36$ & $+4.17\pm0.45$ \\
RE41 & 0.30 & 0.38 & 5.43 & 1.22 & 15.0 & $+5.13\pm0.16$ & $+5.04\pm0.28$ \\
RE42 & 1.38 & 1.35 & 6.89 & 3.37 & 36.7 & $+5.51\pm0.33$ & $+5.53\pm0.29$ \\
RE61 & 0.44 & 0.62 & 3.40 & 0.76 & 17.2 & $+2.95\pm0.26$ & $+2.77\pm0.26$ \\
\midrule
Pooled & 0.63 & 0.65 & 5.33 & 1.45 & 18.7 & $+4.70\pm0.15$ & $+4.68\pm0.16$ \\
```

Caption addition: "$D_{\rm SD}$ = PBO minus \oursSD\ (not pre-registered)". If SD becomes the headline (notes/55
change 1), swap the Ours/SD columns and mark $D$ as the pre-registered one.

**Table 4 (tab:factorial), LaTeX-ready rows.** Insert them after the `Ours` row and after the existing
`value of the simulator` row respectively. Pooled at d = 50:

```latex
\oursSD\ (no outcome comp.) & 4.37 & 0.65 & $3.72\pm0.28$ \\
value of the simulator (\oursSD) & $1.54\pm0.28$ & $4.68\pm0.16$ & \\
```

Supporting numbers for the factorial:
- The value of 𝒥 for SD is positive in 10 of 10 seeds.
- The value of the simulator for SD is positive in 10 of 10 seeds in both columns.
- Not told 𝒥, SD is behind PM-PBO by 0.54 ± 0.32 (4.37 vs 3.83). The outcome stage helps a little without the hint
  and does nothing with it.
- So for SD the interaction is larger than for Ours. The value of 𝒥 is 3.72 vs 0.59 for PBO, and the value of the
  simulator is 1.54 not told vs 4.68 told.

---

## 3. Exploratory: value of the hint vs outcome-model error

**What is logged.** Every v3 run logs diagnostics at each checkpoint, including the n = 100 checkpoint, on its final
model:
- `rmse_h`: the RMSE of the outcome-GP mean ĥ against the true h, on 512 Sobol designs, in normalized outcome units.
- `rmse_gh`: the centred RMSE of the learned g′∘ĥ component against g∘h, in noise scales. This includes error in
  learning the trade-off.
- `sd_U`: used to form rel_gh = rmse_gh / sd_U.
- Lifted runs only: `rmse_h_spread` / `sd_h_spread` / `sd_h_uniform`.

**The quantity in Remark NH:rem:hintfloor is NOT logged.** That quantity is inf over g′ of the oscillation of
U − g′∘ĥ over designs with x_𝒥 fixed. The logged measures are proxies. `rmse_h` is used as the primary proxy because
it is pure outcome-model error, which is what the referee asked about. It is not restricted to variation off 𝒥, and
it does not remove the part that factors through ĥ.

**Method.**
- Value of the hint per seed = regret(not told) − regret(told) at 100 comparisons, paired by seed within a family:
  PM-PBO pairs ours_v3 with ours_v3_knownS, and PM-PBO-SD pairs the two sim_design_composite_v3 arms.
- The error measure is taken from the told run.
- Cells: 20 lifted held-out cells; 4 BOPE problems with a bump (notes/36); 7 first-study truss cells (notes/36); and
  6 truss-confirmatory cells (notes/49, SD family only). RE33's 3 lifted cells were used as a sensitivity check.

**Results** (`out/task3_summary.txt`, `out/task3_cells.csv`):

| group (SD family) | cells | median value of 𝒥 | median rmse_h (told) | median rmse_gh (told) |
|---|---|---|---|---|
| lifted held-out | 20 | +1.15 | 0.015 | 1.78 |
| BOPE problems | 4 | +0.07 | 0.009 | 2.47 |
| truss, first study | 7 | −0.34 | 0.164 | 5.20 |
| truss, confirmatory | 6 | −0.33 | 0.146 | 3.77 |

- **Across all cells there is a negative rank correlation** between the value of 𝒥 and the outcome-model error:
  - SD, 40 cells: ρ = −0.59 for rmse_h and −0.61 for rmse_gh.
  - PM-PBO, 34 cells: ρ = −0.42 and −0.67.

  The outcome model is about 10× worse on the trusses (rmse_h 0.13–0.26) than on the lifted and BOPE cells
  (0.002–0.10), and the hint does not help there.
- **That correlation is a between-family contrast, not a dose–response.**
  - Within the lifted cells, ρ(rmse_h, value of 𝒥) = −0.48 (SD). This is entirely confounded with d: the value of 𝒥
    rises with d (ρ = 0.94), while the absolute rmse_h falls with d (ρ = −0.37). The relative error
    rmse_h / sd_h_uniform rises from 0.086 to 0.136. Stratified within d level, ρ = −0.09 (rmse_h) and +0.33
    (rmse_gh).
  - Within the truss groups the sign flips between families. On the first study it is +0.79 for SD and −0.79 for
    PM-PBO (n = 7). On the confirmatory study it is −0.49 for SD (n = 6, p = 0.33).
  - At seed level within cells, the mean Spearman is about 0, from −0.11 to +0.21 by group.
- **Reading.** The logged data are consistent with "the hint fails where the outcome model is poor", but only at the
  level of problem family (synthetic lifts vs trusses). That contrast is confounded with everything else that differs
  between the families: natural vs synthetic structure, d up to 120, the number of outcomes, and g∘h's effective
  dimension. Within a family, ĥ error does not predict the value of the hint. This does not establish the
  hint-floor mechanism. Measuring it would need the oscillation off 𝒥, which requires re-evaluating h on designs
  that share x_𝒥, i.e. new computation; it was not done here.
- **Do not use the PM-PBO first-truss numbers as an effect size.** They include the TRUSS72 collapse (Δ down to
  −572), which is the outcome-stage failure already reported.

Recommended paper use, if any: one sentence in the limitations or in Remark NH:rem:hintfloor's discussion. For
example: "Post hoc, the outcome model's error was about 10× larger on the trusses than on the lifted problems, where
the hint helped; within each family it did not predict the hint's value, so we do not treat this as evidence for the
floor."

---

## Revision after review (notes/59) — 2026-12-01

The sections above are kept as first written. **Where they conflict with this section, this section supersedes
them.** The reviewer reproduced all of notes/57's numbers independently. The corrections below are about wording,
the choice of summaries and target, one coding bug, and one LaTeX spec.

### R0. Pre-specification disclosure (replaces the "what I had seen" line in §1 and PRESPEC)

- The targets ε ∈ {1, 2, 3} are the referee's (notes/55).
- ε = 2 was fixed for the figure before any hitting time was computed.
- I had already seen the d = 50 final means, and the per-cell mean regrets at 20/40/60 comparisons (notes/30 l.87,
  notes/31 l.161, l.230). So the pre-specification protects only against choices driven by hitting times, not
  against choices driven by the curves.
- Of the three targets, ε = 2 gives PM-PBO-SD the flattest median. The revised figure therefore shows ε = 1 and
  ε = 3 as well, in an appendix figure.

### R1. Task 1, restated (supersedes the "Finding" paragraph and the caption of §1)

**"Flat" and "d-free" are withdrawn for PM-PBO-SD.** All budgets sit on a 10-comparison checkpoint grid, so a
median step from 30 to 40 is one grid step and can hide a real rise. Below, the KM median is given with a bootstrap
95% CI (seeds resampled within problem). The mean is the mean first-hit budget with censored runs counted as 100;
for this design that is the restricted mean. "Paired" is the change from native d to d = 50, paired by
(problem, seed), as mean ± SE over 50 pairs.

Script: `analysis/r5/task1_revision.py`. Outputs: `out/task1_revision.txt` and `out/task1_revision_summary.csv`.

| ε | method | KM median nat / 10 / 20 / 50 | mean nat → 50 | paired 50 − nat | reached at 50 |
|---|---|---|---|---|---|
| 1 | PM-PBO | 40 / 50 / 50 / 50 [50, 60] | 46.0 → 63.6 | +17.6 ± 3.7 | 38/50 |
| 1 | PM-PBO-SD | 30 / 40 / 50 / 60 [50, 60] | 37.2 → 63.6 | +26.4 ± 4.4 | 41/50 |
| 1 | BtR | 50 / 50 / 100 / 50 | 52.6 → 69.6 | +17.0 ± 4.9 | 29/50 |
| 1 | Proxy + residual (told) | 30 / 30 / 30 / 40 | 31.6 → 57.2 | +25.6 ± 6.4 | 29/50 |
| 1 | PBO told 𝒥 | 40 / 60 / >100 / >100 | 39.6 → 100 | +60.4 ± 1.6 | 0/50 |
| 2 | PM-PBO | 40 / 40 / 40 / 40 [40, 50] | 39.6 → 43.8 | **+4.2 ± 2.3** | 50/50 |
| 2 | PM-PBO-SD | 30 / 30 / 40 / 40 [40, 40] | 28.2 → 44.0 | **+15.8 ± 1.9** | 50/50 |
| 2 | BtR | 40 / 50 / 40 / 50 | 46.6 → 60.8 | +14.2 ± 4.7 | 35/50 |
| 2 | Proxy + residual (told) | 20 / 30 / 30 / 30 | 25.8 → 53.8 | +28.0 ± 6.3 | 30/50 (48 at native) |
| 2 | PBO told 𝒥 | 30 / 50 / 80 / >100 | 33.8 → 99.8 | +66.0 ± 1.2 | 1/50 |
| 2 | PBO not told | 40 / 50 / 100 / >100 | 37.0 → 100 | +63.0 ± 1.9 | 0/50 |
| 3 | PM-PBO | 40 / 40 / 40 / 40 | 36.4 → 36.8 | +0.4 ± 2.4 | 50/50 |
| 3 | PM-PBO-SD | 20 / 30 / 30 / 40 | 23.2 → 36.4 | +13.2 ± 1.9 | 50/50 |
| 3 | BtR | 40 / 40 / 40 / 40 | 43.8 → 50.2 | +6.4 ± 4.0 | 42/50 |
| 3 | Proxy + residual (told) | 20 / 20 / 20 / 20 | 24.4 → 50.8 | +26.4 ± 6.6 | 30/50 |
| 3 | PBO told 𝒥 | 30 / 40 / 60 / >100 | 31.0 → 98.4 | +67.4 ± 1.6 | 4/50 |

"Proxy + residual (told)" is `residual_two_phase_lin_knownS`, with a guessed linear g (v5_K7_residual_knownS).

**Corrected finding** (adopted from notes/59, extended to all three ε):

> With the hint, PM-PBO's KM median to reach regret ≤ 2 is 40 comparisons at every d, and PM-PBO-SD's is
> 30, 30, 40, 40. All 50 runs of each reach it at d = 50. PBO told 𝒥 needs 30, 50, 80 and >100, and 1 of 50 runs
> reaches it at d = 50.
>
> At the 10-comparison checkpoint resolution PM-PBO-SD looks flat, but it is not. Its mean first-hit budget rises
> from 28 to 44 (paired +15.8 ± 1.9 per run), and its median at ε = 1 doubles (30 → 60). PM-PBO's mean rises from
> 40 to 44 at ε = 2 (+4.2 ± 2.3) and from 46 to 64 at ε = 1 (+17.6 ± 3.7). PM-PBO's flat median of 40 at ε = 2–3
> mostly reflects its schedule: it asks outcome comparisons first.
>
> Other told-𝒥 simulator arms are not flat either. The share of BtR runs reaching ε = 2 falls to 35/50, and the
> proxy + residual arm falls from 48 to 30 of 50.
>
> So "with the hint" alone does not give flat effort. The robust result is the contrast with PBO, whose effort grows
> far more with d at every ε (paired +60 to +67 against +0 to +26 for the simulator arms told 𝒥). On lifted problems,
> where A7 holds by construction, this is consistent with Cor. 3.4. It does not show that human effort is
> independent of d, and it is not a test of the corollary's rate.

**Simulations vs d (replaces the "Simulations rise with d, as the theory says…" bullet).** Simulations rise with d
only because the schedule fixes them: 2(d+1) initial simulations, then about one per two design comparisons (42–49
more by 100 comparisons at every d). Totals are 55/65/86/151 at native/10/20/50. **This is not evidence about the
theory's simulation requirement.** Also, "every arm" in the suite_lift bullet should read "every arm except BOPE
(0/20 at every d)".

### R2. Figure (regenerated)

The figure files are:
- **Main:** `paper/icml/figures/fig_comparisons_vs_d.pdf`, ε = 2, 3.25 × 4.61 in.
- **Appendix:** `fig_comparisons_vs_d_eps1.pdf` and `fig_comparisons_vs_d_eps3.pdf`, same layout.

Script: `figures/scripts/fig_comparisons_vs_d.py [eps …]`. Data: `scripts/data_fig_comparisons_vs_d.csv`, with all
three ε.

Changes:
- Panels: (a) KM median with bootstrap 95% CI bars; (b) mean first-hit budget ± 2 SE, which shows the rise the
  median hides; (c) fraction of runs reaching the target (Wilson 95%).
- Arms added: BtR and the told proxy + residual.
- Text is ≥ 7 pt at 3.25 in (ticks and legend 7 pt; labels and titles 8 pt).
- The numbers match `task1_revision_summary.csv`.

**Final caption** (notes/59's corrected caption, adapted to the three panels):

> **PM-PBO and PM-PBO-SD reached regret ≤ 2 noise scales after a median of 30–40 human comparisons at every d from
> native to 50; PBO told 𝒥 needed 30, 50, 80 and more than 100.** Exploratory, post hoc analysis on the five held-out
> *lifted* problems. In these problems 𝒥 is exact and g∘h has 2–3 effective directions by construction. 50 runs per
> point (5 problems × 10 seeds); native d = 3–7. Human comparisons = outcome + design comparisons. Simulations are not
> counted: the two simulator methods used 2(d+1) initial simulations plus about 50 more.
> (a) Kaplan–Meier median of the first checkpoint (every 10 comparisons) with regret ≤ 2, censored at 100, with
> bootstrap 95% intervals. Open markers: the median is not reached by 100.
> (b) Mean first-hit budget (censored runs counted as 100) ± 2 SE. At the checkpoint resolution the medians hide a
> smaller rise for PM-PBO-SD: its mean goes from 28 to 44 between native d and d = 50 (PM-PBO: 40 to 44).
> (c) Fraction of runs that reach the target within 100 comparisons (95% Wilson intervals). BOPE-then-refine and the
> proxy-plus-residual hybrid, both also told 𝒥 and both using the simulator, fall to 70% and 60% at d = 50.
> PM-PBO-SD: PM-PBO without outcome comparisons. PBO: preference-only BO with the same model class. At targets 1 and 3
> (App.~…) PBO falls behind in the same way, but PM-PBO-SD's median also rises (30 → 60 and 20 → 40).

### R3. Task 3 correction (supersedes the "Stratified within d level" bullet and the "Reading" of §3)

**The retracted numbers had a bug.** The stratified values ρ = −0.09 / +0.33 came from unsaved code that grouped
cells by the integer d. Native d differs by problem (3–7), so that split the native level into singletons.

The code is now saved as `analysis/r5/task3_within_level.py` (output in `out/task3_within_level.txt`). It
stratifies by lift level (native/10/20/50, 5 cells each) and reproduces notes/59:

- **PM-PBO-SD, rmse_h.** Within-level ρ by level: −0.40, −0.30, −0.70, −0.90.
  - Mean **−0.57**; pooled within-level ranks −0.58; partial Spearman given level −0.44 (notes/59: −0.46).
  - Seed-level within level: −0.24 (n = 200).
- **PM-PBO-SD, rmse_gh.** Mean 0.00.
- **PM-PBO, rmse_h.** Mean −0.45; seed-level −0.23.

**Corrected reading:**
- Across families: the outcome model's error was about 10× larger on the trusses than on the lifted problems, where
  the hint helped. For SD, rmse_h is 0.13–0.46 on the trusses against 0.005–0.065 on the lifted cells.
- Within the lifted problems: cells with larger ĥ error at the same lift level gained somewhat less from the hint.
  The within-level mean ρ is −0.57 for SD and −0.45 for PM-PBO, with only 5 cells per level.
- Within the trusses there was no consistent relation, and the sign differs between families and studies. The two
  truss groups share cells, so they are not independent.
- The 40-cell ρ includes RE33, which is a sensitivity check; without it ρ = −0.59 / −0.59.
- rmse_h is a proxy. It does not measure the quantity in Remark NH, so none of this is evidence for the floor.

**Corrected recommended paper sentence:**

> Post hoc, the outcome model's error was about 10× larger on the trusses than on the lifted problems, where the hint
> helped. Within the lifted problems, cells with larger error at the same d gained somewhat less from the hint (5 cells
> per d). Within the trusses there was no consistent relation. These proxies do not measure the quantity in
> Remark NH, so we do not treat this as evidence for the floor.

### R4. Table 3 LaTeX: column spec corrected

The proposed Table 3 has 8 columns, so the spec must be **`@{}lccccccc@{}`**, not `@{}lcccccc@{}` as written in §2.
At `\tabcolsep` 3.2 pt, check that the table still fits the column width. If it does not, drop the BOPE column to
the appendix, or reduce `\tabcolsep` to 2.4 pt as Table 4 does. The rows themselves are unchanged.

### R5. Table 4 wording qualified

Replace "the outcome stage helps a little without the hint and does nothing with it" with:

> Not told 𝒥, PM-PBO-SD is 0.54 ± 0.32 behind PM-PBO (6/10 seeds). Told 𝒥, they are level (+0.02 ± 0.08).
