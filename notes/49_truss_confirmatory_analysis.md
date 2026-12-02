# 49 — Truss confirmatory block: analysis by the frozen pre-registration (2026-12-01)

Independent analyst. Analysis exactly as in notes/47 (FROZEN). Screening record: notes/48. Analysis only: no runs, no
code changes, nothing deleted.

## 0. Integrity
- notes/47 sha256 = `d2681f8ddf67205c2079c1d5e8245037cb62a1c9c6c80cebde3cedb9dd882384`, the value in
  `notes/47_prereg_truss_confirmatory_FROZEN.sha256`. **Match.**
- Analysis script `analysis/analyse_truss_conf.py`, sha256
  `6a95c270a8e1ae2208a8edab58ede78e643907c36c2a5d119edc7555233d7f14`. It was written after only the JSON key schema
  and file names had been looked at (no values), and run once on the complete set. Output:
  `analysis/truss_conf_out/analysis.out` (stderr is empty). Reads JSONs directly. scipy 1.18.1, numpy 2.5.5.
- Results: 720/720 files; 6 cells × 6 arms × seeds 10–29. **All 720 are valid**: code_version 9f44b6cd13255cf5,
  budget 100, last checkpoint n_human = 100, CLI method and seed match, final.regret equals the checkpoint-100 regret.
- N_O = 0 in every run of the five arms that take no outcome comparisons (`sdc`, `sdc_knownS`, `pbo_v3`,
  `pbo_v2_beta1`, `pbo_v3_knownS`). No test-arm run is void. `ours_v3_knownS` asks outcome comparisons as intended
  (N_O up to 50).
- **Missing data:** no seed is dropped from the primary or from S1 (20/20 each). The primary is not "incomplete".
- **Optimum and s:** within each cell `u_opt` and `noise_scale_s` take one value across all 120 runs (all arms). Each
  `u_opt` equals the working copy's `optima.json`, and each s equals `task_stats.json` and the screening row. The
  cube-centre regret used for capping comes from the screening rows: notes/48 / `screen_rows.json` for the H cells, and
  `screening_bopeprobs/rows_C1.json` and `rows_C2.json` (same code hash) for the R cells.

Regret is final.regret / noise_scale_s, in units of s, as logged. Δ > 0 means the test arm is better.
`sdc` = `sim_design_composite_v3`.

## 1. Registered primary (n = 100, K = 6, 20 seeds)

| quantity | mean ± SE | t 95 % | HL [exact 95 %] | seeds > 0 | exact one-sided Wilcoxon p |
| --- | --- | --- | --- | --- | --- |
| P1 = pbo_v3 − sdc | **+1.98 ± 0.29** | [+1.38, +2.59] | +1.91 [+1.28, +2.61] | 20/20 | 9.5e-7 |
| P2 = pbo_v2_beta1 − sdc | **+0.94 ± 0.27** | [+0.37, +1.51] | +0.91 [+0.33, +1.49] | 15/20 | 0.00136 |

Primary p = max = 0.00136. Holm over {primary, S1}: primary adjusted p = **0.0027**; S1 adjusted p = **0.088**.

| criterion | value | verdict |
| --- | --- | --- |
| 1. Holm p ≤ 0.05 and mean P1 ≥ 0.5 | 0.0027; +1.98 | **PASS** |
| 2. Holm p ≤ 0.05 and mean P2 ≥ 0.5 | 0.0027; +0.94 | **PASS** |
| 3. mean Δ1 and mean Δ2 > 0 in ≥ ⌈2K/3⌉ = 4 of 6 cells | both > 0 in 6/6 (Δ1 6/6, Δ2 6/6) | **PASS** |
| 4. R-only and H-only pooled mean Δ2 > 0 | R +0.943, H +0.941 | **PASS** |
| 5. leave-one-structure-out pooled Δ2 > 0 | without TRUSS25 +1.08, without TRUSS72 +1.06, without TRUSS120 +0.68 | **PASS** |

**PRIMARY: PASS** (criteria 1–5 all hold, complete).

## 2. Registered secondary S1 (told S; ΔS = pbo_v3_knownS − sdc_knownS)

| component | value | verdict |
| --- | --- | --- |
| (a) Holm-adjusted exact Wilcoxon p ≤ 0.05 | 0.088 (raw 0.088) | **FAIL** |
| (b) mean P^S ≥ 0.5 s | −2.04 ± 2.88 (median +1.45, HL +1.33 [−0.38, +1.76], 15/20 > 0) | **FAIL** |
| (c) structure means > 0 on ≥ 2 of 3 | TRUSS25 +1.36, **TRUSS72 −8.12**, TRUSS120 +0.66 | PASS (≤ 0 on TRUSS72) |
| (d) R-only and H-only means > 0 | R +1.16, **H −5.23** | **FAIL** |

**S1: FAIL.** The negative mean comes from one cliff-type collapse of `sdc_knownS` (see §5): TRUSS72-H seed 20, regret
332.8 s, so P^S for seed 20 is −55.8. The registered rule still decides: S1 fails, and on the Holm p it would fail
even without the mean criterion.

**Outcome category (notes/47 §7): primary passes, S1 fails → P-pass (K = 6 ≥ 4) together with M4.**

## 3. Pre-written claim sentences that apply (verbatim from notes/47 §7)

P-pass:
> "In a pre-registered test on fresh seeds (n = 20) — on BOCoDe's 25-, 72- and 120-bar trusses, with the unmeasured
> preference on the originally chosen members and on a second, rule-chosen set of members — a simulator +
> design-comparison method that asks no outcome comparisons and is not told which members carry the unmeasured part
> ended ahead of two preference-only BO baselines after 100 comparisons: by X ± SE s against the matched one and
> Y ± SE s against the stronger one, ahead in Z/20 seeds. The pattern was first seen post hoc on seeds 0–9 of the same
> trusses. It holds at 100 comparisons, not at 20."

Filled in: X ± SE = 1.98 ± 0.29, Y ± SE = 0.94 ± 0.27, and Z = 15. Z = 15 is the seed count against the stronger
baseline and also the count of seeds where both P1 and P2 are > 0; against the matched baseline it is 20/20. "Not at
20" is borne out: at n = 20, P1 = +0.34 ± 0.49 and P2 = −0.01 ± 0.43.

The optional suffix is allowed because the descriptive Δ against `pbo_v3_knownS` is positive (+1.17 ± 0.26):
> "(and, descriptively, of preference-only BO told the unmeasured members)"

M4 (primary passes, S1 fails; it must appear in the abstract-level summary of the truss block):
> "Without being told the unmeasured members, the variant replicated. Told them, it was not reliably ahead of
> preference-only BO told the same members [values]. The told-S thesis is not supported on the trusses."

[values] = Holm-adjusted p = 0.088; mean P^S = −2.04 ± 2.88 s (median +1.45); ≤ 0 on TRUSS72 (−8.12) and on the H
cells (−5.23); one collapse of `sdc_knownS` (TRUSS72-H, seed 20, 333 s).

Required wording (notes/47 §6), also mandatory:
> "fresh seeds (10–29) on the same three trusses, plus three new choices of the unmeasured members per truss (same
> structural model, load case and trade-off g; only the members carrying the unmeasured preference, and λ, change).
> The hypothesis was formed on seeds 0–9 of these trusses. Those seeds are not pooled into the test."

Every outcome must also report "at 100 comparisons", show the n = 20 values beside the result, and report the D of
`ours_v3_knownS` (§4).

## 4. Registered descriptive quantities (no tests, no claims)

**Per-cell Δ at n = 100** (mean ± SE, median, wins/20):

| cell | Δ1 (pbo_v3) | Δ2 (pbo_v2_beta1) | ΔS (told S) |
| --- | --- | --- | --- |
| TRUSS25-R | +1.94 ± 0.45, 1.78, 17 | +0.63 ± 0.42, 0.09, 12 | +1.36 ± 0.56, 0.82, 14 |
| TRUSS25-H | +1.67 ± 0.59, 2.13, 15 | +0.70 ± 0.56, 1.11, 14 | +1.35 ± 1.25, 1.73, 15 |
| TRUSS72-R | +1.10 ± 0.49, 0.76, 15 | +0.50 ± 0.37, 0.86, 12 | +1.19 ± 0.76, 1.06, 15 |
| TRUSS72-H | +1.86 ± 0.93, 2.30, 15 | +0.89 ± 0.64, 1.15, 14 | −17.44 ± 16.54, 1.64, 15 |
| TRUSS120-R | +3.57 ± 0.70, 4.25, 19 | +1.70 ± 0.83, 0.90, 13 | +0.92 ± 0.90, 1.70, 14 |
| TRUSS120-H | +1.78 ± 0.51, 1.94, 15 | +1.24 ± 0.56, 0.46, 13 | +0.40 ± 0.56, 1.44, 13 |
| R-only (struct.-weighted) | +2.20 ± 0.37 (19/20) | +0.94 ± 0.34 (12/20) | +1.16 ± 0.42 (15/20) |
| H-only (struct.-weighted) | +1.77 ± 0.42 (17/20) | +0.94 ± 0.32 (16/20) | −5.23 ± 5.58 (16/20) |

**Leave-one-structure-out** (left out → pooled mean): Δ1: TRUSS25 +2.08, TRUSS72 +2.24, TRUSS120 +1.64. Δ2: +1.08,
+1.06, +0.68. ΔS: −3.73, +1.01, −3.38.

**n = 20** (pooled, mean ± SE, seeds > 0): P1 +0.34 ± 0.49 (11/20); P2 −0.01 ± 0.43 (11/20); P^S −0.50 ± 0.36 (8/20).
At n = 20, TRUSS120 has Δ1 and Δ2 < 0 in both cells. Full per-cell n = 20 values are in `analysis.out`.

**Regret capped at cube-centre regret** (n = 100): P1 +1.98 ± 0.29 (unchanged); P2 +0.93 ± 0.27; P^S **+0.94 ± 0.39**
(15/20; unadjusted exact p 0.022). Only the one collapse moves this, and the sensitivity is descriptive. It does not
change the S1 verdict.

**sdc against pbo_v3_knownS:** +1.17 ± 0.26 (16/20), positive in all 6 cells (TRUSS72-H only +0.12).
**sdc against the per-cell best PBO arm** (notes/29 rule; the best is pbo_v2_beta1 on TRUSS25-R/H and TRUSS72-R, and
pbo_v3_knownS on TRUSS72-H and TRUSS120-R/H): +0.75 ± 0.27 (13/20), positive in all 6 cells.

**Mean regret per arm at n = 100 (s), per cell R / H:**

| arm | TRUSS25 | TRUSS72 | TRUSS120 |
| --- | --- | --- | --- |
| sim_design_composite_v3 | 4.51 / 4.86 | 3.66 / 4.04 | 5.86 / 5.24 |
| sim_design_composite_v3_knownS | 4.58 / 5.10 | 3.76 / 21.60 | 6.28 / 6.05 |
| pbo_v3 | 6.44 / 6.52 | 4.76 / 5.90 | 9.42 / 7.01 |
| pbo_v2_beta1 | 5.13 / 5.55 | 4.16 / 4.93 | 7.55 / 6.47 |
| pbo_v3_knownS | 5.93 / 6.45 | 4.95 / 4.16 | 7.19 / 6.45 |
| ours_v3_knownS | 4.22 / 2.75 | 99.66 / 87.47 | 8.93 / 11.16 |

(Medians, ranges and n = 20 values per arm and cell are in `analysis.out`.)

**`ours_v3_knownS` (reference only, D > 0 means ours is better):**
- D = pbo_v3_knownS − ours: TRUSS25-R +1.72, TRUSS25-H +3.70, TRUSS72-R −94.7 (median −67.0), TRUSS72-H −83.3
  (median −27.3), TRUSS120-R −1.74, TRUSS120-H −4.70.
- Structure medians: +2.48 / −100.2 / −3.93.
- Median D < 0 on 2 of 3 structures, so the collapse **replicates**.
- D = sdc_knownS − ours: structure medians +0.76 / −87.7 / −4.49, also < 0 on 2 of 3 structures.

## 5. Anomalies
- **Negative regret:** none. The smallest regret over all 720 runs is +1.15 s.
- **Optimum:** consistent (§0). The screening `uopt_check_s` is −0.087 s (TRUSS72-R) and −0.016 s (TRUSS72-H). By
  `screen_v5.py` l.132, "> 0: the cached optimum was beaten", so negative values mean the optimum was *not* beaten. My
  script flagged them on |·| > 0.01; this is benign.
- **Cliff-type collapse in a test arm (S1):**
  - `sdc_knownS` TRUSS72-H seed 20: regret 35.2 s at n = 90, then 332.8 s at n = 100. The collapse is in the g part
    (regret_gh 332.7 s, regret_a 0.1 s).
  - This single run drives the S1 mean, criterion (b) and criterion (d).
  - Smaller late jumps: TRUSS72-H seed 25 (7.5 → 46.3 s) and TRUSS25-H seed 11 (5.2 → 22.7 s), both in the last 10
    comparisons.
  - No such collapse occurs in the not-told `sdc` arm (max 10.8 s over all cells).
- **`ours_v3_knownS` collapses** on both TRUSS72 cells (regret up to 609 s mid-run; 18/20 and 12/20 runs end above the
  cube centre). This is the known cliff failure (notes/40–42) and is reference only.
- Minor: `pbo_v2_beta1` ends above the cube centre in 1 run (TRUSS120-H, 13.9 s).

## 6. Exploratory (not registered; no claims)
- In all three runs, the largest jump in the told-S simulator arm comes in the last 10 comparisons (seed 20 already
  rose from 11.6 to 35.2 s between n = 80 and 90). A late instability on TRUSS72 when told S may be worth a diagnosis.
  It cannot rescue S1.
