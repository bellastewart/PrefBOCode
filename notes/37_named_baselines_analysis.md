# 37 — Named baselines (Theiner et al. AR1, BOAP): independent analysis against notes/32 (2026-11-30)

Analyst: independent (did not build the baselines). Pre-registration: notes/32 §7 = NAMED_LEDGER entry 3 (predictions
N1–N3, H1–H2, written before any validation run), acceptance test `baselines/named_dev/acceptance_named.py`.
Script: `analysis/analyse_named.py` (reads every result JSON directly; does not use summarize_v2 / compact_tables /
cost_table). Every number below is in `analysis/analyse_named.out`; tables in `analysis/named_out/*.csv`.
Units: regret in noise scales s (raw regret / `noise_scale_s`), at 100 comparisons (R100) unless stated. D = arm − ours,
paired by (task/cell, seed); positive = ours better. "Ours" = `ours_v2_beta1` on native tasks (suite_breadth, seeds 0–19),
`ours_v3_knownS` on held-out cells (v5_heldout_knownS, seeds 0–9), as pre-registered. D_p = per-problem mean of per-task mean D.

## 1. Reconciliation

| task file | lines | distinct | results found | missing |
| --- | --- | --- | --- | --- |
| N_native.tasks → suite_named | 1,920 | 1,920 | 1,893 | **27** |
| N_heldout.tasks (BOAP) → v5_named | 920 | 920 | 920 | 0 |
| N_heldout_theiner_FAILED_ACCEPTANCE.tasks → v5_named | 920 | 920 | 920 | 0 |

- No duplicate task lines, no duplicate results within a directory, no stray JSONs, filename = method/seed in every JSON,
  all 3,733 named JSONs carry code hash `2def10121bfe58ae` (the frozen one), budget 100, `fit_failures` 0.
- **The 27 missing native runs are OOM kills, not a collision or write failure.** `Nnat_62336403.runs.err` is empty
  because the "Killed" messages and the driver's `FAILED:` lines went to the driver's stderr, `slurm_logs/named_A.log`
  (27 `FAILED:` lines; Slurm: "Detected 27 oom_kill events in StepId=62336403.0"; `sacct` MaxRSS of step .0 = 499 GB on
  nid200157). The set of FAILED lines equals the set of missing results exactly. All 27 are `theiner_ar1_trueg`:
  RE41 target_then_min 16 (only seeds 2, 6, 14, 15 survive), RE41 priority 10 (seeds 0–3, 8–10, 12, 15, 16 survive),
  RE33 target_then_min seed 12. The runner writes only on completion, so there are no partial logs.
- Why: `theiner_ar1_trueg` native runs took far longer and (by implication) more memory than the development estimate
  (median 476 s per run, max 3,688 s; notes/32 measured 118–187 s on RE37). The native job ran 1 h 41 min against an
  estimate of 28 min. Per-run memory is not logged.
- **Not missing at random.** The OOM killer picks the largest processes. On RE41 target_then_min, ours (same seeds)
  scores 1.04 on the 4 surviving seeds and 0.61 on the 16 killed ones, so the surviving pairs are not representative.
- **Recovery is cheap.** The 27 lines are in `baselines/tasks_named/N_native_missing.tasks` (identical to the original
  lines; output to suite_named). Estimated ≤ 27 × 1 h CPU worst case. Run them at low parallelism (e.g. NPAR ≤ 16–32,
  ideally under `/usr/bin/time -v` to record peak RSS) so they are not killed again. I did not run them.
- **Determinism check (free).** The 6 native held-out cells appear in both N_native (seeds 0–19) and N_heldout*
  (seeds 0–9), so 240 runs (plain Theiner and BOAP arms) were made twice on different nodes. All 240 pairs are identical
  (|ΔR100| = |ΔR20| = 0).
- Comparison arms complete: suite_breadth `ours_v2_beta1`, `pbo_v2_beta1`, `bope`, `pbo_eubo` 480 each; held-out
  `ours_v3_knownS`, `pbo_v3_knownS`, `bope`, `sim_design_composite_v3_knownS`, `ours_v3`, `residual_two_phase_{lin,trueg}`,
  `residual_two_phase_{lin,trueg}_knownS` 230 each.
- Negative regrets: one named run (`theiner_ar1_trueg`, RE35 chebyshev native, min −0.031 s), plus the comparators
  already known from notes/30 §1 (RE35 chebyshev / priority native: cached optimum beaten by 0.094 / 0.130 s). Paired
  differences are unaffected. Absolute values on those two tasks are understated by up to that shift for every arm.
- `ours_v2_beta1` logs (older code) carry no g∘h / a split, and neither do the not-told-S residual arms.

## 2. Native breadth (24 tasks, 8 problems, 20 seeds)

Per problem, R100 (D_p ± SE over seeds of the per-seed problem mean; [seeds arm better / ours better]):

| problem | ours | theiner_lin | theiner_trueg | boap_lin | boap_trueg |
| --- | --- | --- | --- | --- | --- |
| RE21 | 0.30 | +0.77 ± 0.17 [3/17] | +0.83 ± 0.17 [1/19] | +9.72 | +9.72 |
| RE33 | 0.31 | +1.05 ± 0.15 [0/20] | +0.64 ± 0.11 [1/19] (59 pairs) | +9.70 | +9.43 |
| RE34 | 0.26 | +2.50 ± 0.19 [0/20] | +2.59 ± 0.17 [0/20] | +11.67 | +9.72 |
| RE35 | 0.76 | +0.68 ± 0.13 [2/18] | +0.50 ± 0.11 [3/17] | +9.78 | +9.40 |
| RE37 | 0.22 | +2.56 ± 0.46 [0/20] | +0.95 ± 0.19 [4/16] | +15.53 | +10.49 |
| RE41 | 0.86 | +1.64 ± 0.30 [2/18] | +0.27 ± 0.26 [8/12] (**34 of 60 pairs**) | +33.22 | +9.32 |
| RE42 | 0.66 | +0.84 ± 0.11 [1/19] | +0.52 ± 0.11 [2/18] | +25.97 | +13.75 |
| RE61 | 0.14 | +0.90 ± 0.13 [0/20] | +0.68 ± 0.09 [0/20] | +7.66 | +9.14 |
| pooled (8 problems, problem-level SE) | | +1.37 ± 0.27 | +0.87 ± 0.26 | +15.40 ± 3.27 | +10.12 ± 0.54 |

At R20 (same layout), Theiner is ahead early:
- `theiner_ar1_trueg`: D_p −1.31 ± 0.50 pooled. Ahead on 8/8 problems: RE21 −0.27, RE33 −0.29, RE34 −1.20, RE35 −1.32,
  RE37 −0.72, RE41 −2.43, RE42 −4.23, RE61 −0.02.
- `theiner_ar1_lin`: −0.75 ± 0.43, ahead on 5/8.
- BOAP: behind ours already at R20 (+7.2 / +6.4).

Per-task tables are in `analysis_named.out` §2 and `named_out/native_task.csv`. Mean decomposition over the 24 tasks:
- `theiner_ar1_trueg`: 1.35 = −0.20 (g∘h) + 1.55 (a).
- `theiner_ar1_lin`: 1.84 = −0.33 + 2.17.
- `boap_trueg`: 10.92 = −2.99 + 13.91.
- `boap_lin`: 17.23 = −0.26 + 17.49.

Theiner's residual native regret is mostly the unmeasured part a. BOAP's is almost all a, as its structure dictates
(notes/32 §2.2). Reference arms on the same pairs, for scale:
- `pbo_v2_beta1`: D_p −0.05 ± 0.04.
- `pbo_eubo`: +0.51 ± 0.07 at R100 and −0.86 ± 0.27 at R20.
- `bope`: +10.26 ± 0.85.

## 3. Held-out cells (23 cells, 10 seeds); ours = `ours_v3_knownS`

### 3.1 d = 50, per problem (R100 mean ± SE = g∘h + a; [D ± SE; seeds arm better/ours better]; trace-acceptance pass rate)

| arm | RE34 | RE35 | RE41 | RE42 | RE61 |
| --- | --- | --- | --- | --- | --- |
| ours_v3_knownS | 0.61 = 0.40 + 0.21 | 0.41 = 0.21 + 0.20 | 0.30 = 0.23 + 0.06 | 1.38 = 1.23 + 0.15 | 0.44 = 0.15 + 0.29 |
| theiner_ar1_knownS_trueg | 0.43 = 0.06 + 0.37 [−0.18 ± 0.27; 7/3] acc 0.9 | 1.96 = 1.19 + 0.77 [+1.55 ± 0.33; 0/10] acc 0.4 | 2.52 = 1.85 + 0.67 [+2.23 ± 0.31; 0/10] acc 0.0 | 5.83 = 4.10 + 1.73 [+4.46 ± 0.64; 0/10] acc 0.0 | 1.23 = 0.18 + 1.06 [+0.79 ± 0.45; 5/5] acc 0.7 |
| theiner_ar1_knownS_lin | 0.71 [+0.09 ± 0.42; 5/5] | 0.94 [+0.53 ± 0.28; 3/7] | **11.35 = 11.09 + 0.27** [+11.06; 0/10] | **4.28 = 3.95 + 0.32** [+2.90; 0/10] | 0.86 [+0.41 ± 0.32; 4/6] |
| theiner_ar1_trueg (no S) | 7.16 (a 6.58) | 4.11 | 11.45 (a 9.22) | 4.75 | 13.37 (a 12.61) |
| theiner_ar1_lin (no S) | 7.82 | 5.54 | 9.59 | 13.52 | 8.25 |
| boap_lin / _trueg | 17.71 / 19.02 | 9.35 / 8.54 | 23.25 / 22.24 | 19.35 / 19.79 | 16.52 / 16.50 |
| boap_knownS_lin / _trueg | 19.14 / 19.66 | 9.80 / 7.80 | 23.25 / 22.24 | 19.89 / 19.83 | 16.52 / 17.46 |
| residual_two_phase_lin_knownS | 0.11 | 0.22 | **14.40 = 14.28 + 0.12** | **4.12 = 4.02 + 0.10** | 0.40 |
| residual_two_phase_trueg_knownS | 0.21 | 0.16 | 0.11 | 1.10 | 0.21 |
| residual_two_phase_lin / _trueg (no S) | 2.19 / 1.96 | 2.00 / 1.76 | 3.39 / 1.55 | 4.27 / 3.71 | 1.10 / 1.74 |
| pbo_v3_knownS | 6.37 | 4.57 | 5.43 | 6.89 | 3.40 |
| sim_design_composite_v3_knownS | 0.50 | 0.39 | 0.38 | 1.35 | 0.62 |

The d = 50 arm values for ours, pbo_v3_knownS, sim_design and the residual arms reproduce notes/30 §4 and the K7 numbers.

### 3.2 d = 50 pooled over the five problems

D = arm − ours: per-seed mean over problems, then mean ± SE over 10 seeds. Columns:
- "seeds" and "problems" count where ours is better.
- "problem 95 % CI" is a t-interval with problems as units (n = 5).
- The last column splits D into its g∘h and a parts.

| arm | arm R100 | D ± seed SE | seeds | problems | problem 95 % CI | D parts g∘h / a |
| --- | --- | --- | --- | --- | --- | --- |
| theiner_ar1_knownS_trueg | 2.40 | **+1.77 ± 0.17** | 10/10 (p = 0.001) | 4/5 | [−0.40, +3.94] | +1.03 / +0.73 |
| theiner_ar1_knownS_lin | 3.63 | **+3.00 ± 0.16** | 10/10 | 5/5 | [−2.76, +8.76] (median +0.53) | +2.62 / +0.38 |
| theiner_ar1_trueg | 8.17 | +7.54 ± 0.90 | 10/10 | 5/5 | [+2.16, +12.92] | +1.41 / +6.13 |
| theiner_ar1_lin | 8.94 | +8.31 ± 0.74 | 10/10 | 5/5 | [+5.07, +11.55] | +1.11 / +7.20 |
| boap_lin / _trueg | 17.24 / 17.22 | +16.61 / +16.59 | 10/10 | 5/5 | lower bounds +10.35 / +10.17 | a ≈ +12.6 |
| boap_knownS_lin / _trueg | 17.72 / 17.40 | +17.09 / +16.77 | 10/10 | 5/5 | lower bounds +10.92 / +9.89 | a ≈ +13 |
| residual_two_phase_trueg_knownS (oracle hybrid) | 0.36 | −0.27 ± 0.07 | 1/10 | 0/5 | [−0.37, −0.17] | −0.20 / −0.07 |
| residual_two_phase_lin_knownS | 3.85 | +3.22 ± 0.07 | 10/10 | 2/5 | [−4.50, +10.95] (median −0.05) | +3.29 / −0.07 |
| residual_two_phase_trueg (no S) | 2.14 | +1.52 ± 0.10 | 10/10 | 5/5 | [+0.95, +2.08] | – |
| pbo_v3_knownS | 5.33 | +4.70 ± 0.15 | 10/10 | 5/5 | [+3.27, +6.13] | +4.60 / +0.10 |

Theiner against the proxy hybrids, paired at d = 50:

| comparison | pooled D | RE34 | RE35 | RE41 | RE42 | RE61 |
| --- | --- | --- | --- | --- | --- | --- |
| theiner_knownS_trueg − residual_trueg_knownS | +2.04 ± 0.18 | +0.22 | +1.80 | +2.42 | +4.73 | +1.03 |
| theiner_knownS_lin − residual_lin_knownS | −0.22 ± 0.12 | +0.59 | +0.72 | −3.05 | +0.16 | +0.46 |
| theiner_trueg − residual_trueg (no S) | +6.03 | | | | | |
| theiner_lin − residual_lin (no S) | +6.35 | | | | | |

### 3.3 Per d level (pooled D = mean over cells; ± SE over per-seed pooled values; [cells ours better / n])

| arm | native (6 cells) | d = 10 | d = 20 | d = 50 |
| --- | --- | --- | --- | --- |
| theiner_ar1_knownS_trueg | +0.61 ± 0.18 [5/6] | +1.29 ± 0.22 [6/6] | +1.87 ± 0.17 [6/6] | +1.77 ± 0.17 [4/5] |
| theiner_ar1_knownS_lin | +0.47 ± 0.14 [6/6] | +1.29 ± 0.21 [6/6] | +2.11 ± 0.24 [5/6] | +3.00 ± 0.16 [5/5] |
| theiner_ar1_trueg | +1.05 ± 0.17 [6/6] | +2.21 ± 0.22 | +4.12 ± 0.60 | +7.54 ± 0.90 |
| theiner_ar1_lin | +1.11 ± 0.17 [6/6] | +2.22 ± 0.29 | +4.79 ± 0.32 | +8.31 ± 0.74 |
| boap_lin | +21.97 ± 1.07 | +15.49 ± 1.08 | +15.23 ± 1.09 | +16.61 ± 1.53 |
| boap_trueg | +12.88 ± 0.89 | +11.11 ± 0.75 | +12.11 ± 1.32 | +16.59 ± 1.94 |
| boap_knownS_lin | +22.02 ± 1.09 | +15.63 ± 0.99 | +15.58 ± 0.93 | +17.09 ± 1.40 |
| boap_knownS_trueg | +12.46 ± 0.80 | +10.59 ± 0.41 | +11.96 ± 1.33 | +16.77 ± 1.80 |
| residual_two_phase_trueg_knownS | −0.08 ± 0.08 [1/6] | −0.04 ± 0.08 [2/6] | −0.15 ± 0.04 [0/6] | −0.27 ± 0.07 [0/5] |
| residual_two_phase_lin_knownS | +0.30 ± 0.15 [4/6] | +1.80 ± 0.06 [4/6] | +2.14 ± 0.08 [3/6] | +3.22 ± 0.07 [2/5] |

All BOAP arms are behind in all 23 cells. Per-cell means are in `analysis_named.out` §3.

Early regret at d = 50, R20 pooled:

| arm | R20 |
| --- | --- |
| residual_trueg_knownS | 1.68 |
| theiner_ar1_knownS_trueg | 3.03 |
| theiner_ar1_knownS_lin | 4.93 |
| residual_lin_knownS | 5.55 |
| ours | 7.89 |
| pbo_v3_knownS | 11.29 |
| BOAP arms | 17.1–18.2 |

The simulate-first arms are ahead early, as expected.

## 4. Trace acceptance on the suite runs (criteria of `acceptance_named.py`, recomputed; B3 not recomputed)

**Theiner, d = 50:**
- `theiner_ar1_knownS_trueg` passes in 20/50 runs. Failures are on A3 (repeated pair) 25 and A1 (far duels) 22.
  - By problem: RE34 9/10, RE35 4/10, RE41 0/10, RE42 0/10, RE61 7/10.
  - Mean R100: passing runs 0.72, failing runs 3.51. This split is by trace, so it is correlated with the outcome.
- The development diagnosis is reproduced at scale. 80 % of its far duels differ essentially in one coordinate, and the
  mean A3 is 0.43: the repeated pair is a near-tie whose uncertainty is low-fidelity variance.
- Pass rates of the other Theiner arms at d = 50: `theiner_ar1_knownS_lin` 47/50, `theiner_ar1_trueg` 12/50, `theiner_ar1_lin` 6/50.
- At d = 10 / 20, pass rates are 0.57–0.95.

**Theiner, native (not part of the gate, which used RE37 development runs only):**
- Pass rates are 0.64 (`_lin`) and 0.73 (`_trueg`), almost all on A6 (unmeasured part of R100 > 3 s, an outcome-based
  criterion).
- Excluding A6, the pass rates are 0.94 / 0.91.

**BOAP:**
- Lifted cells: passes 100 %.
- Native: passes 73–81 %; every failure is B1 (duplicate Thompson proposals > 20 %), plus one B2.
- Development (RE37) was 7/7.
- Rank-GP correlation with a at 100 comparisons: 0.93–0.94 for known-S, 0.78–0.79 plain.

The pre-registered rule judged arms only on development runs, so none of this excludes an arm. It is reported as a
property of the published methods at these settings.

**BOAP known-S ≡ plain in most runs.** R100 is bit-identical in 197/230 (`_lin`) and 147/230 (`_trueg`) runs.
- Mechanism: the model selection of §3.3 picks arm f (the plain GP on x, which does not use the rank GP) in most iterations.
- Arm-h share in the identical runs is 0.06 / 0.11, against 0.08–0.26 in the runs that differ.
- So "known S changes nothing" (N3, third part) is largely mechanical.

## 5. Verdicts on the pre-registered criteria (notes/32 §7)

| criterion | verdict | numbers |
| --- | --- | --- |
| **N1a** `theiner_ar1_trueg` native R100: \|D_p\| < 0.3 on ≥ 5/8 | **NOT MET** | 1/8 (RE41 +0.27, on 34/60 pairs). D_p ≥ +0.3 (ours better) on 7/8; pooled +0.87 ± 0.26, problem 95 % CI [+0.27, +1.48]. Robust to the missing runs: even if RE41 were a tie, the count could not reach 5 |
| **N1b** same, R20: D_p ≤ −0.5 on ≥ 5/8 | **MET (5/8), fragile** | RE34 −1.20, RE35 −1.32, RE37 −0.72, RE41 −2.43, RE42 −4.23. Without RE41 4/7. RE41 is the problem with the missing seeds, but its complete chebyshev task alone gives −3.82, so RE41 stays ≤ −0.5 unless the missing priority / target_then_min seeds average > +2.3 |
| N1 "would count against ours": Theiner ahead at R100 on ≥ 4 problems | **not triggered** | Theiner ahead (D_p < 0) on 0/8 problems at R100 |
| **N2** `theiner_ar1_lin` native R100: behind by ≥ 0.3 on ≥ 4/8 | **MET** | 8/8; pooled +1.37 ± 0.27 (D_p +0.68 … +2.56) |
| **N3a** `boap_*`: mean R100 ≥ 5 s on ≥ 20/24 native tasks | **MET** | `boap_lin` 23/24 (exception: RE61 priority 4.32); `boap_trueg` 24/24 |
| **N3b** ours better by ≥ 3 s on ≥ 7/8 problems | **MET** | 8/8 for both arms (min D_p +7.66) |
| **N3c** known-S − plain \|diff\| < 1 s pooled (held-out cells) | **MET** | `_lin` +0.25 ± 0.11, `_trueg` −0.25 ± 0.29. Largely mechanical (section 4) |
| **H1a** `theiner_ar1_knownS_trueg` − ours ≥ +1 s pooled at d = 50 | **MET (point estimate), on an arm that failed its acceptance test** | +1.77 ± 0.17 (seed SE), 10/10 seeds, 4/5 problems. With problems as units the 95 % CI [−0.40, +3.94] includes 0. RE34 −0.18 ± 0.27 (Theiner nominally ahead, 7/10 seeds); RE61 +0.79 ± 0.45 (5/5) |
| **H1b** `theiner_ar1_knownS_lin` − ours ≥ +2 s pooled at d = 50 | **MET (point estimate)** | +3.00 ± 0.16, 10/10 seeds, 5/5 problems. Driven by RE41 (+11.06) and RE42 (+2.90). Median problem +0.53; problem CI [−2.76, +8.76] |
| H1 "would count against ours": Theiner-trueg within 0.5 s at d = 50 | **not triggered (pooled)** | 1.77 > 0.5 pooled. Per problem, within 0.5 on RE34 only |
| **H2** every `boap*` arm − ours ≥ +5 s pooled at each d | **MET** | Minimum over 4 arms × 4 d levels: +10.59 (`boap_knownS_trueg`, d = 10). All 23 cells, all seeds |
| Development companion bound (native RE37 dev, R100 ≤ 1.0 / ≤ 2.0) | not re-evaluated | Development only (NAMED_LEDGER entry 6: 0.69 / 1.12) |

## 6. Direct answer: held-out d = 50

**BOAP.** BOAP is 16.6–17.1 s behind `ours_v3_knownS`, pooled, in all four variants, 10/10 seeds and 5/5 problems.
- Its regret is mostly the unmeasured part (a ≈ 12–15 s), plus 2–7 s of g∘h.
- It is also 13.4–16.9 s behind the told-S proxy hybrids, pooled.
- This is the structural limit of notes/32 §2.2: BOAP's target is the measured proxy. Telling it S changes nothing
  (identical runs, section 4).

**Theiner without S.** Both arms (7.5 / 8.3 s behind ours) are 6.0 / 6.4 s worse than the equally uninformed proxy
hybrids (`residual_two_phase_{trueg,lin}`, 1.5 / 2.0 s behind ours). The gap is almost all in the a part (+6.1 / +7.2): the
50-lengthscale residual does not find x_S, as in development entry 7.

**Theiner told S with the true g.** It is 1.77 ± 0.17 s behind ours and 2.04 ± 0.18 s behind the oracle hybrid
`residual_two_phase_trueg_knownS`, which itself is 0.27 ± 0.07 s *ahead* of ours.
- Theiner ties ours only on RE34 (−0.18) and is clearly behind on RE35, RE41 and RE42 (+1.5 to +4.5). RE42 is its worst
  problem (5.83, of which g∘h 4.10).
- So with the same oracle information, the published AR1 model + EUBO does worse than the simpler proxy + residual
  adaptation. Its trace defect (A3 repeats of a near-tie) is concentrated on RE41 / RE42 (A3 fails in 10/10 runs each; 0/10 pass).
  [Corrected after notes/38 finding 7: the original text added "and RE35 (4/10)", but only 1 of RE35's 6 failing runs fails A3;
  the others fail A1.]

**Theiner told S with the guessed linear g.** It shows the same failure mode as the guessed-proxy hybrid:
- RE41: 11.35, of which g∘h 11.09 (hybrid 14.40 = 14.28 + 0.12).
- RE42: 4.28, of which g∘h 3.95 (hybrid 4.12 = 4.02 + 0.10).
- On the other three problems it is close to ours (+0.09, +0.53, +0.41) but behind the guessed hybrid (+0.46 to +0.72).
- The mechanism is the same: a residual on x_S cannot correct a wrong proxy in the other 47 coordinates.
- Theiner `_trueg` with S also degrades on RE42 (g∘h 4.10), which the oracle hybrid does not (0.97). That is not a
  proxy failure but the model/acquisition failure above.

## 7. Anomalies

1. 27 OOM kills (section 1). The missing runs are not at random, and the runtime was 3–20× the development estimate for
   `theiner_ar1_trueg` native.
2. The driver's `.runs.err` stays empty when a process is killed. Kill notices go to the job log, so "no FAILED lines in
   runs.err" is not evidence of completeness. Count result files against the task file.
3. Two of the four BOAP arms are mostly bit-identical to their plain twins (section 4).
4. Theiner (A6) and BOAP (B1) fail their own acceptance criteria on 20–36 % of native suite runs, although development
   was 10/10 pass on native RE37 (Theiner 6, BOAP 4). On held-out d = 50, `theiner_ar1_knownS_trueg` fails in 60 %.
5. RE35 cached-optimum offset (notes/30) affects absolute values on two native tasks by ≤ 0.13 s. Paired differences are unaffected.
6. In the R20 numbers, the simulate-first methods (Theiner, the residual hybrids) are ahead of ours at 20 comparisons in
   most cells. Already known for the hybrids (paper §App. round 2).

## 8. What the paper can honestly say

- Faithful reimplementations of BOAP and of Theiner et al.'s AR1 model were run on all 24 native tasks (20 seeds; 27 of
  480 `theiner_ar1_trueg` runs lost to out-of-memory kills, 26 of them on RE41) and all 23 held-out cells (10 seeds).
- **BOAP:** never competitive. Its mean regret at 100 comparisons is 4.3–48.3 per task or cell, ≥ 10.6 behind ours pooled
  at every d. This is because its objective is the measured proxy, not because it fails to learn a (rank-GP correlation
  0.78–0.94). Say "BOAP's way of using property comparisons", not "direct elicitation is useless" (notes/32 §8).
- **Theiner (true g), native:**
  - At 20 comparisons it is ahead of ours on 8 of 8 problems (pooled −1.31 ± 0.50).
  - At 100 it is behind on 7 of 8 (pooled +0.87 ± 0.26; RE41 +0.27 on partial seeds).
  - The pre-registered tie prediction (N1a) failed in our favour; the early-lead prediction (N1b) held, narrowly.
- **Theiner at d = 50 told S:**
  - With the true g, 1.77 ± 0.17 behind ours (10/10 seeds; 4 of 5 problems; RE34 a tie at −0.18). With problems as
    units the interval includes zero.
  - This arm failed the trace acceptance test written before the runs, in 2 of 2 development runs at d = 50 and in 30 of
    50 suite runs. Report it as "our reimplementation, extended with a told-S kernel, run at a setting the paper did not test", not as a validated baseline. [Corrected after notes/38 finding 9; the original wording was "run as published, with that diagnosis".]
- **Theiner at d = 50 with the guessed linear trade-off:** fails on RE41 and RE42 like the proxy-plus-residual hybrid,
  and for the same reason.
- **The oracle hybrid.** The proxy-plus-residual hybrid with the true trade-off and S remains the one arm ahead of ours
  at d = 50 (−0.27 ± 0.07). The paper must not say that the named baselines are the strongest competitors: our own
  simpler adaptation of Theiner's model form beats the published form by 2.0 s at d = 50.
- **What must not be claimed:**
  - "Theiner et al. are beaten in every setting": RE34 at d = 50 is a tie, and Theiner leads at 20 comparisons.
  - "BOAP shows direct elicitation of a fails".
  - Any H1 statement without the acceptance failure.

## 9. Proposed replacement for the `\pending` sentence (paper/icml/sections/app_experiments.tex, line 245)

Replace
`Faithful reimplementations of the methods of \citet{theiner2026controller} and of BOAP \citep{avkumar2024boap} are being run \pending{results of the Theiner et al.\ and BOAP reimplementations}.`
with:

```latex
Faithful reimplementations of the methods of \citet{theiner2026controller} (AR1 model and EUBO; expectation
propagation at MAP hyperparameters in place of NUTS) and of BOAP \citep{avkumar2024boap} (the measured objective is a
proxy of the simulated outcomes, the abstract property is $a$, elicited by property comparisons) were run on the 24
small-problem tasks (20 seeds; 27 of 480 Theiner runs with the true trade-off were lost to out-of-memory kills, 26 on
RE41) and the 23 held-out cells (10 seeds). BOAP ends at $4.3$--$48.3$ per task or cell, at least $10.6$ behind ours
pooled at every $d$, because its objective omits $a$, not because it fails to learn $a$ (rank-GP correlation
$0.78$--$0.94$). Theiner et al.'s model with the true trade-off is ahead of ours at 20 comparisons on 8 of 8 small
problems ($-1.31\pm0.50$) and behind at 100 on 7 of 8 ($+0.87\pm0.26$). At $d=50$, told $\Ss$ and given the true $g$, it
ends $1.77\pm0.17$ behind ours (10 of 10 seeds; 4 of 5 problems, a tie on RE34) and $2.04\pm0.18$ behind the
proxy-plus-residual hybrid with the same information; 30 of its 50 runs there fail the trace acceptance test written
before the runs (EUBO repeats a near-tie whose uncertainty is low-fidelity variance, which comparisons cannot reduce), so
we report it as run, not as validated. With the guessed linear trade-off it fails on RE41 ($11.35$, of which $11.09$ in
$g\circ h$) and RE42 ($4.28$) like the hybrid with that proxy.
```

If the 27 missing runs are recovered, update the counts in the first sentence and the native Theiner numbers. N1b and
RE41's R100 D_p are the only native numbers that could move materially.

## 10. Complete-data update (2026-11-30, after the reruns; supersedes the native Theiner-trueg numbers above)

**Data.** The 27 OOM-killed `theiner_ar1_trueg` native runs were rerun by the coordinator (frozen `v5_named`, 14 parallel,
log `slurm_logs/named_missing.log`). `suite_named` now holds 1,920/1,920 runs, all on hash `2def10121bfe58ae`, with 0 fit
failures. `analysis/analyse_named.py` was rerun unchanged. The partial-data outputs are kept as
`analysis/analyse_named_partial453.out` and `analysis/named_out_partial453/`.

Notes on the rerun output:
- The line "set(missing) == set(FAILED): False" in the new output only means that nothing is missing now.
- `N_native_missing.tasks` is left as it was.
- Only the 27 killed runs were rerun; the 453 surviving runs are unchanged. Determinism still holds for all 240 runs
  made twice.

**What changed.** Only `theiner_ar1_trueg` native numbers changed. All held-out numbers, BOAP numbers and every other
verdict are unchanged.

| quantity | partial (453 runs) | complete (480) |
| --- | --- | --- |
| RE41 R100 D_p | +0.27 ± 0.26 (34 pairs) | **+0.35 ± 0.12** (60 pairs) |
| RE41 tasks R100 D (cheb / prio / ttm) | +0.40 / +0.93 (10) / −0.52 (4) | +0.40 / +0.69 / −0.05 |
| RE41 R20 D_p | −2.43 ± 0.70 | **−2.55 ± 0.41** |
| RE41 tasks R20 D | −3.82 / −0.26 / −3.23 | −3.82 / −0.95 / −2.87 |
| RE33 R100 / R20 D_p | +0.64 / −0.29 | +0.64 / −0.29 (unchanged to 2 dp) |
| pooled R100 D_p | +0.87 ± 0.26, 95 % CI [+0.27, +1.48] | +0.88 ± 0.25, [+0.28, +1.48] |
| pooled R20 D_p | −1.31 ± 0.50 | −1.32 ± 0.50, [−2.52, −0.13] |
| problems with \|D_p\| < 0.3 at R100 (N1a) | 1/8 | **0/8** |
| problems with D_p ≥ +0.3 at R100 | 7/8 | **8/8** |
| problems with D_p ≤ −0.5 at R20 (N1b) | 5/8 | 5/8 |
| native mean decomposition | 1.35 = −0.20 + 1.55 | 1.32 = −0.18 + 1.51 |
| native trace-acceptance pass | 0.73 (n = 453) | 0.74 (n = 480) |

**Verdicts after the update:**
- **N1a: NOT MET.** It is now a stronger miss: 0/8 problems tie, and ours is better by ≥ 0.3 on 8/8.
- **N1b: MET, 5/8.** RE41 is now on complete data (−2.55 ± 0.41; seeds 19/1). The missing-data fragility is gone. The
  remaining fragility is that the count is exactly at the threshold: RE37 −0.72 ± 0.43 is 1.7 SE past −0.5 (notes/38
  finding 4).
- **The "would count against ours" trigger** (Theiner ahead at R100 on ≥ 4 problems): not triggered, 0/8.
- **Missing-not-at-random concern resolved.** On the killed seeds, Theiner did slightly better relative to ours than on
  the survivors at R100 (RE41 target_then_min, task D −0.52 → −0.05 overall), so the partial data did not flatter Theiner.

**Further numbers used in the corrected paper text** (from `named_out/runs.csv`):

| | d = 10 | d = 20 | d = 50 | all d |
| --- | --- | --- | --- | --- |
| plain BOAP rank-GP correlation with a, mean (min) | 0.72–0.73 | 0.64–0.65 | **0.51** (0.06) | |
| told-S BOAP rank-GP correlation with a | | | | 0.92–0.94 (min 0.83) |

- Told-S BOAP at d = 50 is 16.77 / 17.09 s behind ours (`_trueg` / `_lin`).
- `theiner_ar1_knownS_trueg` at d = 50 fails 30/50 runs. Failures by criterion combination:
  - A1 + A3: 10
  - A3 only: 6
  - A1 + A3 + A4: 6
  - A1 only: 4
  - A3 + A6: 2
  - A1 + A6: 1
  - A1 + A3 + A4 + A6: 1

  So A3 fails in 25 runs and A1 alone in 4.

**Counting rule used in the paper text.** A problem counts as "ahead" or "behind" when its mean paired difference
exceeds 0.3 s (the pre-registered tie band of N1a), and as "level" otherwise. The rule is applied identically at 20 and
100 comparisons, and also to the d = 50 problems.
- 20 comparisons: ahead on 5/8 (RE34, RE35, RE37, RE41, RE42), level on 3 (RE21 −0.27, RE33 −0.29, RE61 −0.02).
- 100 comparisons: behind on 8/8.
- d = 50 told S with the true g: behind on 4/5, level on RE34 (−0.18).

**Corrected paper text.** It replaces §9 and applies every correction of notes/38 (findings 5, 6, 8, 9, 10–14). It is
inserted at `app_experiments.tex` in place of the `\pending` sentence:

> We also reimplemented the methods of \citet{theiner2026controller} and of BOAP \citep{avkumar2024boap} and ran them on the
> 24 small-problem tasks (20 seeds) and the 23 held-out cells (10 seeds). For Theiner et al.\ we follow the paper's AR1 model,
> probit likelihood and two-phase schedule with EUBO, using expectation propagation at MAP hyperparameters in place of NUTS;
> on the held-out cells we also run our own extension told $\Ss$ (residual kernel on $x_\Ss$ only). BOAP needs a measured
> objective, which our setting lacks; we give it a proxy of the simulated outcomes as its objective and elicit $a$ by
> comparisons of $a$ alone. Since $a$ is not part of that objective, BOAP here reduces to BO on the proxy. It ends at
> $4.3$--$48.3$ per task or cell: at least $10.1$ behind ours pooled over the small problems and, told $\Ss$, at least $10.6$ at
> every $d$ of the held-out cells. Told $\Ss$, its preference model tracks $a$ (correlation $0.94$ at $d=50$; $0.51$ without
> $\Ss$), yet it ends about $17$ behind ours at $d=50$. We count a problem as ahead or behind when its mean paired difference
> exceeds $0.3$, and as level otherwise. On the small problems, Theiner et al.'s model given the true trade-off is ahead of ours
> at 20 comparisons on 5 of 8 problems (level on 3; pooled $-1.32\pm0.50$ over problems) and behind at 100 on 8 of 8
> ($+0.88\pm0.25$). At $d=50$, told $\Ss$ and given the true $g$, our extension of it ends $1.77\pm0.17$ behind ours (10 of 10
> seeds; behind on 4 of 5 problems, level on RE34; with problems as units the 95\% interval, $-0.40$ to $3.94$, includes zero)
> and $2.04\pm0.18$ behind the proxy-plus-residual hybrid with the same information. Of its 50 runs there, 30 fail the trace
> test written before the runs, 25 of them because EUBO keeps re-asking a near-tied pair (on development runs, a pair whose
> uncertainty was low-fidelity variance that comparisons cannot reduce); we report this arm as run, not as validated, at a
> setting the original paper did not test. At $d=50$ with the guessed linear trade-off, it fails on RE41 ($11.35$, of which
> $11.09$ in $g\circ h$) and RE42 ($4.28$), like the hybrid with that proxy.

**Main-text consistency.** `01_introduction.tex`, in the "What drives the gain" item, says "Hybrids that fix a trade-off in
advance … given the true trade-off (an oracle) they beat ours on all five problems". Theiner et al.'s model also fixes the
trade-off, and given the true one and S it does not beat ours (+1.77). The sentence is narrowed to the proxy-plus-residual
hybrids. `06_related.tex` (BOAP: "preferences assist, but do not define, the objective"; Theiner: "include their model
form in our family of baselines") and `04_method.tex:59` ("our adaptation of the multi-fidelity model") are consistent with
the results and are left unchanged.
