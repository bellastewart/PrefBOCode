# 36 — BOPE problems and trusses (blocks A, B, C): independent analysis against notes/33 (2026-11-30)

Analyst: independent; did not develop the method or write notes/33. Pre-registration applied: notes/33 §4, read in full
(there is no addendum). Script: `analysis/analyse_bopeprobs.py`. It reads the result JSONs directly and does not use
summarize_v2, compact_tables or cost_table. Every number below is in `analysis/bopeprobs_out/analysis.out`, and per-run
values are in `analysis/bopeprobs_out/runs.csv`. The task code was imported from a **copy** of `code_snapshots/v5_bopeprobs`
placed in a scratch directory, so the snapshot's caches could not be written. Nothing in `code/` or in the snapshots was changed.

Conventions: regret is taken at the final recommendation (75 comparisons in A, 100 in B/C), seeds 0–9, mean ± SE over seeds.
"CI" is a t-interval over the 10 seeds. Tests are exact one-sided Wilcoxon signed-rank tests over 10 seeds, computed by full
enumeration (the minimum attainable p is 0.001). Win counts are written as (first arm better / worse / tie).
Units: block A uses s_ref = `s_rule03` from `screening_bopeprobs/rows_A.json`, as registered in notes/33 §3.1. The logs'
own `noise_scale_s` belongs to the 0.001-target human and is not used. Blocks B and C use the logged `noise_scale_s`,
which equals the screening `s` in every cell. D = regret(`pbo_v3_knownS`) − regret(`ours_v3_knownS`), so D > 0 means ours is better.

---

## 1. Reconciliation and integrity

- **1,430 task lines** (Q1 240, Q2 40, Q3 40, Q4 400, Q5 40, Q6 40, Q7 400, Q8 160, Q9 70), all distinct. There are
  **1,430 result JSONs** (A 320, B 480, C 630). Each task line has exactly one JSON keyed on (out dir, problem, g, a,
  a_coords, λ, method, seed, budget): **0 missing, 0 duplicate, 0 stray.** For every matched pair the logged CLI agrees with the
  task line on target_err, flip_prob, n_init_sim, sim_every, checkpoint_every, held_back, budget and seed: 0 mismatches.
- Budgets: every non-oracle run has N_O + N_D = budget, its last checkpoint at n_human = budget, and budget/every checkpoints.
  **No run stopped early.** Oracle evaluations: A VS 16+24 = 40, A CC 32+48 = 80 (as registered: BOPE's evaluation count);
  B 112 (VS) / 116 (CC) at budget 100. BOPE's simulations in A are 41 (VS) and 69 (CC), as registered.
- Code hashes: `pbo_restricted_ts` runs carry 2fad0139626ac525 (80 runs) and all others 9f44b6cd13255cf5 (1,350 runs), both as
  registered.
- Slurm: the error logs for job 62335822 are named `Qa/Qb/Qr/Q8/Q9_62335822.runs.err`, not Q1–Q9. All five are **0 bytes**
  (no FAILED lines). The node logs report 1040 + 80 (A node), 160 + 80 (B node) and 70 (C node) runs, all "done".
- fit_failures > 0 in one run (`bope`, TRUSS25, seed 8: 1 failure), which was kept. No fit was flagged as not converged.
- Rescoring: U(x_rec) recomputed with the task code reproduces every logged final regret, and U(x_opt) = u_opt, both to 0.0 s.
  The regret parts satisfy gh + a = regret to 2e-13 s.
- **u_opt**: one value per cell across all arms and seeds (the restricted-PBO copy agrees with the main copy). It equals the
  screening u_opt to ≤ 3e-11 s. An independent L-BFGS-B polish of U from the cached x* plus the 10 best final recommendations in each of
  the 15 cells did not beat the cached u_opt in any cell (max +0.0000 s). **There are no negative regrets at any checkpoint of any run.**

## 2. Screening rule for the truss cells, as registered (notes/33 §3)

Registered rule: cost ≥ 3 s; best corner ≥ 3 s (≥ 4 s when only a bound is available); 2 ≤ sd(U)/s ≤ 30; cached optimum
not beaten by the independent check by more than 0.01 s. The near-maximiser cost is a caveat only.

| Cell | cost | corner | sd(U)/s | check − cached | centre | near-max min cost (caveat) | registered rule |
| --- | --- | --- | --- | --- | --- | --- | --- |
| TRUSS25g cheb | 9.98 | 16.99 | 7.55 | −0.0000 | 9.26 | 5.98 | PASS |
| TRUSS25 cheb | 10.00 | 12.87 (bound) | 5.50 | −0.0000 | 11.30 | 5.58 | PASS |
| TRUSS72g cheb | 10.01 | 6.41 | 12.98 | −0.0000 | 17.97 | 7.61 | PASS |
| TRUSS72 cheb | 10.14 | 4.40 (bound) | 4.93 | −0.0867 | 12.12 | **−0.04** | PASS |
| TRUSS120 cheb | 10.01 | 25.73 (bound) | 13.04 | −0.0000 | 16.78 | 0.00 | PASS |
| TRUSS72 ttm | 10.02 | 16.58 (bound) | 9.56 | −0.0000 | 33.86 | 7.89 | PASS |
| TRUSS120 ttm | 10.00 | 35.90 (bound) | 11.23 | −0.0000 | 36.11 | 6.23 | PASS |

All seven cells pass the registered rule. The script's own `pass=False` for TRUSS72/120 Chebyshev comes only from the
near-maximiser caveat, as disclosed in notes/33. The refs logged in the runs (bope_floor, best corner) equal the screening
values. **Flag:** for TRUSS72 Chebyshev the screening's near-maximiser search found a design with U = u_opt + 0.04 s. That would
mean the cached optimum was beaten by more than the 0.01 s tolerance, but the registered check did not test it. I could not reproduce
it: an L-BFGS-B polish of U from 65 starts (the λ = 0 optimum plus 64 Sobol points) and from the 11 starts in §1 never exceeded the cached u_opt.
If the screening value is right, every regret in that cell shifts by at most +0.04 s, which leaves all paired differences unchanged.

## 3. Block A: BOPE's setting (λ = 0, 10 % flips), regret in s_ref

Final-recommendation regret (best corner: CC-lin 0.00, CC-pwl 1.20, VS-kuma 0.00, VS-pwl 0.18; centre 8.9–10.1):

| Arm | VS pwl | VS kuma | CC pwl | CC lin |
| --- | --- | --- | --- | --- |
| bope | 0.31 ± 0.18 | 0.31 ± 0.16 | 0.99 ± 0.21 | 1.77 ± 1.17 (median 0.26) |
| ours_v3 | 0.37 ± 0.21 | 0.31 ± 0.15 | 0.45 ± 0.18 | 0.44 ± 0.21 |
| ours_v2_beta1 | 0.40 ± 0.23 | 0.29 ± 0.12 | 0.67 ± 0.22 | 0.12 ± 0.06 |
| pbo_v3 | 0.14 ± 0.04 | 0.28 ± 0.11 | 0.71 ± 0.24 | 0.13 ± 0.09 |
| pbo_v2_beta1 | 0.59 ± 0.27 | 0.29 ± 0.12 | 0.33 ± 0.09 | 0.26 ± 0.11 |
| pbo_eubo | 0.45 ± 0.23 | 0.61 ± 0.41 | 1.08 ± 0.23 | 0.42 ± 0.25 |
| pbo_restricted_ts | 0.52 ± 0.25 | 0.12 ± 0.08 | 1.79 ± 0.42 | 0.73 ± 0.27 |
| oracle | 0.05 ± 0.01 | 0.00 | 0.06 ± 0.01 | 0.00 |

BOPE's metric, the regret of the best **evaluated** design (s_ref): bope 0.26 / 0.22 / 0.85 / 0.00; ours_v3 0.06 / 0.14 /
0.42 / 0.16; pbo_v3 0.07 / 0.13 / 0.43 / 0.03; pbo_restricted_ts 0.27 / 0.02 / 0.99 / 0.50; oracle 0.05 / 0.00 / 0.06 /
0.00 (order VS pwl, VS kuma, CC pwl, CC lin). Every arm is within about 1 s_ref of the optimum in every cell, and most are much closer. As notes/33 §3.1 predicted,
this block barely separates the arms: the optimum is at or next to a vertex of the cube.

- **A1** (restricted − bope ≥ 1 s_ref in ≥ 3 cells): the gaps are −0.19 ± 0.19 (VS kuma), +0.20 ± 0.20 (VS pwl), +0.80 ± 0.36 (CC pwl,
  7/3 seeds, p = 0.032) and −1.04 ± 1.21 (CC lin, driven by one bope seed). **0/4 cells ≥ 1.** Three cells are within 1 s_ref,
  which meets the refutation condition (≥ 2). On BOPE's own metric the gap is also < 1 everywhere (−0.20 … +0.50). **NOT MET (refuted):
  BOPE's reported PBO gap does not reproduce in our engine.**
- **A2** is moot by the registered rule. Reported anyway: pbo_v3 − bope = −1.64 / −0.29 / −0.04 / −0.18 (CC lin, CC pwl, VS kuma,
  VS pwl). The half-gap condition holds in 3/4 cells and the pooled value is −0.53 ± 0.40 (< 1). pbo_eubo meets the half-gap condition in 2/4 cells, pooled
  −0.21 ± 0.44. pbo_v2_beta1 meets it in 2/4, pooled −0.48 ± 0.35. Because the "gap" is ≈ 0 or negative, the half-gap comparison measures nothing.
- **A3** (ours_v3 ≡ bope within ±0.5 s_ref): per seed, the mean over cells of (ours_v3 − bope) is −0.46 ± 0.41
  (CI −1.39 … +0.48; ours better in 7/10 seeds). The per-seed mean of |ours_v3 − bope| is **0.83 ± 0.37 (≥ 0.5)**. TOST:
  p(> −0.5) = 0.053 and p(< +0.5) = 0.001, so the lower test does not reject. **NOT MET: equivalence is not shown.** The failure
  comes from the variance of BOPE's own runs (CC lin), not from ours being worse. One-sided p(ours_v3 worse) = 0.84, so the registered
  "pays for its design duels" clause is **not triggered**. On CC pwl alone ours_v3 is better (−0.54 ± 0.26, p = 0.019).
  ours_v2_beta1: −0.48 ± 0.39, |·| 0.91, TOST p 0.065 / 0.001, also NOT MET, not worse (p = 0.88).

## 4. Block B: unmeasured part on BOPE's problems (native d), regret in s

| Arm | VS pwl | VS kuma | CC pwl | CC lin |
| --- | --- | --- | --- | --- |
| bope | 12.62 ± 2.38 | 21.75 ± 3.03 | 20.68 ± 4.43 | 10.15 ± 0.16 |
| ours_v3 | 0.25 ± 0.06 | 0.55 ± 0.20 | **1.14 ± 0.24** | 0.49 ± 0.14 |
| pbo_v3 | 0.22 ± 0.06 | 0.11 ± 0.03 | 0.89 ± 0.19 | 0.19 ± 0.05 |
| ours_v3_knownS | 0.59 ± 0.12 | 0.30 ± 0.15 | 1.26 ± 0.24 | 0.60 ± 0.36 |
| pbo_v3_knownS | 0.31 ± 0.11 | 0.35 ± 0.07 | 1.22 ± 0.23 | 0.84 ± 0.24 |
| sim_design_composite_v3 | 0.19 ± 0.06 | 0.32 ± 0.09 | 1.09 ± 0.12 | 0.44 ± 0.11 |
| sim_design_composite_v3_knownS | 0.38 ± 0.11 | 0.11 ± 0.02 | 0.98 ± 0.22 | 0.41 ± 0.14 |
| ours_v2_beta1 | 0.31 ± 0.16 | 0.35 ± 0.10 | 0.72 ± 0.09 | 0.65 ± 0.22 |
| pbo_v2_beta1 | 0.17 ± 0.06 | 0.23 ± 0.09 | 1.01 ± 0.20 | 0.91 ± 0.18 |
| pbo_eubo | 1.43 ± 0.49 | 1.05 ± 0.42 | 1.85 ± 0.30 | 1.37 ± 0.36 |
| pbo_restricted_ts | 0.47 ± 0.14 | 0.32 ± 0.07 | 1.65 ± 0.27 | 1.14 ± 0.42 |
| oracle | 0.00 | 0.00 | 0.18 ± 0.04 | 0.00 |

- **B1** (bope ≥ 7 s in every cell): 12.6 / 21.8 / 20.7 / 10.2, with a minimum single seed of 9.99. **MET.**
- **B2** (ours_v3 and pbo_v3 ≤ 1 s in every cell; pooled |pbo_v3 − ours_v3| < 0.5): pbo_v3 ≤ 1 everywhere (max 0.89).
  **ours_v3 = 1.14 on CC pwl (> 1).** Pooled pbo_v3 − ours_v3 = −0.25 ± 0.11 (|·| < 0.5). The sign favours pbo_v3 (6/10 seeds,
  p = 0.053) and pbo_v3 is ahead in all four cells. **NOT MET** (one cell over 1 s).
- **B3**: pooled pbo_v3_knownS − ours_v3_knownS = **−0.01 ± 0.09** (CI −0.20 … +0.19; 7/3 seeds). The prediction was "≥ 0 but
  < 0.5", and the estimate is a tie just below 0. **NOT MET on the sign, by 0.01 s; practically a tie.** |ours_v3_knownS −
  sdc_v3_knownS| pooled = 0.22 ± 0.09 (sdc better) < 0.5: met.
- **B4** (restricted − pbo_v3 ≥ 1 s pooled): **+0.54 ± 0.07**, 10/10 seeds, p = 0.001. Positive and consistent, but below the
  registered 1 s. **NOT MET.**

## 5. Block C: trusses, regret in s

| Arm | 25g (d 8) | 25 (d 25) | 72g (d 16) | 72 (d 72) | 120 (d 120) | 72 ttm | 120 ttm |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v3_knownS | 0.92 ± 0.15 | 3.83 ± 0.64 | **34.2 ± 31.5** (med 2.1) | **134.3 ± 48.8** (med 61.4) | 9.41 ± 1.12 | **600 ± 194** (med 489) | 55.0 ± 6.6 |
| pbo_v3_knownS | 1.98 ± 0.45 | 4.46 ± 0.36 | 2.01 ± 0.36 | 5.90 ± 0.67 | 8.08 ± 0.61 | 25.95 ± 0.92 | 29.81 ± 0.49 |
| sim_design_composite_v3_knownS | 1.16 ± 0.30 | 6.11 ± 1.97 | 2.27 ± 0.30 | 3.58 ± 0.31 | 4.90 ± 0.75 | 16.57 ± 0.62 | 25.94 ± 1.50 |
| ours_v3 | 1.27 ± 0.14 | 4.06 ± 0.45 | 2.77 ± 0.43 | 4.82 ± 0.67 | 5.57 ± 0.97 | 28.40 ± 1.19 | 25.66 ± 0.60 |
| pbo_v3 | 2.19 ± 0.53 | 7.92 ± 0.62 | 2.03 ± 0.70 | 4.20 ± 0.27 | 7.95 ± 0.50 | 25.47 ± 0.54 | 31.50 ± 0.49 |
| sim_design_composite_v3 | 1.23 ± 0.21 | 4.57 ± 0.33 | 1.99 ± 0.17 | 3.23 ± 0.36 | 4.28 ± 0.51 | 21.75 ± 1.27 | 24.02 ± 0.80 |
| ours_v2_beta1 | 1.58 ± 0.27 | 4.69 ± 0.45 | 1.39 ± 0.09 | 3.54 ± 0.27 | 4.58 ± 0.71 | 20.01 ± 0.97 | 25.62 ± 0.82 |
| pbo_v2_beta1 | 2.20 ± 0.58 | 4.81 ± 0.55 | 1.66 ± 0.19 | 4.45 ± 0.21 | 7.48 ± 0.53 | 27.64 ± 1.38 | 31.62 ± 0.48 |
| bope | 7.94 ± 1.22 | 9.53 ± 1.74 | 23.1 ± 12.6 | 71.2 ± 63.7 (med 8.6) | 22.31 ± 3.70 | 416 ± 163 | 60.1 ± 7.2 |
| centre (ref.) | 9.26 | 11.30 | 17.97 | 12.12 | 16.78 | 33.86 | 36.11 |

**D = pbo_v3_knownS − ours_v3_knownS** (positive means ours is better):

| Cell | D | CI | wins | p(D > 0) |
| --- | --- | --- | --- | --- |
| TRUSS25g | +1.06 ± 0.46 | +0.03 … +2.09 | 9/1 | 0.014 |
| TRUSS25 | +0.63 ± 0.72 | −1.00 … +2.26 | 7/3 | 0.19 |
| TRUSS72g | −32.2 ± 31.5 (median −0.07) | −103 … +39 | 5/5 | 0.81 |
| TRUSS72 | −128.4 ± 48.4 (median −57.5) | −238 … −19 | 1/9 | 0.998 |
| TRUSS120 | −1.33 ± 1.51 (median −2.6) | −4.75 … +2.09 | 2/8 | 0.84 |
| TRUSS72 ttm (sec.) | −574 ± 193 | — | 2/8 | 0.997 |
| TRUSS120 ttm (sec.) | −25.1 ± 6.5 | — | 2/8 | 0.997 |

- **T1 / C1** (primary): per seed, the mean of D over TRUSS25/72/120 is **−43.0 ± 16.1** (CI −79.3 … −6.7). It is **negative in 10/10
  seeds**, and the exact one-sided p is **1.000**. Per problem p = 0.19 / 0.998 / 0.84, Holm 0.56 / 1 / 1. Leaving out TRUSS72 gives −0.35,
  so the pooled value is still ≤ 0 without the outlier cell. Each of the three refutation conditions holds on its own: p > 0.05, pooled D < 1,
  and D ≤ 0 on two of the three structures. **C1 NOT MET (refuted).**
- **T2 / C2**: the per-seed mean of D(ungrouped) − D(grouped) is −48.3 ± 32.7, 1/9 seeds, p = 0.98 (25-bar −0.43, p = 0.62; 72-bar
  −96.2). **NOT MET.**
- **C3** (g∘h part of ours_v3_knownS within 1 s of BOPE's on every primary cell): ours − bope = +0.30 (25g), +0.48 (25),
  +20.0 (72g), +65.1 (72), +3.42 (120). The gap is above 1 s on three primary cells, and refutation needs more than one. **NOT MET.**
  The failure at d = 120 was anticipated in notes/33; the failures on the 72-bar cells were not.
- **C4** (|pooled sdc_knownS − ours_knownS| < 0.5 at d ≥ 25): pooled **−44.3 ± 16.3**, with sdc better in 10/10 seeds. Per cell,
  sdc_knownS is better on TRUSS72 (−130.7, p = 0.002) and TRUSS120 (−4.50 ± 1.24, 9/10, p = 0.005). The registered refutation
  (ours better by ≥ 0.5) is not triggered, but the prediction of |·| < 0.5 fails in the opposite direction. **NOT MET.**
- **C5** (not told S: pooled D′ = pbo_v3 − ours_v3 in (0, 1)): **+1.87 ± 0.47**, 10/10 seeds, p = 0.001 (TRUSS25 +3.85,
  TRUSS72 −0.62, TRUSS120 +2.37). This is ≥ 1 s, the registered "unexpected positive". **NOT MET, in the positive direction.**
- Secondary analyses as registered: D against the best preference-only arm per cell, pooled −43.8 ± 16.2 (p = 0.999). d = 120 alone:
  D = −1.33 ± 1.51, 2/8 seeds. The target_then_min cells: D = −574 and −25 (2/8 seeds each). ours_v3_knownS beats bope on
  TRUSS25g/25/120 (10/10 seeds each, +7.0 / +5.7 / +12.9 s) but not on the 72-bar cells. Being told S (ours_v3 − ours_v3_knownS) helps on
  TRUSS25g (+0.35) and TRUSS25 (+0.23), and hurts everywhere else (−3.8 at TRUSS120, −129 at TRUSS72, −29 at TRUSS120 ttm).

## 6. Anomalies

1. **Catastrophic recommendations by `ours_v3_knownS` (and `bope`) on the 72-bar and 120-bar trusses.** The regrets run to
   hundreds or thousands of s, and the cube centre's regret is 12–36 s. Seeds with final regret above the centre regret:
   ours_v3_knownS 7/10 on TRUSS72 cheb, 7/10 on TRUSS72 ttm, 8/10 on TRUSS120 ttm, 1/10 on TRUSS72g. bope 2/10, 6/10, 8/10,
   1/10, plus 5/10 on TRUSS120 cheb, 5/10 on 25g and 3/10 on 25. No other arm has more than 1/10.
   These recommendations put many member areas at the lower bound: a mean of 20.7 of 72 coordinates (ours_v3_knownS, TRUSS72 cheb)
   and 43.5 of 120 (TRUSS120 ttm), against 3–8 for the other arms. Almost all of the regret is in the g∘h part, i.e. stresses and
   displacements blow up. Both affected arms recommend from outcome-GP models of h. One possible mechanism is that the model extrapolates the weight saving while missing the stress/displacement blow-up near the
   lower bound, but that is a **hypothesis I have not verified.**
   sdc_v3_knownS and ours_v3 (same simulation budget, separate runs) do not show this. Rescoring confirms the logged values, so this is a real
   behaviour of the frozen method on this task, not a logging error. The rank-based tests (T1 0/10 seeds) and the medians (TRUSS72 D median −57.5)
   show the T1 failure is not just a couple of outliers. On TRUSS72g it is one seed (317 s); the median D there is −0.07.
2. Screening near-maximiser value for TRUSS72 Chebyshev, U = u_opt + 0.04 s (§2). Not reproduced; does not affect paired differences.
3. Block A's `bope` on CC lin has one large-regret seed (mean 1.77, median 0.26). This seed drives A1's negative gap and A3's |·|.
4. One fit failure (bope, TRUSS25, seed 8). The slurm error files have non-Q1–Q9 names (§1). No missing runs, budget mismatches,
   negative regrets or early stops.

## 7. Verdicts

| Criterion | Verdict | Key numbers |
| --- | --- | --- |
| A1 PBO gap reproduces | **NOT MET (refuted)** | restricted − bope ≥ 1 in 0/4 cells; 3 cells within 1 s_ref |
| A2 matched PBO closes gap | moot (A1 failed); formally 3/4 and pooled −0.53 for pbo_v3 | gap ≈ 0 |
| A3 ours ≡ BOPE at λ = 0 | **NOT MET** (equivalence not shown); ours not worse (p = 0.84) | mean |Δ| 0.83; TOST p 0.053 / 0.001 |
| B1 BOPE ≥ 7 s | **MET** | 10.2–21.8; min seed 9.99 |
| B2 ours_v3, pbo_v3 ≤ 1 s; |Δ| < 0.5 | **NOT MET** | ours_v3 1.14 on CC pwl; pooled −0.25 (pbo_v3 better) |
| B3 knownS pair | **NOT MET** (sign, −0.01 ± 0.09: tie); sdc part met (0.22) | |
| B4 restricted − pbo_v3 ≥ 1 | **NOT MET** | +0.54 ± 0.07, 10/10, p = 0.001 |
| C1 / T1 (primary) | **NOT MET (refuted)** | pooled D −43.0 ± 16.1; 0/10 seeds positive; p = 1.0; D > 0 only on TRUSS25 |
| C2 / T2 | **NOT MET** | −48.3 ± 32.7, p = 0.98 |
| C3 g∘h within 1 s of BOPE | **NOT MET** | > 1 s on 72g, 72, 120 |
| C4 ours ≈ sdc_knownS | **NOT MET** (ours much worse; registered refutation direction not triggered) | −44.3 ± 16.3, sdc better 10/10 |
| C5 not told S: 0 < D′ < 1 | **NOT MET (D′ ≥ 1, unexpected positive)** | +1.87 ± 0.47, 10/10, p = 0.001 |
| Screening (truss cells) | all 7 pass the registered rule | TRUSS72/120 cheb carry the near-maximiser caveat |

## 8. What the paper can honestly say

- In BOPE's own setting (λ = 0, BOPE's vehicle-safety and car-cab utilities, 10 % flips), every method, including plain
  preference-only BO, gets within about 1 s_ref of the optimum, and the optimum is at or near a cube vertex. **We did not reproduce
  BOPE's reported advantage over a PBO baseline.** Our implementation of their restricted PBO-TS baseline is within 1 s_ref of BOPE in 3 of 4
  cells. Our method was not worse than BOPE there, but with 10 seeds we could not show equivalence.
- With an unmeasured part added to BOPE's problems at native d, BOPE, which ignores it, loses ≥ 10 s in every cell. Every method that
  compares designs reaches ≤ about 1 s. At native d our method has no advantage over matched preference-only BO, which is slightly
  ahead (−0.25 s pooled).
- **On the naturally high-dimensional trusses, the pre-registered primary claim fails.** Told S, our method is *not* better
  than matched preference-only BO: pooled D = −43 s, negative in every seed. On the 72-bar truss (both utilities) and the
  120-bar target_then_min cell it often recommends designs worse than the cube centre, with many member areas at the lower bound. BOPE
  shows the same failure, and the simulator + design-duel composite told S does not. Its advantage over PBO is positive only on the 25-bar
  structure (+1.06 grouped, p = 0.014; +0.63 ungrouped, n.s.), and it does not grow with d.
- Not pre-registered as a claim, and the opposite of C5's prediction: *without* S, `ours_v3` beats `pbo_v3` on the ungrouped
  trusses by +1.87 s pooled (10/10 seeds; +3.85 at d = 25, +2.37 at d = 120, −0.62 at d = 72). `sim_design_composite_v3(_knownS)`
  and `ours_v2_beta1` are as good or better. This is a secondary, unregistered direction. It cannot replace the failed primary test.
- The truss result must not be described as support for "simulator + design duels + known S" on a naturally high-dimensional
  problem. Per notes/33, that was the only thing a pass would have supported, and it did not pass.
