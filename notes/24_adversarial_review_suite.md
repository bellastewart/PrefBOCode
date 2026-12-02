# 24 — Adversarial statistical review of the pre-registered suite (2026-11-30)

Scope: the manager's conclusions S1–S8 on the breadth block, plus the λ sweep, the d_a sweep, the lifted sweep and the replication block against notes/18. Everything below was recomputed from the 5,640 raw logs with my own code (`analysis_suite_review/`); `suite/analyze.py` and its outputs were used only to diff against. No method was run. Units: noise scales s. "±" is one standard error unless an interval is given. "Exact p" is the exact two-sided Wilcoxon signed-rank test (my own enumeration, checked against scipy).

## 0. Verdicts in one table

| | manager's conclusion | verdict | what changes |
| --- | --- | --- | --- |
| S1 | ours beats BOPE on 8/8 problems, 24/24 tasks, by ≈10 s | **CONFIRMED** (wording weakened) | T1 exact p = 0.0078, Holm 0.0156; 24/24 tasks at ≥ 2 SE; 479/480 seed pairs. "≈10 s" is the matched cost, i.e. true by construction; the per-task gap runs from 5.7 to 28.7 s (median 9.6) because BOPE ends between 6.4 and 29.1 s. Matched PBO beats BOPE by the same amount (10.32 s), so this is evidence for asking design comparisons, not for the simulator. |
| S2 | ours ties matched PBO; early edge on RE37 does not generalise | **WEAKENED** | The average is a tie (numbers reproduce exactly). It is an average of two robust wins (RE33, RE61) and five small nominal losses, with between-problem heterogeneity far beyond noise (Q = 88 on 7 df). "Does not generalise" is wrong as worded: the edge is robust on RE33 (seen in E1) and on RE61 (untouched), and it reappears on RE37 itself in block C. |
| S3 | ours beats PBO-EUBO by ≈0.5 s at 100 (8/8), a baseline-setup effect | **CONFIRMED at 100, WEAKENED as a summary** | True at 100 (−0.51, 8/8). Omitted: PBO-EUBO is ahead of ours at 10 and 20 comparisons (+1.25 s, 0/8 problems; +0.86 s, 1/8) and reaches 3 s earlier on 8/8 problems (exact p = 0.0156). |
| S4 | outcome duels give no gain | **CONFIRMED / STRENGTHENED** | Not "never exercised": 418 of 480 runs differ from sim+design. But the dose is 3.4 of 100 comparisons (median 2), and more outcome duels go with worse results. |
| S5 | exact h no better than ours | **CONFIRMED** (one omission) | E3 reproduces. The pre-registered E3b refutation criterion for the second half of P3 is literally met (2 tasks, both RE61); the manager does not mention it. |
| S6 | more outcomes do not help | **CONFIRMED on m, WEAKENED on RE61** | No trend with m. But RE61 is not "a modest early edge": it is the largest and most robust effect in the suite (−0.55 ± 0.08 s AUC, −2.1 s at 20 comparisons). The covariate that orders the problems is d, in the direction opposite to P2. |
| S7 | gap does not widen with d; RE33's lifted advantage rests on that problem alone | **first half CONFIRMED, second half OVERTURNED as an inference** | D1 numbers reproduce. The sweep stops at d = 20 with 10 seeds, RE33 is not in it, and the RE41 chain could not have detected an RE33-sized effect. RE37 shows the RE33 sign at d = 20. |
| S8 | 97 negative-regret runs, all RE35, ≤ 0.18 s; paired differences unaffected | **CONFIRMED with corrections** | True shortfall of the cached optimum is 0.17–0.21 s (my optimiser), not ≤ 0.18. Regret differences are unaffected; N₁ is not (changes in 4–10 of 20 seeds per cell). The cached RE35 optimum is a different local optimum. |

## 1. Completeness, integrity, and whether the pre-registered analysis was followed

- **Completeness.** 5,640 logs, no non-JSON or `.failed` file. Breadth: 24 tasks × 8 methods = 192 cells, every cell has exactly seeds 0–19. Sweeps and replication: 180 cells, every cell exactly seeds 0–9. Every run has the checkpoint grid 10, 20, …, 100 and `final` equal to the last checkpoint. The run list equals `frozen_breadth.json` (task key, s and u_opt identical for all 24).
- **Budgets.** N_O + N_D equals n at every checkpoint of every non-oracle run. Mean (min–max) simulations: ours 28.0 (11–66), sim+design 29.9 (11–66), BOPE 62.3 (58–66, always at the cap), oracle 112, exact-h 0. β = 1 for the three v2 methods and their exact-h variants.
- **Code.** One hash (`584c521550c7dbea`) for all runs except the 80 `pbo_restricted_ts` runs (`f288293fb6176570`). The copy differs from the suite snapshot by one registry block in `methods/__init__.py`, the new method file and its test file; `pmpbo/data/` is identical. No shared method was run from the copy, so there is no shared-method pair with different hashes to compare. Instead: 260 (task, method, seed) keys were run twice in different directories (breadth ↔ λ / d_a / lift blocks) and all 260 are bit-identical in queries and checkpoint regrets. The sweeps report's health line "f288…: 160" double-counts the 80 runs through its free-recommendation pseudo-method.
- **Diff against the project's script.** All 216 rows of `paired.csv` (means, SEs, seed counts, N₁/N₃ sign counts) agree with mine to 7e-15; `cross_task.csv` agrees to 4e-4 on means, intervals and exact p-values; all 14 sweep slopes and p-values agree. I found no error in `analyze.py`'s numbers.
- **Was the pre-registered analysis followed?** Yes for T1 (R100) and T2 (AUC = mean over ten checkpoints of min(r, 10), problem as unit, exact Wilcoxon, Holm over two). Not followed or not reported:
  1. The pre-registered outcome for a non-significant T2 is "**P2 is refuted in the breadth block**". The manager's "tie" is an equivalence claim, which was not pre-registered and needs a margin (section 3).
  2. P1's magnitude criterion is not in the report. I get: holds on **21 of 24** tasks (fails on RE34 priority, RE42 target_then_min with bump and with held-back a, where BOPE ends at 18.6, 29.1 and 20.9 s, far above its matched cost). Passes (needs ≥ 12).
  3. E3b is printed in the report but dropped from S5 (section 2, S5).
  4. The sweeps report prints a "confirmatory family of the breadth block" line computed on sweep directories (T1 p = 0.125, T2 p = 0.31). It is boilerplate from the breadth code path and means nothing; it should not be quoted.
  5. Holm over the sweeps was taken over 16 tests (D2 included) instead of 14. Permitted by notes/18; with 14 the three B2 tests have Holm p = 0.027 instead of 0.031. No decision changes.
  6. Screening rule (5) ("an independent search does not beat the cached optimum by more than 0.01 s") was passed by the three RE35 tasks although the optimum is beatable by 0.17–0.21 s. By the frozen keep rule those tasks should have been repaired before freezing. Without RE35 (7 problems): T1 exact p = 0.0156 (7/7; Holm 0.031), T2 mean −0.09 [−0.36, +0.19], p = 0.94. No conclusion depends on RE35.

## 2. Each conclusion

### S1 — ours vs BOPE

- R100, ours − BOPE, mean over 8 problems −10.26 [−12.27, −8.26]; 8/8 problems; exact p = 0.0078; Holm 0.0156. Per problem: RE21 −9.7, RE33 −8.6, RE34 −12.1, RE35 −9.7, RE37 −9.6, RE41 −7.9, RE42 −15.4, RE61 −9.1. All 24 tasks negative by ≥ 2 SE; ours has lower final regret in 479 of 480 seed pairs.
- BOPE's own R100 by task: median 9.9 s, range 6.4–29.1 s; 3 tasks above 12 s, 2 below 8 s. On RE42 target_then_min (bump) BOPE's seeds range from 8.7 to 49.2 s. So the size of the gap is the matched cost where BOPE settles on the cached maximiser of g∘h, and something else where it does not. "By about the size of the cost" holds on 21/24 tasks.
- The 10 s is set by the λ rule. P1 at matched λ is a check that the construction works, not a finding. The λ sweep (B2) is the informative version and it holds (section 5).
- PBO v2 − BOPE on R100: −10.32, 8/8. Whatever beats BOPE here is "asks design comparisons".

### S2 — ours vs matched preference-only BO

Reproduced: AUC −0.050 [−0.296, +0.196], 3/8 problems, exact p = 0.945; R100 +0.053 [−0.042, +0.148], 2/8, p = 0.195; N₃ median difference +0.04 comparisons [−3.5, +3.6]; N₁ −1.9 [−5.8, +1.9].

Per problem (mean over the problem's tasks; SE and tests over the 20 seeds after averaging the problem's tasks per seed; Holm over 8 problems):

| problem | d | m | mean λ | ours − PBO, AUC | Wilcoxon p over 20 seeds (Holm) | ours − PBO, R20 | sim+design − PBO, AUC | exact h − PBO, AUC |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE61 | 3 | 5 | 2.10 | **−0.55 ± 0.08** | < 0.0001 (0.0002) | −2.13 ± 0.43 | −0.60 | −0.35 |
| RE33 | 4 | 2 | 0.64 | **−0.45 ± 0.06** | < 0.0001 (< 0.001) | −0.58 ± 0.24 | −0.47 | −0.45 |
| RE21 | 4 | 1 | 1.82 | −0.10 ± 0.12 | 0.60 | −0.58 ± 0.52 | −0.22 | +0.18 |
| RE37 | 4 | 2 | 2.89 | +0.05 ± 0.08 | 0.84 | −0.22 ± 0.56 | 0.00 | +0.08 |
| RE34 | 5 | 2 | 2.36 | +0.17 ± 0.14 | 0.33 | +0.37 ± 0.67 | +0.25 | +0.23 |
| RE42 | 6 | 3 | 1.96 | +0.14 ± 0.10 | 0.15 | +0.56 ± 0.28 | +0.08 | −0.15 |
| RE41 | 7 | 3 | 2.55 | +0.14 ± 0.11 | 0.23 | −0.08 ± 0.56 | −0.15 | +0.12 |
| RE35 | 7 | 2 | 0.79 | +0.20 ± 0.10 | 0.014 (0.08) | +0.05 ± 0.29 | −0.05 | −0.02 |

- **Heterogeneity.** Cochran Q over problems = 88.0 on 7 df (p ≈ 3e-16); over tasks 164.6 on 23 df, I² = 86 %; between-problem sd of the true effect ≈ 0.31 s. The tie is not eight zeros. A 95 % prediction interval for a ninth problem is about −0.05 ± 0.74 s.
- **Per-task tests with Holm over 24** (exact Wilcoxon over 20 seeds): ours wins robustly on RE33 chebyshev (−0.67 ± 0.09, 20/20 seeds), RE33 target_then_min (−0.60 ± 0.09, 19/20) and RE61 target_then_min (−0.81 ± 0.16, 18/20). RE61 chebyshev and priority are at −0.45 ± 0.15 and −0.39 ± 0.12 (raw p = 0.007 each, Holm 0.15). No task shows a Holm-robust loss; the largest nominal losses are RE42 target_then_min held-back (+0.68 ± 0.30, raw p = 0.044) and RE41 priority (+0.41 ± 0.15, raw p = 0.027).
- **What distinguishes the wins.** Design dimension. Problem-level Spearman correlation of (ours − PBO, AUC) with d is +0.88 (p = 0.004 unadjusted, n = 8; about 0.03 after allowing for the six covariates I looked at). By d: 3 → −0.55, 4 → −0.19, 5 → +0.17, 6 → +0.14, 7 → +0.17. Not m (ρ = −0.15), not λ (+0.14), not sd(U)/s (+0.33), not g (task means −0.03 chebyshev, +0.02 priority, −0.08 target_then_min). Held-back a (3 tasks, all RE42): +0.32 against −0.08 for bump; one problem, not interpretable. The direction on d is opposite to P2 ("the saving grows with more variables driving outcomes"). d is confounded with the problem, and at d = 3 the unmeasured part depends on every variable.
- **"The early edge on RE37 does not generalise."** On the breadth RE37 tasks (bump on coordinates 0–2, λ = 2.0–3.9) there is indeed nothing (+0.05). In block C the RE37 chain (bump on coordinates 1, 2, 3, 0; λ = 0.75–0.93, close to the E1 task) shows it in all four arms: −0.24, −0.54, −0.58, −0.68 (each ± 0.16–0.26); pooled over arms −0.51 ± 0.14, exact p = 0.004 over 10 seeds (not a pre-registered test). So within RE37 the edge is present at λ < 1 and absent at λ ≥ 2, and across problems it is present on RE33 and RE61. Accurate wording: the edge is present on RE61 (d = 3) and RE33 (d = 4, λ < 1), on RE37 only at λ < 1, and on no problem with d ≥ 5.
- **Without the two robust wins** the other six problems average +0.10 s (ours better on 1 of 6, exact p = 0.09): if anything ours is slightly behind there.
- Six untouched problems (sensitivity): mean 0.00, 2/6, p = 0.56.

### S3 — ours vs PBO-EUBO

| checkpoint | ours − PBO-EUBO | problems ours better | exact p |
| --- | --- | --- | --- |
| 10 | +1.25 [+0.75, +1.75] | 0/8 | 0.0078 |
| 20 | +0.86 [+0.21, +1.50] | 1/8 | 0.023 |
| 30 | +0.09 [−0.48, +0.65] | 3/8 | 0.84 |
| 40 | −0.50 [−0.71, −0.30] | 7/8 | 0.016 |
| 60 | −0.64 [−0.89, −0.39] | 8/8 | 0.0078 |
| 100 | −0.51 [−0.68, −0.33] | 8/8 | 0.0078 |
| AUC | −0.20 [−0.35, −0.05] | 7/8 | 0.039 |

- N₃: PBO-EUBO reaches 3 s earlier than ours on 8/8 problems (median difference +5.5 comparisons [2.5, 8.5], exact p = 0.0156; 211 seed pairs later against 132 earlier). N₁: no difference (−7.8 [−23, +8]).
- PBO-EUBO stalls: 64 % of its runs are below 1 s at 100 comparisons against 89 % (ours) and 90 % (PBO v2); mean R100 0.94 against 0.44 and 0.38.
- PBO v2 − PBO-EUBO at 100: −0.56 [−0.79, −0.33], 8/8; at 20: +1.18, 0/8. The crossing pattern belongs to the v2 pair rule, not to the simulator. "The matched PBO closes it" is correct. These are secondary, uncorrected comparisons.
- A user who stops at 20 comparisons is better served by PBO-EUBO than by ours on 7 of 8 problems. That sentence has to accompany S3.

### S4 — outcome duels

- Ours − sim+design: AUC +0.095 [−0.007, +0.197], ours better on 1/8 problems, exact p = 0.078; R10 +0.47, R20 +0.29, R40 +0.12 (1/8, p = 0.016 uncorrected); R100 +0.01; N₁ +2.2 comparisons (0/8 problems).
- **Bit-identity.** 62 of 480 ours runs are bit-identical to the sim+design run of the same task and seed; these are exactly the 62 runs with N_O = 0. The other 418 diverge early (first outcome duel is at human query 0–4 in three quarters of them; 378 pairs differ already at the first checkpoint). So the option is exercised in 87 % of runs.
- **Dose.** N_O mean 3.43, median 2, of 100 (10 runs above 20, maximum 54). 54 % of all outcome duels fall in the first 10 comparisons.
- **Dose–response inside ours (descriptive, not randomised).** Ours − sim+design AUC by N_O: 1–2 → +0.06 ± 0.05 (n = 194); 3–5 → +0.05 ± 0.06 (157); 6–10 → +0.30 ± 0.11 (52); > 10 → +0.47 ± 0.20 (15).
- Reading: S4 is "a small dose, a small early cost, no sign of benefit at any dose"; not "never tried". sim+design is the better of the two variants in this suite (against PBO v2: AUC −0.15 [−0.38, +0.09], 6/8 problems, p = 0.25; early AUC over 10–40 comparisons −0.38 [−0.88, +0.12], 6/8).

### S5 — exact h

- E3: exact h − ours, R100 −0.016 [−0.110, +0.079]; AUC +0.005 [−0.152, +0.163]. The interval is inside ±0.16 s, far inside the 1 s margin. P3's first half is supported.
- **E3b (omitted by the manager).** Ours beats PBO v2 by 2 SE on 6 tasks, exact h on 5; on RE61 chebyshev (ours −0.45 ± 0.15, exact h −0.16 ± 0.17) and RE61 priority (−0.39 ± 0.12 against −0.17 ± 0.13) ours does and exact h does not. Two tasks meets the stated refutation rule for "where exact h does not beat PBO, nothing simulator-based does". Both tasks are one problem and exact h has the same sign there, so I read it as a technical trigger, but it has to be reported as triggered.
- Mechanism check: during the first 40 comparisons ours makes on average 2.3 simulations beyond its initial 2(d + 1) Sobol designs (12.3 at checkpoint 10, 14.6 at checkpoint 40, 28.0 at 100). The simulator is queried mostly after the regret has already been won. Only 23 of 480 runs reach the simulation cap.

### S6 — number of outcomes

- By m (task means of ours − PBO AUC): m = 1 −0.10 (1 task), m = 2 −0.01 (12), m = 3 +0.14 (8), m = 5 −0.55 (3). Task-level Spearman with m +0.09, with λ²/(1 + λ²) −0.15, with d −0.63. Problem-level with m −0.15. No support for "the saving grows with m". Confirmed.
- RE61 (m = 5, d = 3) is understated. All three tasks at ≥ 3 SE (−0.45 ± 0.15, −0.39 ± 0.12, −0.81 ± 0.16); problem-level −0.55 ± 0.08 (Holm p = 0.0002 over 8 problems); AUC of ours 0.79 against 1.34 for PBO v2, i.e. 41 % lower; −2.13 ± 0.43 s at 20 comparisons; N₃ medians 5–10 comparisons earlier on all three tasks and N₁ medians 10 earlier on two. The λ sweep on RE61 chebyshev repeats it in all four arms (−0.73, −0.37, −0.35, −0.35; pooled −0.45 ± 0.16, exact p = 0.02).
- The three RE61 tasks are close to one task (section 4), so "3 tasks" is one problem's worth of evidence. m = 5 and d = 3 cannot be separated.

### S7 — lifted sweep

- D1 reproduces: slope of (PBO v2 − ours+NS, AUC) on log₂ d is +0.146 ± 0.147 on RE37 (6/10 seeds positive, exact p = 0.375) and −0.277 ± 0.423 on RE41 (4/10, p = 0.49). By the pre-registered rule D1 is **refuted** (one of two chains has the opposite sign and none is significant). D2: ours+NS degrades from native d to d = 20 by 2.44 ± 0.25 s (RE37) and 3.52 ± 0.43 s (RE41), both far above the 1 s margin; N₃ median 30 → 60 and 40 → censored. P4's second half is refuted.
- Every method degrades at a similar rate (AUC slope per doubling of d, RE37: ours 1.05, ours+NS 1.04, sim+design 0.91, PBO v2 1.19, exact h 1.32; RE41: 2.22, 2.28, 2.42, 2.00, 2.12). Ten times d initial simulations change nothing (RE37 d = 20: 3.90 → 4.06; RE41: 6.54 → 6.43).
- Control (D3): exact h is not better than PBO v2 at d = 20 (AUC +0.13 ± 0.34 and +0.18 ± 0.37), so by the pre-registered reading no simulation budget could have produced D1. Exact h − ours+NS at d = 20: +0.31 ± 0.40 and −0.15 ± 0.16 (AUC); P3 not refuted.
- **Why the second half of S7 does not follow.**
  1. RE33 is not in this sweep, and the earlier RE33 result was at d = 20 with 10 d simulations and at d = 50. The sweep stops at d = 20.
  2. Power. With 10 seeds, a Holm-significant result in a family of 14 needs all ten per-seed slopes to have the same sign (smallest attainable p = 0.002; 0.002 × 14 = 0.027). Slope SEs are 0.15 (RE37) and 0.42 (RE41); roughly 0.45 and 1.3 s per doubling of d are needed for 80 % power even uncorrected. The RE41 chain could not have detected an effect the size of RE33's (−1.5 to −2.3 s at d = 20–50).
  3. RE37 has the RE33 sign at d = 20: PBO v2 − ours+NS at R100 is +0.60 ± 0.29 (slope +0.31 ± 0.12, exact p = 0.049 uncorrected), PBO v2 − sim+design on AUC +0.59 ± 0.25 (slope +0.28 ± 0.09, p = 0.020 uncorrected). About a third of RE33's effect; not significant after any correction.
  4. On RE41 at d = 20 no method reaches 3 s (R100 3.9–4.5 s, N₃ censored for all): the task is beyond the budget for everyone.
  5. Fit non-convergence is unequal at d ≥ 10: ours+NS 2, 2 (RE37 d = 10, 20) and 5, 4 (RE41) of 10 runs, PBO v2 none. notes/18 asked for results near a decision line at d = 20 to be flagged.
- Supported wording: "in two chains up to d = 20 the gap was not seen to widen; the design could detect only slopes of about half a noise scale per doubling on RE37 and more than one on RE41. The RE33 result is unreplicated, not contradicted."

### S8 — negative regrets

- 97 runs have a negative regret at some checkpoint (76 at the final one), all on the three RE35 breadth tasks, minimum −0.181 s. Plus one run in the replication block (RE35). By method: oracle 52, exact-h variants 34, ours 2, sim+design 5, PBO v2 2, PBO-EUBO 2. The oracle's mean R100 on RE35 is −0.08 s.
- My optimiser beats the cached optimum by **0.173 s (chebyshev), 0.209 s (priority), 0.200 s (target_then_min)**; the new maximiser differs from the cached one by up to 0.8 in one coordinate. The cached point is a different local optimum, not a slightly unconverged one. The best logged design beats it by 0.169, 0.174, 0.181 s. RE35 at λ = 0 (replication block) is not affected.
- Effect of rescoring (add the shift to every RE35 regret): R-metric and AUC paired differences between non-BOPE methods are unchanged. Absolute values rise by 0.17–0.21 s (ours R100 0.61 → 0.78, 0.77 → 0.98, 0.89 → 1.09). **N₁ changes** in 4–10 of 20 seeds per cell, medians move by up to 10 comparisons, censoring rises (e.g. PBO v2 target_then_min 2 → 4), and the ours-vs-PBO N₁ sign count on the chebyshev task goes from 9/5/6 to 7/4/9 (earlier/tie/later). AUC differences against BOPE move by ≈ 0.15–0.2 s through the 10 s cap. "Paired differences are unaffected" is true for regret, false for comparisons-to-target.

## 3. Power and equivalence for "tie"

- **Smallest detectable effect.** The sd of the eight problem-level AUC differences is 0.294 s (SE 0.104). By simulation (normal problem effects with that sd, exact Wilcoxon on 8 units), power is 0.47 at 0.25 s, 0.62 at 0.30, 0.76 at 0.35, 0.86 at 0.40, 0.92 at 0.45. So **80 % power at about 0.37 s of AUC** (two-sided α = 0.05, the level T2 is tested at once T1 has passed; about 0.42 s at α = 0.025). PBO v2's mean AUC is 1.60 s, so this is a 23 % reduction. The E1 estimates that motivated P2 were 0.44–0.60 s, which the design could have detected had they held on every problem.
- **Equivalence.** Two one-sided tests at 5 % (90 % interval −0.247 to +0.147): ours and PBO v2 are equivalent on the mean problem-level AUC within **±0.25 s** (16 % of PBO's AUC). At 100 comparisons within ±0.13 s. At 20 comparisons only within ±0.89 s (95 % interval −1.02 to +0.37): an average advantage of up to one noise scale at 20 comparisons is not excluded. At 40: ±0.37 s.
- "The interval excludes an advantage larger than ≈ 0.3 s" is correct for the average AUC and should not be read as a statement about any one problem (section 2, S2) or about the early budget.

## 4. Task-construction checks

### Ceiling effect

Mean regret over problems by checkpoint (10, 20, …, 100):

| method | 10 | 20 | 30 | 40 | 50 | 60 | 80 | 100 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ours | 6.17 | 3.90 | 2.11 | 1.00 | 0.69 | 0.55 | 0.46 | 0.44 |
| sim+design | 5.70 | 3.61 | 1.88 | 0.89 | 0.65 | 0.54 | 0.48 | 0.43 |
| PBO v2 | 6.04 | 4.22 | 2.21 | 1.12 | 0.74 | 0.54 | 0.43 | 0.38 |
| PBO-EUBO | 4.92 | 3.04 | 2.02 | 1.51 | 1.30 | 1.19 | 1.00 | 0.94 |
| oracle | 0.38 | 0.13 | 0.07 | 0.05 | 0.04 | 0.03 | 0.02 | 0.01 |

- Share of runs at or below 1 s: ours 34 % at 30, 59 % at 40, 75 % at 50, 84 % at 60, 89 % at 100; PBO v2 28, 57, 72, 82, 90 %. At or below 3 s: 93 % (ours) and 91 % (PBO v2) at 40.
- The mean regret of both ours and PBO v2 is below 1 s by 40 comparisons on 9 of 24 tasks, by 50 on 15, by 60 on 20. So not "everyone at the floor by 40", but nearly everyone by 60, and the floor is 0.3–0.4 s (median 0.3), below what the simulated human can resolve.
- Consequence: from 60 comparisons on, the comparison carries no information (ours − PBO v2 over checkpoints 50–100: +0.02 [−0.10, +0.14]). Six of the ten AUC checkpoints sit in that range and dilute the primary metric. **The informative window is 10–40 comparisons.** There: early AUC (checkpoints 10–40) −0.16 [−0.67, +0.35], 4/8 problems, exact p = 0.84; R20 −0.33 [−1.02, +0.37], 5/8, p = 0.31; R40 −0.12 [−0.43, +0.19], 6/8, p = 0.55; N₁ earlier/tie/later over 480 seed pairs 200/108/172. Still a tie on average, with an interval twice as wide, and with the same two problems carrying the negative side (early AUC: RE61 −1.38, RE33 −0.70; RE35 +0.39, RE42 +0.35).
- N₃ is at 10–40 comparisons for every non-BOPE cell; as notes/18 feared it has two or three usable values and cannot separate methods.

### Near-duplicate tasks

Tasks of one problem share h and (for bump) a, and differ in g and λ. Measured on 8,192 Sobol designs: Spearman correlation of U between two tasks of a problem is 0.41–0.99 (median about 0.86), and in 8 pairs the optimum of one task has a regret of at most 0.3 s under the other (RE33 chebyshev/target, RE34 chebyshev/priority and priority/target, RE35 chebyshev/priority — the same point, 0.0 s, RE37 chebyshev/target, RE41 chebyshev/target, RE42 priority-bump/target-bump, RE61 chebyshev/priority). The intraclass correlation of the task-level ours − PBO difference within problem is 0.42, an effective 13 tasks out of 24. The project's choice of the problem as the unit is right and the tests are not inflated; counts such as "24/24 tasks" or "3 RE61 tasks" are.

### Ground truth

- **U recomputed independently** (my own code for g, bump, held-back, normalisation and lifting, from raw bocode outputs; only the cached percentile ranges and c_a are read): all 56,400 logged recommendations in all six blocks agree with the logged U and regret to 2e-14 s.
- **Simulated human.** For 28,473 design duels and 9,927 outcome duels (seeds 0–3, four methods, all breadth tasks) the logged label frequencies match sigmoid((U₁ − U₂)/s) (resp. g for outcome duels) in every probability bin to within 0.025.
- **Optima.** Best logged design (recommendations, duel designs, simulated designs, all blocks) against the cached optimum: beaten only on the three RE35 tasks. My own optimiser (Sobol screen, 12 starts including the cached optimum and the best logged design, bounded L-BFGS-B, Nelder–Mead polish): see the status line at the end of this section.
- **Corners.** Share of recommendations at a cube vertex at 100 comparisons: 0.000 for every method except BOPE (0.342); at 20 comparisons at most 0.017 (PBO v2). Best-corner regret from the logs equals the screening table for all 24 tasks (3.9–22.2 s). No corner artefact in the breadth block. The λ = 0 tasks of the replication block do have corner optima (best corner 0.0, 1.2, 1.2 s on RE35, RE41, RE42; 11.0 s on RE61), as notes/18 says.
- **Model fits.** 178 of 3,840 breadth runs have at least one non-converged hyperparameter start (the report says 177), none for PBO v2, 31 for ours, 44–50 for the sim+design variants, concentrated on RE42 and RE41. Dropping ours' 31 runs leaves T2 unchanged (−0.051, p = 0.945). One PBO-EUBO run logs `map_failed` (RE37 target_then_min seed 1). 38 self-duels, all in exact-h variants.

- **Own optimiser, all 51 distinct task keys of the six blocks** (`gt2.out`): the cached optimum is beaten on the three RE35 breadth tasks (+0.173, +0.209, +0.200 s) and, marginally, on RE42 chebyshev held-back (+0.013 s, just over the 0.01 s tolerance of screening rule 5; no logged design beats it). On the other 47 keys, including the λ, d_a and λ = 0 arms, nothing better than the cached value was found (|difference| < 1e-4 s). Limits of this check: the cached optimum is one of my 12 starts, and at lifted d = 10 and 20 ten Sobol starts are a weak search, so for the four lifted keys this is a consistency check rather than an independent one.

## 5. The sweeps and the replication block against their predictions

Sweep inference is per chain over 10 seeds; Holm over the 14 pre-registered tests. A Holm-significant chain needs 10 of 10 seeds with the same slope sign.

### B — λ sweep (RE61 chebyshev, RE41 chebyshev, RE42 target_then_min; λ = ¼, ½, 1, 2 × matched)

| test | chain | slope ± SE | seeds with predicted sign | exact p | Holm |
| --- | --- | --- | --- | --- | --- |
| B1 (saving shrinks with λ; predicted +) | RE61 | +0.117 ± 0.094 | 7/10 | 0.49 | 1.0 |
| | RE41 | +0.259 ± 0.150 | 6/10 | 0.19 | 1.0 |
| | RE42 | +0.046 ± 0.084 | 5/10 | 0.85 | 1.0 |
| B2 (gain over BOPE grows with λ; predicted −) | RE61 | −7.80 ± 0.54 | 10/10 | 0.002 | 0.027 |
| | RE41 | −6.35 ± 0.22 | 10/10 | 0.002 | 0.027 |
| | RE42 | −17.2 ± 2.8 | 10/10 | 0.002 | 0.027 |

- **B2 / P1 dose–response: supported.** Ours − BOPE at R100 goes −0.7, −3.2, −9.9, −24.4 (RE61); −0.7, −3.2, −8.1, −20.2 (RE41); −6.6, −14.0, −29.0, −58.9 (RE42), tracking the cost of ignoring a (≈ 1, 4, 10, 23 s) on the first two. On RE42 BOPE ends 5–37 s above the cost of ignoring a at every arm, so the slope there is partly BOPE not settling. At ×2 ours beats BOPE by more than 2 SE in all three chains.
- **B1 / P2 dose–response: undecided by the pre-registered rule.** Predicted sign in 3/3 chains, none significant; the mean slope over chains is +0.14 with SE 0.065, about 2 SE from zero, so neither "supported" nor "refuted". The saving at ×¼ exceeds that at ×2 in 3/3 chains (−0.73 vs −0.35; −0.49 vs +0.21; −0.11 vs +0.16) and the relative saving agrees in sign (48 → 24 %; 21 → −7 %; 5 → −6 %). The only arm where the saving is clear of zero is RE61 at ×¼ (−0.73 ± 0.22). Exploratory: pooled over 30 seed-slopes p = 0.11 for ours, 0.011 for sim+design (slopes +0.09, +0.27, +0.20).
- At ×¼, where ignoring a costs about 1 s, BOPE is a real competitor: on RE41 ours is behind BOPE at 20 comparisons by 2.1 ± 0.5 s and level on AUC (+0.26 ± 0.29), ahead only at 100 (−0.65 ± 0.37).

### C — d_a = 1..4 at matched cost (RE37, RE41, RE34 chebyshev)

| test | chain | slope ± SE | seeds with predicted sign | exact p | Holm |
| --- | --- | --- | --- | --- | --- |
| C1 (ours' AUC grows with d_a; predicted +) | RE37 | +0.170 ± 0.067 | 8/10 | 0.049 | 0.44 |
| | RE41 | +0.256 ± 0.098 | 8/10 | 0.027 | 0.27 |
| | RE34 | +0.090 ± 0.067 | 6/10 | 0.28 | 1.0 |
| C3 (saving shrinks with d_a; predicted +) | RE37 | −0.136 ± 0.067 | 3/10 | 0.13 | 1.0 |
| | RE41 | +0.228 ± 0.097 | 8/10 | 0.020 | 0.21 |
| | RE34 | −0.030 ± 0.091 | 6/10 | 0.85 | 1.0 |

- **C1 / P4 first half: undecided by the rule** (3/3 signs as predicted, no chain Holm-significant; mean slope +0.17 per coordinate with SE 0.045). Exploratory pooled test over 30 seed-slopes p = 0.001. The exact-h variant rises at the same rate (+0.14, +0.20, +0.19; pooled p = 0.002), so the growth is not the outcome model's. PBO v2 rises as well (+0.31, +0.03, +0.12). The effect is small: ours' AUC goes from 0.77 to 1.29 (RE37), 2.49 to 3.24 (RE41), 1.40 to 1.55 (RE34) between d_a = 1 and 4; N₃ medians stay at 20–40 in every arm. This is the floor that caveat (ii) of notes/18 anticipated.
- **C3 / P2: refuted by the rule** (two of three chains have the opposite sign). On RE37 the saving grows with d_a (−0.24, −0.54, −0.58, −0.68).
- Not pre-registered but relevant to S2: pooled over the four arms, ours − PBO v2 is −0.51 ± 0.14 on the RE37 chain (exact p = 0.004), −0.20 ± 0.18 on RE41, +0.16 ± 0.12 on RE34; sim+design − PBO v2 is −0.67 ± 0.12 (p = 0.002), −0.49 ± 0.16 (p = 0.020), +0.12 ± 0.10.

### D — lifted d (section 2, S7)

D1 refuted by the rule; D2 fails the 1 s margin in both chains; P3 not refuted; the control (exact h vs PBO v2 at d = 20) says the failure belongs to P4, as notes/18 expected.

### E — replication block: does the restricted Thompson-sampling PBO plateau?

Pre-registered reading of "plateau": R100 above 3 s while PBO v2 is below 1 s, or a fall of less than 20 % between 40 and 100 comparisons while still above 3 s.

| task | λ | restricted TS, R40 → R100 | PBO v2 R100 | restricted − PBO v2, R100 | restricted − PBO v2, AUC | plateau |
| --- | --- | --- | --- | --- | --- | --- |
| RE41 chebyshev | 0 | 2.55 → 1.95 | 0.52 | +1.42 ± 0.32 | +1.10 ± 0.53 | no |
| | 5.2 | 4.63 → 1.42 | 0.86 | +0.55 ± 0.37 | +1.11 ± 0.35 | no |
| RE42 target_then_min | 0 | 2.98 → 1.25 | 0.84 | +0.41 ± 0.36 | +0.70 ± 0.50 | no |
| | 1.3 | 5.19 → 0.66 | 0.52 | +0.14 ± 0.15 | +1.40 ± 0.44 | no |
| RE61 chebyshev | 0 | 1.63 → 0.88 | 0.26 | +0.61 ± 0.20 | +0.19 ± 0.33 | no |
| | 2.76 | 0.88 → 0.39 | 0.08 | +0.31 ± 0.08 | −0.10 ± 0.17 | no |
| RE35 chebyshev | 0 | 0.80 → 0.12 | 0.37 | −0.25 ± 0.17 | +0.08 ± 0.21 | no |
| | 1.09 | 1.85 → 1.04 | 0.70 | +0.34 ± 0.20 | +0.69 ± 0.20 | no |

- **No plateau in any of the 8 cells, under either recommendation rule** (restricted to evaluated designs, or the free posterior-mean maximiser, which differs by at most 0.3 s at 100). The restricted PBO is slower than the matched PBO (AUC +0.7 to +1.4 s in 5 of 8 cells; R100 worse in 7 of 8, by more than 2 SE in 3) and keeps improving to 100 comparisons. The nearest thing to a plateau is RE41 at λ = 0: flat at about 2 s from 60 comparisons (2.17 → 1.95) while PBO v2 is at 0.5 s; it is below the 3 s line.
- At the matched λ the restricted PBO beats BOPE by 7.9 to 28.6 s in 10/10 seeds on every task.
- At λ = 0 (BOPE's setting) BOPE is ahead of every preference-only method early and level or ahead late: BOPE's R100 is 0.29, 0.93, 0.22, 0.03 s; restricted TS is behind it by +1.66 ± 0.40, +0.33 ± 0.28, +0.66 ± 0.22, +0.09 ± 0.06 at 100 and by 0.7–2.4 s of AUC. So the BOPE paper's ordering (BOPE ahead of PBO when nothing is unmeasured) is reproduced; its picture of a PBO that stops improving is not. This arm replicates one sentence of a description with five guesses (notes/18, section E); the evaluated set here grows to 58–66 designs, one per two comparisons.
- **At λ = 0 ours is also behind BOPE** on all four tasks: AUC +1.00 ± 0.15, +0.90 ± 0.20, +0.84 ± 0.29, +0.62 ± 0.11; at 20 comparisons +2.7, +2.8, +5.4 (± 3.1), +1.2 s; at 100 +0.10, +0.10, +0.29, +0.28. And ours − PBO v2 at λ = 0 is −0.34 ± 0.34, −0.03 ± 0.31, 0.00 ± 0.34, −0.01 ± 0.12 (AUC). With nothing unmeasured — where the simulator should be worth most — ours behaves like the preference-only method and not like BOPE. Three of these four tasks have corner optima and fail screening by construction; RE61 does not.
- The shared methods at the matched λ are the breadth runs (seeds 0–9, suite hash); the λ = 0 runs of ours, PBO v2, PBO-EUBO and BOPE carry the suite hash.

## 6. Other things that look wrong or deserve a line

1. **RE35 cached optimum** (S8): a local optimum; three breadth tasks passed a screening rule they fail.
2. **Simulation use.** Ours' adaptive rule buys 2–3 simulations in the first 40 comparisons. Combined with exact h being no better, the honest description of `ours_v2_beta1` at native d is "PBO v2 with 8–16 initial simulations and two outcome duels".
3. **Reporting.** The breadth report has no section 5 and no P1 magnitude count; the sweeps report carries the meaningless breadth-family line and the double-counted hash.
4. **BOPE above its matched cost** on 3 breadth tasks and on the whole RE42 λ chain. Not a bug that I can identify (BOPE at λ = 0 on RE42 ends at 0.93 s, so it is within about 1 s of the g∘h optimum; designs that close in g∘h can be 20–50 s apart in U at these λ). It means "BOPE's regret = the cost of ignoring a" is loose wherever g∘h is flat near its maximum.
5. No bug found in scoring, budgets, seeds, the simulated human, or the project's statistics.

## 7. Closing statements

**Strongest claim the data support (ours vs matched preference-only BO).** Averaged over eight problems at native dimension 3–7, with the unmeasured part costing 10 noise scales, the simulator-assisted method and the matched preference-only method are equivalent within ±0.25 s on the whole-curve metric (two one-sided tests at 5 %; 16 % of the baseline's value) and within ±0.13 s at 100 comparisons. The average hides real differences between problems (sd ≈ 0.3 s): the simulator-assisted method is ahead on two problems — RE61 (d = 3; −0.55 ± 0.08 s, −2.1 s at 20 comparisons) and RE33 (d = 4; −0.45 ± 0.06 s), both surviving Holm over problems — level on RE21 and RE37 (d = 4; −0.10 and +0.05 s), and nominally behind by 0.14–0.20 s on the four problems with d ≥ 5. The design had 80 % power only for an average effect of about 0.37 s.

**Regime worth a targeted follow-up.** Low design dimension (d ≤ 4) with a small weight on the unmeasured part, in the first 10–40 comparisons: RE61 at every λ (largest at ¼ of the matched λ: −0.73 ± 0.22 s, 48 % lower AUC), RE33 at λ = 0.36–0.82, and RE37 with a on coordinates 1–3 at λ ≈ 0.8 (block C: −0.51 ± 0.14 s over four arms) against nothing on RE37 at λ = 2–4. Suggested test: those three problems plus one d ≥ 5 control, λ ∈ {¼, ½, 1} × matched, 20–30 seeds, checkpoints every 5 comparisons to 60, primary metric the AUC over 10–40 comparisons, sim+design as the method (it is the better variant), problem × λ as pre-registered strata. The correlation with d (ρ = 0.88 over eight problems) is post hoc and confounded with the problem; it is a hypothesis, not a result.

**The most damaging true sentence a referee could write.** "On its pre-registered primary comparison the proposed method is indistinguishable from a preference-only optimiser that never touches the simulator (difference −0.05 s, 95 % CI −0.30 to +0.20, p = 0.95, three of eight problems in its favour); giving it the exact outcome function changes nothing, it buys two to three simulations and two outcome comparisons during the forty comparisons in which the regret is won, and when nothing is unmeasured it trails BOPE on all four tasks tried — so its entire advantage over BOPE comes from asking design comparisons, which the simulator-free baseline does equally well."

## 8. Files

`analysis_suite_review/`: `load.py` (raw logs → `runs.pkl`), `common.py` (metrics, exact Wilcoxon, Holm), `a1.py` (completeness), `a2.py` (cross-problem statistics; `breadth_cross_problem.csv`), `a3.py` (per-task tests with Holm; `pertask_*.csv`), `a4.py` (curves, ceiling, early budget), `a5.py` (budgets, bit-identity, corners), `a6.py` (fit status, P1 magnitude), `a7.py` (covariates, per-problem tests, power, equivalence, outcome-duel dose), `a8.py` (near-duplicates), `a9.py` (diff against `paired.csv` / `cross_task.csv`), `a10.py`, `a11.py` (RE35 rescoring, sensitivity), `s1.py`–`s3.py` (sweeps; `sweep_tests.csv`), `r1.py` (replication block), `gt.py`, `gt1.py` (independent U at all logged designs; `gt_logged_best.json`), `gt2.py` (own optimiser; `gt2.out`, `gt_own_opt.json`), `gt3.py` (simulated-human calibration).

One process note: my first two ground-truth scripts (`gt1.py` and the first launch of `gt2.py`) ran with torch's default thread count for a few minutes each on the login node, above the one-thread limit; the optimiser was restarted single-threaded.
