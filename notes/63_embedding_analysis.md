# 63 — Embedding block (v7): independent analysis against the frozen pre-registration notes/62 (2026-12-01)

Analyst: independent (did not build the arms). This analysis follows notes/62 only. Script: `analysis/analyse_embed.py`. It
reads the JSON logs directly. Output: `analysis/embed_out/analyse_embed.out`, which holds every number quoted here, plus
`runs_embed.csv`, `S4_cells.csv` and `verdicts.json`. I made no edits to code, snapshots or results, ran no method runs and
contacted nobody.

Regret is in noise scales s at 100 comparisons, seeds 0–9, mean ± SE. The pooled statistic is the per-seed mean over RE34,
RE35, RE41, RE42 and RE61 at d = 50. Tests are exact Wilcoxon signed-rank over 10 seeds, with Holm adjustment over the five
problems. Intervals are 95 % seed-bootstrap intervals (10,000 resamples, `default_rng(0)`). Not yet adversarially reviewed
(notes/62 §7 requires a review).

> **Reference statement (mandatory):** "The oracle arms use the task's ground-truth lift matrix A in pbo_v3's kernel. They
> show what this preference-only BO loop achieves when told the exact relevant linear subspace. They are a reference, not a
> competing method and not a formal upper bound."
>
> **Information asymmetry (mandatory):**
> - The oracle is told 𝒥 and the exact A, at no simulation cost.
> - Our method is told 𝒥 and runs ≈ 150 simulations of h at d = 50. Recomputed from the logs: ours_v3_knownS mean 149.5,
>   range 137–152; PM-PBO-SD 150.6, range 144–152. From these simulations, A and h0 are both identifiable.
> - Our method also models g in outcome space.

## 1. Integrity
- **Pre-registration.** sha256 of notes/62 = `82776b1a…225239c`, equal to `62_prereg_embedding_FROZEN.sha256`.
- **Hashes.** Task files: E1 `ec535706ac6758aa`, E2 `ce138cec10d1ee43`, both as in notes/62 §3. `hesbo_floor.py`:
  `dd3bc315c3e9609e`, as in §4a.
- **Tasks ↔ logs.**
  - 800 task lines, 0 duplicates. There are 800 logs: 0 missing, 0 multiple, 0 stray.
  - Per arm: oracleA_knownS 170, oracleA 170, embedG_knownS 230, embedG 230.
  - Every log has code `b71bd8bcdfc23a1b`, budget 100 and 10 checkpoints ending at 100. fit_failures = 0.
  - Every E-line equals a K1 `pbo_v3_knownS` line once `--method` and `--out` are removed.
- **Comparison arms.** 1,380 logs from `v5_heldout_knownS` (6 arms × 23 cells × seeds 0–9), all with code
  `e450d3c649c72ddc`. The baselines and K7 directories are not needed by any registered test and were not used.
- **Pairing.** Across all 2,180 logs, every cell has the same values of u_opt, s, x_opt, d, lift_seed, a_coords and
  target_err, and these equal the `frozen_heldout.json` values (u_opt, s, d). Problems found: 0.
- **Rescoring.** Every final x_rec was rescored with the frozen v7 task code. The maximum difference from the logged
  regret is 0.0 s.
- **RE35-native correction (notes/30).** Rescoring adds +0.0943 s to every regret in that cell (g∘h part −0.007, a part
  +0.102). It affects only the descriptive S4 row for RE35 native, not d = 50.

## 2. Primary and secondary tests

| Test | Pooled mean ± SE | Seeds > 0 | One-sided p | 95 % CI | Per problem (mean; Holm p for > 0) | Verdict |
| --- | --- | --- | --- | --- | --- | --- |
| **P1** D₁ = oracleA_knownS − ours_v3_knownS | **+0.619 ± 0.162** | 9/10 | **0.0020** (> 0) | [+0.33, +0.93] | RE34 +0.22 (0.92); RE35 +0.09 (0.56); RE41 +1.98 (0.005); RE42 −0.05 (0.92); RE61 +0.86 (0.005) | **Outcome A** |
| **P2** D₂ = oracleA_knownS − PM-PBO-SD | **+0.596 ± 0.150** | 9/10 | **0.0020** | [+0.32, +0.88] | RE34 +0.33; RE35 +0.11; RE41 +1.90 (0.005); RE42 −0.03; RE61 +0.68 (0.098) | **Outcome A** |
| **P3** D₃ = pbo_v3_knownS − oracleA_knownS | **+4.08 ± 0.15** | 10/10 | 0.0010 | [+3.78, +4.35] | all 5 positive, Holm 0.005 each | **G = 0.868, CI [0.805, 0.927] → Supported** |
| **S1** embedG_knownS − pbo_v3_knownS | **+4.69 ± 0.92** | 10/10 | 0.0010 (> 0) | [+3.16, +6.61] | all 5 worse, Holm ≤ 0.0098 | **Worse** |

- **P1 rule check.**
  - A requires three things, and all hold: one-sided p = 0.002 ≤ 0.05; mean = 0.62 ≥ 0.25; D₁ > 0 in 4/5 problems
    (≥ 3), where the four are RE34, RE35, RE41 and RE61.
  - C is not met: p(D₁ < 0) = 0.999.
  - **P1 = A: PASS for the prediction "D₁ > 0 pooled".** The prediction "oracle about 1 s" also holds: the oracle's
    pooled regret is 1.25 ± 0.12 s.
- **P2 rule check.** p = 0.002, mean 0.60, and D₂ > 0 in 4/5 problems, so the outcome is **A**.
- **P3.**
  - Pooled means: pbo_v3_knownS 5.33, oracleA_knownS 1.25, ours 0.63.
  - The bootstrap lower limit of G is 0.805 ≥ 0.5, so P3 is **Supported**.
  - The prediction "G between 0.6 and 0.95" is met.
  - Per problem, G is 0.96 (RE34), 0.98 (RE35), 0.61 (RE41), 1.01 (RE42) and 0.71 (RE61).
- **S1.** One-sided p = 0.001 for S1 > 0, so the outcome is "Worse". The prediction "S1 > 0" is met.
  - At the 100-comparison checkpoint at d = 50, embedG_knownS has median share_A **0.103** (range 0.011–0.259).
  - This is ≤ 2 × 0.2, so the mechanism clause is included (see anomaly 2).

### S2 (not told 𝒥, d = 50, descriptive)

| Difference | Mean ± SE | Seeds > 0 | 95 % CI |
| --- | --- | --- | --- |
| oracleA − ours_v3 | +0.46 ± 0.32 | 7/10 | [−0.16, +1.06] |
| oracleA − sim_design_composite_v3 | −0.08 ± 0.19 | 5/10 | [−0.43, +0.28] |
| pbo_v3 − oracleA | +1.62 ± 0.28 | 10/10 | [+1.08, +2.13] |
| embedG − pbo_v3 | +16.0 ± 2.0 | 10/10 | [+12.6, +20.0] |

Pooled regrets: oracleA 4.29, ours_v3 3.83, sim_design_composite_v3 4.37, pbo_v3 5.91, embedG 21.9.

### S3 (slope of D₁ on log d, lifted cells, descriptive)
- Pooled over the five dimension-test problems: **+0.03 ± 0.14 s per unit log d** (6/10 seeds positive, two-sided
  p = 0.92). This is flat.
- Per problem:

| Problem | Slope (s per unit log d) |
| --- | --- |
| RE33 (d = 10, 20) | −0.50 ± 0.55 |
| RE34 | +0.00 ± 0.38 |
| RE35 | −0.32 ± 0.19 |
| RE41 | +0.92 ± 0.42 |
| RE42 | −0.74 ± 0.29 |
| RE61 | +0.31 ± 0.26 |

- D₁ is positive at every d = 10 and d = 20 cell: +0.00 to +1.14.

### S4 (per cell)
The full table, with mean ± SE = g∘h + a for every v7 arm and the comparison arms in all 23 cells, is in
`analysis/embed_out/S4_cells.csv` and in the `.out` file. Highlights:
- **The oracle is non-monotone in d on RE41.** Its regret is 0.78 at d = 10, 0.45 at d = 20 and **2.28 ± 0.53** at d = 50.
  Per-seed values at d = 50: 1.65, 2.39, 2.47, 1.33, 2.18, 0.99, 5.94, 1.04, 0.55, 4.25. Almost all of it is in the g∘h
  part.
- **embedG not told 𝒥 is worst in nearly every cell.** Most of its regret is in the a part (up to 24.9 s).
- **Fit status (all fits, all runs):**

| Arm | Fits not "ok" | Detail |
| --- | --- | --- |
| oracleA_knownS | 2 / 34,000 | ABNORMAL |
| oracleA | 1 / 34,000 | at the iteration limit |
| embedG_knownS | 2,431 / 69,000 (3.5 %) | at the iteration limit |
| embedG | 13 / 69,000 | at the iteration limit |

- **share_A medians.**
  - Both oracle arms: 1.000 at every d.
  - embedG_knownS: 0.67, 0.28 and 0.10 at d = 10, 20 and 50.
  - embedG: 0.55, 0.26 and 0.09.

### S5 — HeSBO subspace floor (descriptive)
- 150/150 rows. u_opt equals the frozen d = 50 value in every cell, and g∘h + a = floor to within 2e-15.

| d_e | Median floor (all 50 cell-seeds) | Per-cell median range | Cell-seeds with floor > ours' cell mean | Cell-seeds with floor > PM-PBO-SD mean | Cells with ≥ 8/10 |
| --- | --- | --- | --- | --- | --- |
| **10 (primary)** | **5.81 s** | 4.05 (RE35) – 6.99 (RE42); overall min 2.84 | **50/50** | 50/50 | 5/5 |
| 5 | 7.05 s | 5.45 – 8.81 | 50/50 | 50/50 | 5/5 |
| 20 | 4.08 s | 2.52 – 5.49; overall min 1.03 | 50/50 | 50/50 | 5/5 |

The floor is almost entirely in the g∘h part (a ≤ 0.24 s). The d_e = 10 rule ("≥ 8/10 seeds in ≥ 4/5 cells") is met, so
the first sentence applies.

## 3. Selected pre-written sentences (verbatim; numbers filled)
**P1 (headline) — Outcome A:**
> "Preference-only BO told 𝒥 and the true lift matrix (which no method observes; our method instead runs [150]
> simulations of h) ends [0.62] ± [0.16] noise scales behind PM-PBO at d = 50 ([4]/5 problems, p = [0.002]). The true
> linear subspace closes [0.87] of the gap. The remainder reflects what the simulations give beyond the subspace (the
> non-linear map h0 and modelling g in outcome space), together with every other difference between the two methods."

**P2 — Outcome A:**
> "Preference-only BO told 𝒥 and the true lift matrix (which no method observes; PM-PBO-SD instead runs [151]
> simulations of h) ends [0.60] ± [0.15] noise scales behind PM-PBO-SD at d = 50 ([4]/5 problems, p = [0.002])."

**P3 — Supported:**
> "Giving PBO the true linear subspace reduces its d = 50 regret from [5.33] to [1.25] (share of the gap to PM-PBO
> closed: [0.87], 95 % CI [0.80, 0.93])."

**S1 — Worse, with the mechanism clause and the mandatory disclosure:**
> "A learned rank-10 linear-embedding PBO (MAP, Gaussian prior on the projection) was worse than ARD-PBO by [4.69]."
> "in the held-out runs the fitted metric's share in the lift subspace stayed at chance (median share_A [0.10] vs [0.2])"
> "this arm failed its development sanity check (worse than ARD-PBO on the development task); it is a documented MAP
> failure, not a tuned embedding baseline"

It goes in an appendix row only (notes/62 §5).

**S5 (d_e = 10) — first branch:**
> "A random HeSBO subspace of dimension 10 does not contain a design within ours' regret in [50]/50 cell-seeds (median
> floor [5.81] s). Embedded-search PBO with d_e = 10 cannot match our method on these tasks, whatever its model."

**Scope qualifier (mandatory with any embedding statement):**
> "Nothing about methods that search in a random or learned low-dimensional subspace (REMBO, HeSBO, ALEBO, BAxUS), about
> fully Bayesian embedding models, about non-linear embeddings, or about problems other than the lift. SAAS-type axis
> sparsity was not run; notes/58a §4.4 argues it cannot lower g∘h's dimension here, because every variable carries 1/3–3 ×
> its group's mean weight."

## 4. Anomalies and caveats
1. **P1 is carried by two problems.**
   - Per problem, only RE41 (+1.98) and RE61 (+0.86) are significant after Holm. RE34 (+0.22, 4/10 seeds) and RE35
     (+0.09) are positive by small amounts, and RE42 is −0.05.
   - Exploratory leave-one-out: dropping RE41 gives +0.28 ± 0.16, one-sided p = 0.080. That would fail Outcome A on its
     p-value; the mean is still ≥ 0.25.
   - The headline is A as registered, but "4/5 problems" overstates how uniform the result is.
   - The RE41 d = 50 oracle is non-monotone: 2.28 s against 0.45 s at d = 20. 14/50 oracle runs at d = 50 exceed 1.5 s,
     against 3/50 for ours. Two seeds are above 4 s. I did not diagnose the cause.
2. **The share_A reference value is inconsistent.**
   - notes/62 gives the reference as "rank/D = 0.2", which is the embedding rank 10 / 50.
   - The code (`embed.py` l. 253–277) defines chance for a random metric as rank(A)/D = d0/D. The logged value at
     d = 50 is 0.06–0.14.
   - The held-out median of 0.103 is at the logged chance level, and is half of the registered 0.2.
   - The clause condition (≤ 0.4) holds under either reading. The filled clause "0.10 vs 0.2" reads as below chance.
     Suggested wording, to be decided by the reviewer, not by me: "vs [d0/D ≈ 0.1]".
3. **embedG_knownS fits.** 3.5 % of embedG_knownS fits stop at the iteration limit, against ≤ 0.01 % for the other arms.
   As pre-registered, these are reported, not filtered.
4. **S5 floor is a lower bound only if the optimisation is global.**
   - The floor is a lower bound on in-subspace regret only if the Sobol + L-BFGS maximisation finds the subspace maximum.
     A missed optimum would overstate the floor.
   - The margin is large: the minimum d_e = 10 floor is 2.84 s, against ours' largest cell mean of 1.38 s.
   - The floor uses one random sketch per seed. "Whatever its model" holds only for search restricted to such a sketch.
5. **The task-file hashes differ from notes/61.** The hashes match notes/62 (ec535706… / ce138cec…), not the prefixes
   quoted in notes/61 (1b3fd7c5 / 7a5aa52f). This is consistent with the disclosed one-time regeneration before freezing
   (notes/62 §6).
6. **N in the P1 sentence.** I filled N with 150: the log mean is 149.5, range 137–152. For P2, N = 151 (mean 150.6).

## 5. Exploratory (not pre-registered)
- **Value of telling 𝒥 given A** (oracleA − oracleA_knownS): +3.05 ± 0.29 s, 10/10 seeds, all 5 problems.
  - Knowing 𝒥 is worth more to the oracle than the remaining oracle-vs-ours gap.
  - The oracle not told 𝒥 is level with sim_design_composite_v3 not told 𝒥 (S2: −0.08).
- **embedG − embedG_knownS:** +11.9 ± 2.4 s.
- **oracleA_knownS − sim_design_composite_v3 (not told 𝒥):** −3.13 ± 0.31 s. The oracle told 𝒥 beats our simulator
  ablation when that ablation is not told 𝒥.
