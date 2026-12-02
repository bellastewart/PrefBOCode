# 31 — Adversarial review of the held-out result of `ours_v3_knownS` (2026-11-30)

Reviewer: adversarial statistical and experimental review of notes/30. Everything below was recomputed from the raw logs
(`v5_heldout_knownS`, `v5_heldout_knownS_baselines`, `v5_breadth_knownS`; 3,870 logs) with my own code. I used the
analyst's scripts only to diff against. Scripts and outputs: `analysis_heldout_review/` (`r1_extract` …
`r11_P3_literal`, each with a `.out`; `reruns/`). I made no change to the frozen code, the logs or the analyst's files.
Regret is in multiples of s, measured at 100 comparisons, seeds 0–9, mean ± SE over seeds unless stated.
Audit gate (`audit/reports/v5/v5_heldout_knownS.md`, written while I worked): **FAIL + CANNOT AUDIT**. I read every FAIL
class (section 2). None touches the primary comparison. Determinism and Statistics pass.

## 0. Verdicts in one table

| Headline claim (notes/30) | Verdict | My number |
| --- | --- | --- |
| pbo_v3_knownS − ours_v3_knownS at d = 50 = +4.70 ± 0.15 s pooled, 10/10 seeds on every problem, p = 0.001 | **CONFIRMED as a number; WEAKENED as evidence about the method** | +4.700 ± 0.148; 50/50 (problem, seed) pairs positive, smallest +1.55; exact p = 1/1024 (the floor); t-test p = 8e-11. The ±0.15 is seed-to-seed only. Across problems: per-problem means 2.95–5.75, Cochran Q = 67 on 4 df, so a problem-level interval is 4.70 ± 1.43 (t, n = 5). About 3.8 s of the 4.70 is obtained by splicing two existing arms' recommendations (BOPE + PBO told S, section 4). |
| D widens with log d (T2) | **CONFIRMED** | +2.13 ± 0.06 per unit log d, 10/10; on the lifted cells alone (d = 10, 20, 50) +2.53 ± 0.13 |
| Ours is flat in d on 4/5 problems | **WEAKENED** | The criterion was set after the fact. sim_design_knownS is just as flat (slopes −0.10 to +0.20 outside RE42). Flatness follows from the task construction (section 5). RE42 rises because of its g∘h part, and BOPE's g∘h part rises there too. |
| No native regression | **CONFIRMED by the rule; WEAKENED in meaning** | 1/20 flagged vs ours_v2_beta1 (RE61 priority +0.54 ± 0.11); mean +0.035 s. But v2 is not told S. Against pbo_v3_knownS on the same 20 native tasks, ours is worse on average (+0.11 s; worse on 13/20; p = 0.058). |
| Ours ≈ no-outcome-duel ablation | **CONFIRMED** | sim_design_knownS − ours: d ≥ 20 pooled +0.12 ± 0.07 (one-sided p = 0.053); d = 50 **+0.02 ± 0.08**; d = 20 +0.31 ± 0.11 (p = 0.014, not pre-registered at this granularity) |
| Ours beats residual baselines not told S by 1.3–2.3 s | **CONFIRMED as a number; MISLEADING as framed** | +1.52 ± 0.10 (trueg) and +1.96 ± 0.12 (lin) pooled. But this compares told-S with not-told-S. Like for like (ours_v3, not told S), ours **loses** to both: residual_lin − ours_v3 = −1.24 ± 0.15 and residual_trueg − ours_v3 = −1.69 ± 0.19, 10/10 seeds each. |
| Ground truth / optima | **CONFIRMED at d = 50; one correction at native RE35** | My own U reproduces every d = 50 and native checkpoint regret to 2e-14. The d = 50 optima are within 0.05–0.31 s of a provable upper bound. The RE35 native optimum is still too low by ≥ 0.074 s after the analyst's rescoring. |
| RE61 early deficit | **CONFIRMED, explained** | Ours is still in stage 1 (outcome duels only) at 20 comparisons on RE61, because it takes 24–27 outcome duels there (m = 5). It then recommends the g∘h maximiser and pays the full cost of ignoring a (a part 12.8 s at d = 50). |

## 1. Was the primary test applied exactly as frozen?

**Applied as frozen.**
- I read notes/26 §0.5 and §9 literally. Metric: simple regret at 100 comparisons in s. Arm pair: D = regret(pbo_v3_knownS) − regret(ours_v3_knownS) (§9 / ledger entry 17).
- Cells: the d = 50 cells of the five dimension-test problems, taken from the frozen 23-cell list.
- Pooled test: the per-seed mean of D over the five problems, then an exact one-sided Wilcoxon over the 10 seeds.
- Per-problem tests: Holm over the five problems. T2: per-seed least-squares slope of D on log d over the included cells (native, 10, 20, 50).
- Refutation criteria: p > 0.05, mean < 1 s, or < 2/3 of problems positive. None is met.
- My numbers match notes/30 to the second decimal everywhere I compared (`r2_stats.out`).
- u_opt: identical across K1 and K5 for every cell (max |diff| 0.0).
- Completeness: 3,870 logs, every (cell, arm) has seeds 0–9 and 10 checkpoints.

**"Best preference-only arm per cell" uses the right set.** notes/29 item 1 names pbo_v3_knownS, pbo_v3 and pbo_v2_beta1. Adding pbo_v3_sparse (K4) changes nothing: pbo_v3_knownS has the lowest mean in all five d = 50 cells. I also took a harsher, oracle-favouring version: the per-seed minimum over all four preference-only arms. Against that, D is still +4.30 ± 0.09.

**Changes that were disclosed but matter for interpretation:**
1. **The primary comparison was changed after two failed development rounds.** §0.5 registered plain ours_v3 vs pbo_v3. §9 (round 3) replaced it with the knownS pair, which is a different information setting. This happened before any held-out run and is ledgered (entries 14–17). It is still a selection: round 3 was the second of two coordinator-chosen variants, and the variant that passed is the one given more information.
2. **The originally registered §0.5 primary also passes on held-out data, and notes/30 underplays this.** pbo_v3 − ours_v3 = +2.08 ± 0.19 s, 10/10 seeds, p = 0.001, positive on all five problems. The developer expected this test to fail (§6). notes/30 lists it only under "exploratory". In this respect the result is understated.
3. **The §0.5 "P3" was evaluated on the wrong pair.** P3 ("outcome duels matter") was written for plain v3. For the knownS arms, §9 replaced it with "ours_v3_knownS NOT better than sim_design_knownS (|diff| < 0.5 s)", which holds. notes/30 instead applies P3 to the knownS arms and reports "refuted narrowly, p = 0.053". Read literally on plain v3, P3 is nominally met: sim_design_v3 − ours_v3 at lifted d ≥ 20 = +0.36 ± 0.19 s, 7/10 seeds, one-sided p = 0.042, unadjusted (`r11_P3_literal.out`). It is a secondary test on an arm that was not frozen as primary, so it carries little weight, but the bookkeeping in notes/30 is wrong.
4. **"Flat in d" was never a pre-registered prediction.** The |slope| < 2 SE or ≤ 0.25 s criterion is the analyst's own and is labelled exploratory. It must not appear in the paper as a confirmed finding.
5. **The frozen inclusion rule (iv) is now violated by RE35 native.** The rule says the cached optimum must not be beaten by more than 0.01 s; it is beaten by ≥ 0.17 s (section 2). That cell is in T2, not T1. Dropping it does not change T2: the RE35 lifted-only slope is +2.43.

## 2. Ground truth

- **Own implementation.** I re-implemented U from the task definition on top of the raw BOCoDe evaluator only: outcome normalisation (0.5/99.5 % percentiles of a 2^16 Sobol sample), Chebyshev and target-then-min g, the bump, the seeded lift matrix, c_a = std(g∘h)/std(a_raw), and the bisection rule for s.
  - My s and c_a equal the logged values in all 23 cells.
  - At 16,500 checkpoint recommendations (every d = 50 and every native log, all arms, including the residual baselines), my regret equals the logged regret to 1.8e-14 s, and the g∘h / a split to 3e-9.
- **d = 50 optima.** For each cell:
  - I computed an upper bound on max U: the native multistart max of g(h0(z)), plus max a = 0 (lifting is onto, and a ≤ 0).
  - I also ran a 50-dimensional L-BFGS from 26 starts: a constructive start (x_S at the bump centre, the other variables of each group solving A x = z*), the cached x*, the 12 best of 16,384 Sobol points, and 12 uniform random points.
  - Nobody beats the cached optimum.
  - The gap to the upper bound is RE34 0.31, RE35 0.13, RE41 0.11, RE42 0.18 and RE61 0.05 s.
  - So any error in the cached optimum is at most 0.05–0.31 s per cell. It would add the same amount to every arm, so it cannot change D or who looks flat.
  - RE35 d = 50 is multimodal for a local optimiser: none of my 24 Sobol/random starts reached the best point, which only the constructive or cached start finds. The other four problems are unimodal (24/24 starts reach it).
- **RE35 native rescoring.**
  - notes/30's "+0.094 s better optimum" is just the best logged recommendation (ours_v2_beta1 seed 3); the polish did not improve on it.
  - The audit found +0.132 s.
  - My L-BFGS polish from the 40 best logged designs reaches **+0.168 s** (U = −0.08993 against the cached −0.09454; `r8_re35native.out`).
  - So every RE35 native regret in notes/30 is still too small by at least 0.074 s. This is a common shift: no paired difference and nothing in T1 changes, but the RE35 native absolute numbers in notes/30 should be corrected.
- **Audit FAIL classes**, all read:
  - The RE35 native optimum (above).
  - bope_then_pick "used design comparisons": a harness rule; the method asks design duels by design.
  - "N_S below the protocol cap": the paced rule sometimes skips a simulation, and the cap is a maximum.
  - "ours_v3 ≡ ours_v3_knownS on RE61 native": expected, because native RE61 has d = 3, so S is all of x.
  - None concerns leakage or an excess budget.
  - Determinism: the audit reran 3 logs; I reran 2 within my allowance (section 9).

## 3. Is the comparison fair?

**Settings are identical; the information is not.**
- The logged method configurations of ours_v3_knownS and pbo_v3_knownS differ only in `name` (`r6_curves.out`): same β, candidate pool, continuous search (256/8/100), 16 challengers, recommendation search, priors and fit.
- pbo_v3_knownS fits normally (final ρ ≈ 9, k_S lengthscales ≈ 0.5, as for ours).
- Its a part is fine: 0.14–0.20 s on four problems and 0.75 s on RE35, against ours' 0.06–0.29.
- **All of its deficit is the g∘h part** (pooled 5.05 s at d = 50, still falling by about 0.3 s per 10 comparisons at 100).
- So "fairly implemented" holds. What differs is the information: one arm models g∘h in m = 2–5 outcome dimensions through 150 simulations, the other models it in 50 design dimensions from 100 binary answers.

**Is this "simulator vs no simulator"? Mostly yes.** Pooled regret at d = 50:

| Arm | Simulator | Told S | g | Regret (s) |
| --- | --- | --- | --- | --- |
| pbo_v3 | no | no | learned | 5.91 |
| pbo_v3_knownS | no | yes | learned | 5.33 |
| random search, 152 Sobol sims, TRUE g, x_S at the bump centre (oracle; log-free computation) | yes, no model | oracle a | true | 5.61 |
| residual_two_phase_lin (v2 pool search, fixed equal-weight linear proxy, all 152 sims first) | yes | no | **guessed** | 2.59 |
| residual_two_phase_trueg | yes | no | true | 2.14 |
| ours_v3 | yes | no | learned | 3.83 |
| **splice: BOPE's recommendation at 50 comparisons, with x_S replaced by pbo_v3_knownS's x_S at 50 comparisons** (100 comparisons, 127 sims, built from existing logs only) | yes | yes | learned | **1.52** |
| BOPE at 100 comparisons with x_S set to the bump centre (oracle a) | yes | oracle a | learned | 0.92 |
| sim_design_composite_v3_knownS | yes | yes | from design duels only | 0.65 |
| ours_v3_knownS | yes | yes | learned | 0.63 |

What the table shows:
- **A simulator alone, without a model, buys nothing.** The best of 152 random simulations under the *true* g, with a perfect a part, is 5.61 s, no better than pbo_v3_knownS.
- **Model-based use of the simulator buys most of the gap.**
  - The residual baseline, with no hidden information at all (a fixed linear proxy and the older pool search, not told S), already beats pbo_v3_knownS by 2.74 ± 0.13 s.
  - A budget-matched splice of two existing methods' recommendations beats it by 3.80 ± 0.24 s (10/10 seeds).
- **Ours beats the splice by 0.90 ± 0.17 s** (9/10 seeds; per problem +0.45 to +1.37). This is the largest number in these logs that can be credited to the method's own machinery, and it is an upper estimate: the splice is not a designed method. `bope_then_refine_knownS` (K6, frozen, queued, no logs yet) is that designed method. In development on RE37 d = 50 it scored 0.11 s against ours' 0.30 (notes/21 R3.7).
- **Caveats on the splice.** It takes pbo's x_S, which was learned jointly with its own x_rest; it is transplanted because a depends only on x_S and x_S moves z by about 1/17 per variable. It is an estimate made from logs, not a method run, and it must not be quoted as a baseline result.

**Is pbo_v3_knownS the strongest preference-only arm possible? Not shown.** The lifted construction is exactly a low-dimensional linear embedding plus an axis-aligned part: U(x) = f(Ax) + λ·a(x_S), with A of size d0 × 50. That is the standard high-dimensional-BO assumption, and no preference-only arm uses an embedding or projection kernel (REMBO/ALEBO-type), an additive kernel, or EUBO. With 100 binary comparisons and about 150–350 unknown entries of A I expect such an arm still to lose, but this is argued, not tested. notes/28 §8 says the same.

## 4. Decomposition of the 4.70 s

**2 × 2 factorial at d = 50** (pooled, paired by seed):

| | not told S | told S | effect of S |
| --- | --- | --- | --- |
| no simulator (pbo_v3) | 5.91 | 5.33 | 0.59 ± 0.17 |
| simulator (ours_v3) | 3.83 | 0.63 | 3.20 ± 0.15 |
| effect of simulator | 2.08 ± 0.19 | **4.70 ± 0.15** | |

The interaction is 2.61 s: S is worth little without a simulator, and the simulator is worth twice as much with S. The 4.70 s therefore cannot be split additively into "simulator" and "S".

**A sequential reading that the existing arms support** (each step a paired pooled difference):

| Step | From → to (s) | Gain |
| --- | --- | --- |
| Preference-only told S | 5.33 | |
| (a) Add a simulator with no hidden information: residual_two_phase_lin, not told S, guessed g | 5.33 → 2.59 | +2.74 ± 0.13 |
| (b) Use S as well, with off-the-shelf parts: the splice BOPE@50 + pbo_knownS x_S@50 | 2.59 → 1.52 | ≈ +1.1 (log-only estimate) |
| (c) The method's own machinery (continuous search, simulations at plausible optima, joint model) | 1.52 → 0.63 | +0.90 ± 0.17 (upper estimate) |
| … of which outcome comparisons (sim_design_knownS − ours, d = 50) | | +0.02 ± 0.08 |

So roughly: **simulator ≈ 2.7–3.8 s; S ≈ 1 s on top of a simulator (3.2 s inside our own model); our machinery ≤ 0.9 s, of which outcome duels ≈ 0.**

**Arms needed to close the decomposition:**
1. `bope_then_refine_knownS` (K6, frozen and queued). This is the decisive simple simulator arm told S.
2. `residual_two_phase_{lin,trueg}_knownS`. Registered, not validated (notes/21 R3.7).
3. `ours_v3_nosim` and `ours_v3_pool` in the knownS setting. These separate simulation placement from continuous search.
4. A preference-only arm with an embedding or projection kernel. This is the strongest no-simulator comparator.

### 4-A. ADDENDUM, added after the report above was written: K6 `bope_then_refine_knownS` (230/230 logs)

What K6 is:
- Code `a7c52214b133bf5b`; u_opt equal to K1 in every cell. My own rescoring reproduces the logged regrets to 3e-14 (`r12_K6.py` / `.out`).
- The method: BOPE for 20 outcome comparisons, then ĝ is frozen, then 80 design comparisons with a GP on x_S.
- Same information as ours: S, the simulator (152 simulations at d = 50), learned g.

Results, paired by seed:

| d = 50 | bope_then_refine_knownS (= g∘h + a) | btr − ours (positive = ours better) |
| --- | --- | --- |
| RE34 | 1.36 = 1.27 + 0.09 | +0.74 ± 0.37 (9/10, two-sided p = 0.027) |
| RE35 | 0.54 = 0.45 + 0.09 | +0.13 ± 0.24 (5/10, p = 1.0) |
| RE41 | 1.22 = 1.10 + 0.12 | +0.92 ± 0.38 (9/10, p = 0.027) |
| RE42 | 3.37 = 3.19 + 0.17 | +1.99 ± 0.57 (10/10, p = 0.002) |
| RE61 | 0.76 = 0.68 + 0.08 | +0.32 ± 0.21 (6/10, p = 0.32) |
| pooled | 1.45 | **+0.82 ± 0.19 (9/10 seeds, p = 0.004)** |

What it shows:
- **The simple simulator arm told S recovers +3.88 ± 0.27 s of the 4.70 s** (pbo_v3_knownS − btr, 10/10 seeds). This confirms the log-only splice estimate of section 4 (3.80 s).
- **Ours keeps +0.82 ± 0.19 s over it** (splice estimate: 0.90). The residual is entirely in the g∘h part; btr's a part (0.08–0.17 s) is as good as ours.
- notes/21's prediction K-b ("btr ties ours, |Δ| < 0.5 s on ≥ 4 of 5") is **refuted**: |Δ| < 0.5 s on only 2 of 5 problems (RE35, RE61).
- Over all 23 cells, btr − ours is between −0.24 and +1.99 s, and is ≥ +0.8 s in 6 lifted cells (RE41 d = 10, 20, 50; RE42 d = 10, 50; RE34 d = 20).
- **Flatness.** btr regret goes native → 50 as follows: RE34 0.53 → 1.36, RE35 0.38 → 0.54, RE41 0.52 → 1.22, RE42 0.24 → 3.37, RE61 0.69 → 0.76. Slopes are +0.05 to +0.38, and +1.39 on RE42.
  - It is within 0.5 s of its native cell on 2 of 5 problems (K-e fails for it).
  - Ours is within 0.5 s on 4 of 5.
  - So flatness is partly method-specific after all. The simple arm drifts up in the g∘h part (a frozen ĝ from 20 outcome comparisons), most of all on RE42.
- **Anytime, pooled at d = 50 (btr vs ours):** 19.6 vs 19.3 at 10 comparisons, 19.3 vs 7.9 at 20, 5.6 vs 4.5 at 30, 1.6 vs 1.7 at 50, and 1.45 vs 0.63 at 100.

**Revised decomposition of the 4.70 s:**
- ≈ 3.9 s comes from "simulator + S + a trade-off learned from 20 outcome comparisons", a plain two-phase pipeline.
- ≈ 0.8 s comes from the method's own machinery.
- Outcome comparisons beyond that are ≈ 0 (sim_design_knownS ≈ ours).
- The 0.8 s therefore belongs to the joint model plus continuous search and to not freezing ĝ, not to the outcome-comparison rule.
- The machinery's gain is not significant on RE35 or RE61 and is concentrated on RE42 (2.0 s).

## 5. Structure: why "flat in d"

- **Every told-S simulator arm is flat; only the preference-only arms rise.** Slopes per unit log d:
  - ours_knownS −0.07 to +0.18 (RE42 +0.60);
  - sim_design_knownS −0.10 to +0.20 (RE42 +0.59);
  - pbo_knownS +1.1 to +3.1;
  - residual baselines (not told S) +0.2 to +1.9.
- **The task gets easier for a told-S simulator method as d grows.** With d0 groups of about 50/d0 variables, x_S moves z by only about 1/17 per variable at d = 50, so U separates into g∘h(z) and a(x_S).
  - My upper bound shows this directly. The gap between the best achievable U and "max g∘h + max a" shrinks with d: RE34 1.36 → 0.64 → 0.31 s, RE41 0.51 → 0.31 → 0.11, RE42 0.58 → 0.37 → 0.18, RE61 0.44 → 0.25 → 0.05 (d = 10 → 20 → 50).
  - At d = 50 the problem is, to within 0.05–0.31 s, a d0-dimensional problem in z, solved by the simulator, plus a 3-dimensional concave bump solved by design duels.
- **Any method with three ingredients would be flat:** (i) a simulator plus an outcome model, so that g∘h is optimised in z through ĥ; (ii) some estimate of g; (iii) S, so that the a-model cannot spend variance on the 47 other variables (the failure mechanism of notes/26 §4.3). The development splice and K6's development numbers say this; sim_design_knownS shows it in these logs.
- **RE42's rise is a g∘h effect, not an a effect, and it is shared.**
  - Ours' g∘h part goes 0.10 → 0.18 → 0.73 → 1.23 s with d (a part 0.08–0.27); sim_design_knownS gives 1.22 at d = 50.
  - BOPE's g∘h part rises too (−0.63 → 0.58 → 1.53 → 2.30). My upper bound rules out a bad optimum (gap 0.18 s).
  - So when the measured part is harder to optimise through the outcome GP (target-then-min has a sharp hinge, and z is 6-dimensional), every simulator method degrades with d. Flatness is a property of how easy the simulator half is, not of the method.
- RE35 at d = 50 is multimodal for local search and still flat (0.41 s), so unimodality is not strictly necessary there. Its optimum is within 0.13 s of the separable upper bound. notes/30's "non-separable by 1.46 s" most likely reflects local search failing on a multimodal g∘h; I did not rerun their 32-start method to confirm.

## 6. Statistics

- **Independence.** The human's random stream is `[seed, 7919]` and the simulation stream `[seed, 104729]`, identical across arms and problems for the same seed index. Pairing by seed is therefore common-random-numbers pairing, which is valid.
- Pooling over problems within a seed is also valid: the seed is the unit. I see no cross-problem dependence (mean correlation of D across problems within a seed index −0.05, range −0.67 to 0.26).
- **p = 0.001 is the floor** of the exact 10-seed Wilcoxon (1/1024). It neither overstates nor shows strength. The strength shows elsewhere: the smallest per-seed pooled D is 3.83 s, the smallest of the 50 (problem, seed) differences is +1.55 s, Cohen's d over seeds is 10, and the t-test gives p = 8e-11.
- **Medians:** pooled per-seed median 4.72 s; median of the 50 differences 4.74. The pooled ratio of means is 8.5×, and the per-problem ratios are 5–18×.
- **Leave one problem out:** +4.44 to +5.14 s.
- **The 0.15 SE describes seed noise, not generalisation over problems.** The between-problem sd of the mean D is 1.15 s (2.95 for RE61 to 5.75 for RE34), and Cochran's Q is 67 on 4 df. For "a new lifted BOCoDe problem" the honest interval is 4.70 ± 1.43 s (t on n = 5 problems), which still clears the 1-s criterion. The five problems share one construction (one lift seed, a on the first three coordinates, the same bump), so the effective sample for "task family" is closer to 1 than to 5.

## 7. Simulation budgets (d = 50, per run)

| Arm | Simulations | Outcome duels | Design duels | Median wall time (s) |
| --- | --- | --- | --- | --- |
| ours_v3_knownS | 149.5 (137–152) | 15.1 (7–37) | 84.9 | 549 |
| sim_design_knownS | 150.6 | 0 | 100 | 554 |
| BOPE | 152 | 100 | 0 | 1,044 |
| residual baselines | 152 (all before the first comparison) | 0 | 100 | 322–387 |
| pbo_v3_knownS | **0** | 0 | 100 | 62 |

At d = 20 the counts are ≈ 87 vs 92, and at native d ≈ 55–58 vs 58–66.
- The simulation counts are equal across the simulator arms, so the comparisons among them are fair.
- **The "same 100 human comparisons" framing hides about 150 simulator calls per run against pbo's zero.** In BOCoDe a call is free. In the paper's motivating setting it is not, so the cost must be reported next to the 4.70 s.
- These calls scale as 2(d+1) + 50: two thirds of them at d = 50 are the 102 initial Sobol designs.
- The result is "100 comparisons + 150 simulations beat 100 comparisons". It is not "fewer human comparisons for the same regret".

## 8. Outcome duels

- **Dose per run (ours_v3_knownS):** N_O = 9.4–16.6 at d = 50 on RE34/35/41/42 and 24.0 on RE61 (m = 5); 7–48 over all held-out runs, never at the cap of 50.
- **Almost all are in stage 1.** Stage-2 outcome duels (the confound check) total 325 over 230 held-out runs, and 98 runs have any. At d = 50 the mean is 2.7 per run (RE34 1.8, RE35 0.1, RE41 2.4, RE42 4.0, RE61 5.4).
- **Effect:**
  - sim_design_knownS − ours = +0.02 ± 0.08 at d = 50, +0.31 ± 0.11 at d = 20 (8/10, p = 0.014) and +0.04 ± 0.08 at d = 10;
  - pooled d ≥ 20: +0.12 ± 0.07, p = 0.053 (matches notes/30);
  - minimum detectable effect at 80 % power is about 0.18 s.
- **Could they matter at that dose? Hardly.** At d = 50 ours' g∘h part is 0.15–0.40 s on four problems, the same as sim_design's (0.19–0.45), so there is ≤ 0.3 s of g∘h left to win. On RE42, the one problem with a g∘h deficit (1.23 s), the two arms are identical (1.22). Ten to fifteen outcome duels resolve g to about the same level that 100 design duels on a simulator-informed model already reach.

## 9. No-regression and the RE61 early deficit

**No-regression.**
- The pre-registered rule is reproduced: 1/20 native tasks flagged (RE61 priority +0.54 ± 0.11), mean +0.035 s (`r7_noregression.out`, own read of the suite_breadth v2 logs).
- The rule compares a told-S method with a not-told-S v2. Against pbo_v3_knownS on the same 20 tasks, ours is worse on average by +0.11 s (13/20 tasks, two-sided p = 0.058; RE37 priority +0.54, RE41 priority +0.52, RE61 priority +0.51).
- Against sim_design_knownS it is worse by +0.09 s.
- At native d the simulator and the outcome duels cost a little. That is P5a, which was predicted.

**RE61 early deficit: real.** pbo_knownS − ours at 20 comparisons is −6.0, −7.7, −8.4 and −6.4 s at d = 3, 10, 20 and 50.
- Mechanism: ours asks 24–27 outcome duels on RE61 (five outcomes, so g lives on 5 dimensions and its posterior sd takes longer to fall below τ_O). Its first design duel comes after 19–26 comparisons.
- Until then it recommends the maximiser of ĝ∘ĥ, which ignores a. At 20 comparisons and d = 50, ours' regret is 15.9 = 3.1 (g∘h) + 12.8 (a), against pbo_knownS 9.5 and BOPE 16.4.
- The same happens everywhere at 10 comparisons. Pooled d = 50: ours 19.3 vs pbo_knownS 11.5; RE42 −19.5 s.
- On RE61, ours overtakes pbo by comparison 30 (d = 50) or 40 (d = 20). At d = 10 it only draws level at 60, and at native d = 3 it never leads (−0.1 s at 100). Pooled at d = 50, ours leads from comparison 20 on (7.9 vs 11.3).
- So the method is not "anytime". A paper that plots regret against comparisons must show the first 20–30 comparisons, where the simple residual_trueg baseline (8.7 s at 10 comparisons) is best of all.

**Determinism.** I reran `pbo_v3_knownS` RE42 L50 seed 7 from the frozen snapshot: 100 queries identical (coordinates |Δx| = 0, all labels equal, checkpoint regrets equal). I also reran `ours_v3_knownS` RE61 L50 seed 3: 252 queries identical (|Δx| = 0, labels, schedule and all checkpoint regrets equal; `r10_determinism.out`). That is 2 of my 3 allowed reruns; together with the audit's 3, all 5 reruns are bit-identical.

## 10. Answers to the three questions

**(i) The strongest honest one-sentence claim.** "On five held-out BOCoDe problems lifted to 50 design variables, in a setting where the designer is told which three design coordinates the unmeasured criterion depends on, a method that learns the measured trade-off through about 150 simulator calls and spends 100 pairwise comparisons mainly on those coordinates reaches 0.63 s regret, against 5.33 s for preference-only BO given the same coordinates (+4.70 s; positive in all 50 problem–seed pairs), and its regret does not grow with dimension on four of the five problems; an ablation that asks no outcome comparisons does equally well."

**(ii) Decomposition.** Section 4:
- simulator with no hidden information about 2.7 s;
- knowing S, on top of a simulator, about 1 s with off-the-shelf parts (3.2 s inside our own model; S and the simulator interact strongly, interaction 2.6 s);
- the method's own machinery at most about 0.9 s, of which outcome comparisons are about 0.

Needed to close it: `bope_then_refine_knownS` (K6, queued), the `residual_*_knownS` arms, knownS versions of `_nosim` and `_pool`, and an embedding-kernel preference-only arm.

**Addendum after K6 (section 4-A).** The simple two-phase simulator arm told S recovers 3.88 s of the 4.70 s; ours keeps +0.82 ± 0.19 s over it, all of it in the g∘h part.

**(iii) The most damaging true sentence a referee could write.** "The 4.7-s headline compares a method that makes about 150 simulator calls with one that makes none, on tasks built so that, once the three relevant coordinates are disclosed, the problem splits into a simulator-solvable outcome trade-off and a three-dimensional bump. A plain two-phase simulator pipeline told the same coordinates recovers 3.9 of the 4.7 s (addendum K6). The paper's distinctive outcome comparisons contribute 0.02 s at d = 50. Without being told those coordinates, the method loses by 1.2 s to a two-phase baseline that uses a fixed equal-weight linear guess of the trade-off."

## 11. Requested changes before the result goes into the paper

1. Report the problem-level interval (4.70 ± 1.43 s, n = 5) next to the seed-level ±0.15.
2. Report the original §0.5 primary (plain v3: +2.08 ± 0.19 s), but also that ours_v3 loses to both residual baselines in that same not-told-S setting.
3. Correct the P3 bookkeeping (section 1, item 3).
4. Report simulation counts and wall time beside every regret number.
5. Present "flat in d" as exploratory, show sim_design_knownS beside it, and give the separability bound of section 5.
6. Correct the RE35 native optimum: the cached value is beaten by ≥ 0.168 s, so the frozen inclusion rule (iv) is violated for that cell.
7. Add the anytime curve with the residual_trueg arm, which is best at 10–30 comparisons.
8. (Revised after K6, section 4-A.) Report `bope_then_refine_knownS` beside the headline. The method-specific claim is +0.82 ± 0.19 s over that simple simulator pipeline told S (9/10 seeds, significant on 3 of 5 problems), not 4.70 s. Its development result had predicted a tie; the held-out result does not show one.
9. Run the remaining arms of section 4 (`residual_*_knownS`, knownS `_nosim` / `_pool`, an embedding-kernel preference-only arm) before attributing the 0.82 s to a specific component.
