# 30 — Held-out evaluation of `ours_v3_knownS`: independent analysis (2026-11-30)

Analyst: independent (did not develop the method). Pre-registration applied: notes/26 §0.5 + §9, notes/29 addendum,
notes/28 scope. Scripts, outputs and CSVs: `analysis_heldout/` (`a1_extract`, `a1b_optimum_check`, `a2_structure`,
`a3_analysis`, `a4_noregression_explore`, `a5_figures`; `.out` files hold every number quoted here). Figures:
`figures/H_1_regret_vs_d.png`, `figures/H_2_decomposition.png`. Regret is in multiples of s, measured at 100 comparisons,
seeds 0–9, mean ± SE unless stated. **Audit status: NOT YET AUDIT-GATED.** `audit/reports/v5/` had only a console line and an
in-progress `v5_heldout_knownS_stats.csv` (no verdict `.md`) when this was written. Its per-cell means agree with mine where
I compared them.

## 1. Completeness and integrity
- 3,870 task lines (K1 1,840, K2 460, K3 420, K4 690, K5 460). There is exactly one log for each line: 0 missing, 0 duplicates,
  0 stray logs. Every (cell, method) pair has seeds 0–9. Budget is 100 and there are 10 checkpoints in every log. All `*.runs.err` files for job 62330276 are
  empty.
- Code hashes: all 3,410 v5 logs carry `e450d3c649c72ddc`. The 460 K5 logs carry `86f912d7d92840dd` (the baselines copy).
- K5 u_opt (addendum item 3): the baselines copy's cache and the K5 logs agree exactly with K1 in all 23 cells (difference 0),
  so no rescoring was needed for that reason.
- Rescoring from x_rec with the frozen task code reproduced every logged regret, apart from the corrections listed below.
- **Negative regrets (wrong optimum).** 19 checkpoint regrets were below zero (down to −0.13 s), all on native RE35 tasks.
  I ran an independent check that polishes U by L-BFGS from the cached x* and from the 25 best logged recommendations in each
  cell (`optimum_check.csv`). It beat the cached optimum in three cells:
  - RE35 chebyshev native (a K1 held-out cell): +0.094 s.
  - RE35 priority native (a K3 task): +0.130 s.
  - RE35 target_then_min native: +0.0001 s.

  All three were rescored, with every regret shifted and the parts re-split against the new x*. After rescoring no regret is
  negative. The shift does not change any paired difference.
- One log reports fit_failures > 0: `residual_two_phase_lin`, RE41 native, seed 9, 19 failures. It was kept.
- Share of fits stopped at the iteration limit: 0.0 % for ours_v3_knownS, 0.6 % for pbo_v3_knownS, 10–22 % for the sparse arms.
- Disclosures carried over from notes/28–29 still apply: other workstreams ran v2/baseline arms on held-out problems
  beforehand, the four plain-v3 ablations were dropped, the 309 vs 310 run count, and the round-2 code state was never
  snapshotted.

## 2. Primary test (as frozen): D = regret(pbo_v3_knownS) − regret(ours_v3_knownS)
**T1 pooled at d = 50 (the primary test):** the per-seed mean over the five problems is +4.70 ± 0.15 s. It is positive in
10/10 seeds, with exact one-sided Wilcoxon **p = 0.001** (the smallest value attainable with 10 seeds).

Per problem (all 10/10 seeds positive, p = 0.001, Holm-adjusted 0.005):

| Problem | Mean D at d = 50 (s) |
| --- | --- |
| RE34 | +5.75 ± 0.42 |
| RE35 | +4.16 ± 0.36 |
| RE41 | +5.13 ± 0.16 |
| RE42 | +5.51 ± 0.33 |
| RE61 | +2.95 ± 0.26 |

Leaving out any one problem gives a pooled D between +4.44 and +5.14 s.

Refutation criteria: p > 0.05 is not met, mean < 1 s is not met, and fewer than 2/3 of problems positive is not met (5/5 are
positive). **T1 is not refuted.**

**T2 (widening with d):** the pooled slope of D on log d is +2.13 ± 0.06 s per unit log d, 10/10 seeds, p = 0.001. Per
problem the slopes run from +1.03 (RE61) to +2.58 (RE34), each with p = 0.001. **Not refuted.**

The pre-declared sensitivity analysis (drop cells with cube-centre regret < 3 s) removes only native RE33, which is not part
of T1 or T2, so the result is unchanged.

**Addendum item 1, D against the best preference-only arm per cell:** pbo_v3_knownS has the lowest mean regret of the
preference-only arms in every d = 50 cell, so the numbers are identical: pooled +4.70 ± 0.15 s, p = 0.001. T2 against the
best arm gives +2.15 ± 0.06 s.

## 3. Predictions, one by one
| Prediction | Verdict | Number |
| --- | --- | --- |
| §9 / P2: pooled D(50) ≥ 1 s and positive on every dimension-test problem | **matched** | +4.70 s; 5/5 |
| §9 / P2: D grows with log d | **matched** | pooled slope +2.13 ± 0.06, p = 0.001 |
| §9 / P1: g∘h part of ours within 1 s of BOPE's in every cell (refuted if the gap > 1 s in > ¼ of cells) | **not matched (refuted)** | \|gap\| > 1 s in 10/23 cells; ours worse by > 1 s in 9/23 (see note below) |
| §9: ours_knownS NOT better than sim_design_knownS (\|diff\| < 0.5 s pooled, d ≥ 20) | **matched** | sim − ours = +0.12 ± 0.07 s (8/10), two-sided p = 0.11 |
| 0.5 P3 "outcome duels matter" (one-sided p ≤ 0.05) | **not matched (refuted, narrowly)** | p = 0.053 |
| 0.5 P4: ours at least as good as bope_then_pick at d ≥ 20 | **matched** | btp − ours = +14.1 ± 0.9 s; ours better in 11/11 cells |
| 0.5 P5a: on native cells ours not better than pbo, worse by ≤ ~0.5 s | **matched** | pbo_knownS − ours runs from −0.07 to +0.12 s |
| 0.5 P5b: ours worse than pbo at 20–40 comparisons at every d | **not matched** | worse in only 8/23 cells at 20 comparisons and 6/23 at 40 (all native/low d, plus RE61 at every d at 20) |
| No-regression vs ours_v2_beta1 (refuted if > ¼ of native tasks are worse by ≥ 2 SE and ≥ 0.5 s) | **matched** | 1/20 (RE61 priority, +0.54 ± 0.11 s) |

Note on P1: the failures are all at native or low d (RE33 at 4/10/20, RE34 at 5/10, RE35 at 7/10, RE41 at 7, RE61 at 3). In
those cells BOPE's g∘h part is strongly negative (as low as −7.5 s), because BOPE maximises g∘h and ignores a. At d = 50 the
gap is at most +0.19 s in all five problems, and ours is better on RE42.

Ledger and post-development expectations (§6, entry 14), for the record:
- §6 "P1 will fail at d = 50": wrong. The gap at d = 50 is small; P1 fails at low d instead.
- "sim_design may do better than ours": nominally the reverse (+0.12 s in ours' favour).
- Entry-14 expectations, "ours about 1 s at d = 50" and "pbo_knownS close to pbo_v3": ours is 0.30–1.38 s.
  pbo_v3 − pbo_knownS = +0.59 ± 0.17 s, so the two are close.

## 4. Per cell
Full tables are in `a3_analysis.out`, `cell_regret.csv` (every arm, at 20/40/60/100 comparisons, mean/SE/median/g∘h/a) and
`cell_paired.csv` (every comparison listed in the brief, with wins and one-sided p).

At d = 50 (s; ours = ours_v3_knownS, split as g∘h + a):

| Problem | Ours | Best pref-only (pbo_knownS) | sim_design_knownS | ours_v3 (no S) | BOPE | bope_then_pick | residual_lin | residual_trueg |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE34 | 0.61 ± 0.20 = 0.40 + 0.21 | 6.37 | 0.50 | 4.47 | 14.5 | 13.3 | 2.19 | 1.96 |
| RE35 | 0.41 ± 0.09 = 0.21 + 0.20 | 4.57 | 0.39 | 3.20 | 9.8 | 9.7 | 2.00 | 1.76 |
| RE41 | 0.30 ± 0.10 = 0.23 + 0.06 | 5.43 | 0.38 | 4.51 | 15.0 | 11.1 | 3.39 | 1.55 |
| RE42 | 1.38 ± 0.10 = 1.23 + 0.15 | 6.89 | 1.35 | 4.91 | 36.7 | 29.1 | 4.27 | 3.71 |
| RE61 | 0.44 ± 0.07 = 0.15 + 0.29 | 3.40 | 0.62 | 2.06 | 17.2 | 10.1 | 1.10 | 1.74 |

- The residual baselines (not told S) are the strongest arms that do not know S. Ours beats them at d = 50 in every problem:
  residual_trueg − ours is +1.25 to +2.33 s, with ours better in 9–10/10 seeds.
- Ours vs ours_v2_beta1 at d = 50: +1.9 to +6.2 s. Ours vs plain ours_v3: +1.6 to +4.2 s.
- Counts for ours: N_S matches BOPE's schedule (≈ 150 at d = 50). N_O is 15 on average (range 7–48, never at the cap of 50).
  Stage-2 outcome duels total 325 over 230 runs.
- Structure per cell (`cell_structure.csv`, reviewer's 32-start method extended to all 23 cells):
  - g∘h is unimodal in every cell except all four RE35 cells (only 6–19 % of starts reach the best local maximum).
  - Separable (to 0.1 s) in every lifted cell with d ≥ 10 except RE33 L10/L20 (0.41 / 0.12 s) and RE35 d = 50 (1.46 s).
  - Native cells are not separable (0.13–1.5 s).
- RE35 (multimodal) on its own: D(50) = +4.16 ± 0.36 s and ours = 0.41 s. The advantage holds there too.

## 5. Headline shape: is ours flat in d?
Per-seed least-squares slope of regret on log d (s per unit log d), comparing ours with the best preference-only arm:

| Problem | Ours | Best preference-only arm | Shape |
| --- | --- | --- | --- |
| RE34 | +0.18 ± 0.08 | +2.76 ± 0.15 | ours flat, preference-only rises |
| RE35 | −0.00 ± 0.07 | +2.08 ± 0.20 | ours flat, preference-only rises |
| RE41 | −0.07 ± 0.08 | +2.47 ± 0.14 | ours flat, preference-only rises |
| RE61 | +0.09 ± 0.03 | +1.15 ± 0.07 | ours flat, preference-only rises |
| RE42 | **+0.60 ± 0.05** | +3.09 ± 0.11 | ours not flat: rises from 0.17 to 1.38 s, almost all in the g∘h part (1.23 s at d = 50), same for sim_design_knownS (1.35 s) |

The "flat" criterion was set by me (exploratory): |slope| < 2 SE or ≤ 0.25 s per unit log d. **It holds on 4 of 5
problems.** Preference-only arms rise on 5/5.

## 6. K3 no-regression (native breadth tasks)
The set is 20 tasks:
- 14 from K3;
- the 6 native held-out cells;
- excluded: the RE37 chebyshev development task, and the 3 held-back-output tasks (which have no S).

Comparisons are paired on seeds 0–9.

- ours_knownS − ours_v2_beta1: mean +0.035 s over tasks. Ours has the lower mean on 9/20. Flagged (worse by ≥ 0.5 s and
  ≥ 2 SE): **1/20** (RE61 priority, +0.54 ± 0.11). Nominally worse at p < 0.05 on 3 tasks, better on 2.
- **No regression by the pre-registered rule.**
- vs pbo_v3_knownS: 1 task flagged. vs pbo_v2_beta1: 2 tasks flagged.
- Identity check: K1's ours_v2_beta1 (v5 code) equals suite_breadth's (seeds 0–9, native held-out cells) exactly.

## 7. Not anticipated by the pre-registration (EXPLORATORY)
1. **Most of the advantage comes from S.** At d = 50, ours_v3 − ours_v3_knownS = +3.20 ± 0.15 s, but pbo_v3 − pbo_v3_knownS
   is only +0.59 ± 0.17 s. Without S, the plain v3 pair still differs by +2.08 ± 0.19 s (10/10, all 5 problems positive).
   The v2 pair differs by +1.99 ± 0.24 s.
2. **The simulator, not the outcome duels, separates the methods once S is known.** sim_design_knownS equals ours to within
   0.12 s. A simple simulator baseline that does not know S, residual_trueg (which uses the true g), beats pbo_v3 by
   +3.77 ± 0.15 s at d = 50.
3. **BOPE's realised regret is far above the nominal 10 s floor** in several cells: RE42 26–38 s, RE61 d = 20 27.8 s,
   RE41 d = 10/20 about 20 s. This is the near-maximiser caveat of notes/26 §6. It is a weakness of the reference level, not of
   any method.
4. **Early regret:** at 20 comparisons ours is far worse than pbo_knownS on every RE61 cell (−6 to −8 s), where native N_O is
   27.6 with m = 5. Ours is better on most lifted cells of the other problems.
5. **The sparse family (K4, secondary only)** confirms its development failure: ours_v3_sparse is worse than plain pbo_v3 at
   d = 50 (pooled −1.27 ± 0.36 s; RE42 −4.7, RE61 −3.9). sim_design_v3_sparse beats pbo_v3 by +2.37 ± 0.56 s.
6. **Tail behaviour:** at d ≥ 20, 5 of 110 runs of ours exceed 1.5 s (maximum 1.98 s).

## 8. Verdict list
**Supported:**
- Ours_v3_knownS beats matched preference-only BO at d = 50 on the held-out lifted tasks: +4.70 s pooled, p = 0.001, 5/5 problems.
- The gap widens with log d: slope +2.13 s per unit log d.
- Ours' regret is roughly flat in d on 4/5 problems: |slope| ≤ 0.18 s per unit log d.
- No native regression vs v2: 1/20 tasks flagged.
- Ours beats bope_then_pick: +14.1 s.
- Ours beats the simulator baselines that are not told S: +1.25 to +2.33 s over residual_trueg at d = 50.

**Contradicted:**
- P1, the g∘h part within 1 s of BOPE: fails in 10/23 cells (all at low d).
- "Outcome duels matter" (0.5 P3): p = 0.053, difference 0.12 s.
- P5b, ours worse than pbo early at every d: true in only 8/23 cells.
- Flatness on RE42: slope +0.60 ± 0.05.

**Undecided:**
- Whether any of this holds when S is wrong, incomplete or unknown. Not tested; the sparse proxy fails.
- Behaviour on non-separable or non-lifted tasks: only RE35 is multimodal, and only one task construction was used.
- Whether simulator baselines told S (registered in notes/29 item 5, not yet run) match ours.

**Most damaging true sentence a referee could write:** "On tasks built so that the unmeasured part depends on exactly the
stated three coordinates, telling the method those coordinates is worth 3.2 s, the ablation without outcome duels does just
as well (0.12 s difference), and the paper's distinctive query type therefore contributes nothing measurable to the 4.7-s
advantage."
