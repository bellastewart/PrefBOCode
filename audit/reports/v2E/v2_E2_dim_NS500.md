# Audit report — /pscratch/sd/i/istewart/prefbo_runs/v2_E2_dim_NS500

Generated 2026-11-30 15:25 by `audit/audit.py` (audit seed 20261130). Logs: 60 runs, 2 task(s). Code dir: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521` (snapshot bdad7f6e3f9c). Wall time 14 s.

## Verdict: **WARN**

| check | status | FAIL | CANNOT AUDIT | WARN | not checkable |
| --- | --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | WARN | 0 | 0 | 3 | 3 |
| B. Simulated human (calibration, orientation, dependence, query quality) | WARN | 0 | 0 | 2 | 0 |
| C. Information access and budgets | WARN | 0 | 0 | 2 | 1 |
| D. Completeness, balance, mixtures | WARN | 0 | 0 | 1 | 0 |
| E. Model health | WARN | 0 | 0 | 3 | 3 |
| F. Determinism (reruns) | NA | 0 | 0 | 0 | 1 |
| G. Statistics (independent recomputation) | WARN | 0 | 0 | 1 | 1 |
| H. Metamorphic tests on the code | NA | 0 | 0 | 0 | 1 |

## A. Ground truth (U, regret, optimum, reference levels) — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: boundary optimum — 46/50 coordinates of x* on a bound; best cube corner has regret 5.1 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: 3 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1378, centre 0.2504, BOPE floor 0.5525)
  - bope (0.5422, n = 10): centre, best of 530 random, best corner; ours_v2_beta1 (0.1523, n = 10): best corner; sim_design_composite_v2_beta1 (0.1789, n = 10): best of 620 random, best corner
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0969, centre 0.1387, BOPE floor 0.1789)
  - bope (0.2120, n = 10): centre, best of 530 random, best corner
- **NA** the lift matrix is not in the logs (field to add: `lift_matrix`)
- **NA** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **INFO** recomputed: U at 720 recommendations (max |diff| 3.3e-16), 720 regrets (max 3.3e-16), 30600 simulation outputs (max 3.3e-16), 0 oracle values (max 0.0e+00)
- **PASS** RE33: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00)
- **PASS** RE37: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: logged noise_scale_s equals the audit's recomputation (0.02696442769)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: logged c_a equals the audit's recomputation (1.460621257)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: logged std_g equals the audit's recomputation (0.1003787061)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.1e-16)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: the code's lift matrix (4 x 50) satisfies its written definition (disjoint supports, variable j in group j, group sizes within one, rows sum to one, weight ratio ≤ 3)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = 0.00e+00)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: audit optimiser started at the logged x_opt improves it by 1.39e-17 (5.1e-16 s)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: logged u_opt agrees with the audit's own optimum (audit − log = 1.39e-17 = 5.1e-16 s; best by the logged x_opt (the audit's own starts were worse by 2.08e-17))
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: reference levels written in the logs (`refs`: BOPE floor 0.55246, best corner 0.13784) agree with the audit's (0.55246, 0.13784) (lifted: floor is set-valued; logged 0.5525, audit's representative 0.5525)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: logged c_a equals the audit's recomputation (1.115025149)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 2.2e-16)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.1e-16)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: the code's lift matrix (4 x 50) satisfies its written definition (disjoint supports, variable j in group j, group sizes within one, rows sum to one, weight ratio ≤ 3)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = 0.00e+00)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: logged u_opt agrees with the audit's own optimum (audit − log = 0.00e+00 = 0.0e+00 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: reference levels written in the logs (`refs`: BOPE floor 0.17888, best corner 0.09688) agree with the audit's (0.17888, 0.09694) (lifted: floor is set-valued; logged 0.1789, audit's representative 0.1789) (best corner is a search bound at this dimension: logged 0.09688, audit 0.09694; the log has the better vertex)

**Reference levels per task (regret in U units and in noise scales s; all from the audit's own optimum)**

| task | s | sd(U)/s | BT error, random pairs | x* coords on bound | BOPE floor | best corner | centre |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | 0.02696 | 3.7 | 10.4 % | 46/50 | 0.5525 (20.5 s) (set-valued argmax; group-constant representative) | 0.1378 (5.1 s) (upper bound) | 0.2504 (9 s) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | 0.01644 | 5.0 | 7.7 % | 22/50 | 0.1789 (10.9 s) (set-valued argmax; group-constant representative) | 0.0969 (5.9 s) (upper bound) | 0.1387 (8 s) |

**Methods against the reference levels (design count N = N_S + 2 N_D; 'seeds below' = seeds whose final regret is below the level)**

| task | method | seeds | mean final regret | N | E[best of N random] | seeds below best corner | seeds below BOPE floor | levels NOT beaten in mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | bope | 10 | 0.5422 | 530 | 0.1763 | 0/10 | 1/10 | centre, best of 530 random, best corner |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | 10 | 0.1523 | 603 | 0.1750 | 4/10 | 10/10 | best corner |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0.1789 | 620 | 0.1747 | 0/10 | 10/10 | best of 620 random, best corner |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | bope | 10 | 0.2120 | 530 | 0.0827 | 0/10 | 4/10 | centre, best of 530 random, best corner |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | 10 | 0.0672 | 595 | 0.0820 | 9/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0.0677 | 620 | 0.0818 | 9/10 | 10/10 | – |

## B. Simulated human (calibration, orientation, dependence, query quality) — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: for 2 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 81 % (median |gap| 14.3 s); ours_v2_beta1 [O] 63 % (median |gap| 3.5 s)
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: for 2 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 85 % (median |gap| 15.3 s); ours_v2_beta1 [O] 73 % (median |gap| 5.0 s)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: bope [O] n = 600: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.65, agreement 0.960 vs expected 0.963, scale multiplier 1.07)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: ours_v2_beta1 [D] n = 517: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -1.71, agreement 0.861 vs expected 0.851, scale multiplier 1.06)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: ours_v2_beta1 [O] n = 83: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.45, agreement 0.904 vs expected 0.916, scale multiplier 1.09)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: sim_design_composite_v2_beta1 [D] n = 600: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.88, agreement 0.832 vs expected 0.837, scale multiplier 1.03)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: bope [O] n = 600: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.29, agreement 0.962 vs expected 0.958, scale multiplier 1.05)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: ours_v2_beta1 [D] n = 474: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +2.09, agreement 0.871 vs expected 0.859, scale multiplier 0.88)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: ours_v2_beta1 [O] n = 126: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +1.23, agreement 0.944 vs expected 0.941, scale multiplier 1.48)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: sim_design_composite_v2_beta1 [D] n = 600: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.07, agreement 0.847 vs expected 0.844, scale multiplier 1.12)
- **PASS** all O-comparisons pooled (n = 1409, 600 independent human draws (seed × comparison index) shared across runs): cluster-robust z = +1.07, p = 0.286 (naive z assuming independent runs: +1.17)
- **PASS** all D-comparisons pooled (n = 2191, 600 independent human draws (seed × comparison index) shared across runs): cluster-robust z = +0.43, p = 0.664 (naive z assuming independent runs: +0.62)

**Simulated human: calibration, orientation, dependence (per task, method, query type)**

| task | method | type | n | observed P(first) | expected | z | agreement with true order (obs / exp) | fitted 1/s multiplier | dependence on a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | bope | O | 600 | 0.518 | 0.514 | +0.65 (MC) | 0.960 / 0.963 | 1.07 (p=0.67) | weight of a: -0.10 (should be 0; LR p = 0.082; logL(g) − logL(g + a) = +306.3) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | D | 517 | 0.515 | 0.538 | -1.71 (z) | 0.861 / 0.851 | 1.06 (p=0.59) | weight of a: 1.02 (should be 1; LR p = 0.73; logL(U) − logL(g∘h only) = +357.0) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | O | 83 | 0.482 | 0.470 | +0.45 (MC) | 0.904 / 0.916 | 1.09 (p=0.7) | weight of a: -0.07 (should be 0; LR p = 0.37; logL(g) − logL(g + a) = +120.3) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 600 | 0.555 | 0.543 | +0.88 (z) | 0.832 / 0.837 | 1.03 (p=0.71) | weight of a: 1.08 (should be 1; LR p = 0.17; logL(U) − logL(g∘h only) = +470.5) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | bope | O | 600 | 0.550 | 0.548 | +0.29 (MC) | 0.962 / 0.958 | 1.05 (p=0.77) | weight of a: -0.04 (should be 0; LR p = 0.4; logL(g) − logL(g + a) = +307.1) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | D | 474 | 0.574 | 0.544 | +2.09 (z) | 0.871 / 0.859 | 0.88 (p=0.26) | weight of a: 0.88 (should be 1; LR p = 0.1; logL(U) − logL(g∘h only) = +210.1) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | O | 126 | 0.556 | 0.532 | +1.23 (MC) | 0.944 / 0.941 | 1.48 (p=0.14) | weight of a: 0.02 (should be 0; LR p = 0.78; logL(g) − logL(g + a) = +104.4) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 600 | 0.583 | 0.582 | +0.07 (z) | 0.847 / 0.844 | 1.12 (p=0.27) | weight of a: 1.02 (should be 1; LR p = 0.78; logL(U) − logL(g∘h only) = +262.1) |

**Query quality**

| task | method | type | n | foregone (|gap| > 3 s) | median |gap| / s | near-duplicate | repeated pair | comparison designs on a cube vertex |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | bope | O | 600 | 81 % | 14.3 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | D | 517 | 42 % | 2.4 | 0.0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | O | 83 | 63 % | 3.5 | 0.0 % | 2 % | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 600 | 39 % | 2.1 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | bope | O | 600 | 85 % | 15.3 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | D | 474 | 46 % | 2.7 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | O | 126 | 73 % | 5.0 | 0.0 % | 1 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 600 | 44 % | 2.3 | 0.0 % | 0 % | 0 % |

**Binned reliability, all O-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 500 | 0.001 | 0.002 | +0.90 |
| [0.02, 0.10) | 63 | 0.049 | 0.032 | -0.65 |
| [0.10, 0.30) | 63 | 0.200 | 0.206 | +0.13 |
| [0.30, 0.50) | 42 | 0.380 | 0.476 | +1.29 |
| [0.50, 0.70) | 33 | 0.613 | 0.636 | +0.27 |
| [0.70, 0.90) | 72 | 0.810 | 0.833 | +0.51 |
| [0.90, 0.98) | 60 | 0.953 | 0.967 | +0.51 |
| [0.98, 1.00) | 576 | 0.999 | 1.000 | +0.78 |

**Binned reliability, all D-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 321 | 0.004 | 0.006 | +0.66 |
| [0.02, 0.10) | 140 | 0.054 | 0.050 | -0.21 |
| [0.10, 0.30) | 246 | 0.190 | 0.187 | -0.13 |
| [0.30, 0.50) | 237 | 0.399 | 0.401 | +0.07 |
| [0.50, 0.70) | 281 | 0.595 | 0.612 | +0.58 |
| [0.70, 0.90) | 298 | 0.803 | 0.815 | +0.54 |
| [0.90, 0.98) | 210 | 0.946 | 0.943 | -0.20 |
| [0.98, 1.00) | 458 | 0.996 | 1.000 | +1.32 |

## C. Information access and budgets — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'bope': '530.0', 'ours_v2_beta1': '500.0', 'sim_design_composite_v2_beta1': '500.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'bope': '530.0', 'ours_v2_beta1': '500.0', 'sim_design_composite_v2_beta1': '500.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **NA** λ-invariance of methods without design comparisons: no such method was run independently at two values of λ in this directory
- **PASS** per-run information access, counts and budgets: 0 violation(s) in 60 runs
- **PASS** initial designs identical across methods (and λ) for the same problem/dimension/seed: 20/20 (problem, seed) cells consistent

**Query counts per task and method (mean [min–max] over seeds)**

| task | method | runs | N_S | N_O | N_D |
| --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | bope | 10 | 530.0 [530–530] | 60.0 [60–60] | 0.0 [0–0] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | 10 | 500.0 [500–500] | 8.3 [2–18] | 51.7 [42–58] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 500.0 [500–500] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | bope | 10 | 530.0 [530–530] | 60.0 [60–60] | 0.0 [0–0] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | 10 | 500.0 [500–500] | 12.6 [2–30] | 47.4 [30–58] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 500.0 [500–500] | 0.0 [0–0] | 60.0 [60–60] |

## D. Completeness, balance, mixtures — WARN

- **WARN** mixed engines in one directory: {'pilot': ['bope'], 'v2': ['ours_v2_beta1', 'sim_design_composite_v2_beta1']}
- **PASS** 60/60 logs have the full checkpoint sequence
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: 3 methods, identical seed set (10 seeds) for all
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: 3 methods, identical seed set (10 seeds) for all
- **PASS** all 60 runs of the task list (lines for this directory) have a log
- **PASS** library versions: 1 distinct set(s)
- **PASS** one thread count (1) for all runs
- **PASS** one code version for all logs: 584c521550c7dbea (written over 48 min)

**Seeds present per task and method**

| task | method | n | seeds | missing vs union |
| --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |

## E. Model health — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: amplitude shrinkage at the final checkpoint for 3 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.48; ours_v2_beta1: slope_U = 0.18, slope_a = 0.17; sim_design_composite_v2_beta1: slope_U = 0.22, slope_gh = 0.11, slope_a = 0.21
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: amplitude shrinkage at the final checkpoint for 3 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.49; ours_v2_beta1: slope_U = 0.15, slope_a = 0.10; sim_design_composite_v2_beta1: slope_U = 0.17, slope_gh = 0.43, slope_a = 0.14
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: bope — final recommendation is an exact cube vertex in 4/10 runs (true optimum is not a vertex: 46/50 coordinates on a bound); its regret is then the regret of a corner (best corner: 0.1378), not evidence of learning
- **NA** hyperparameter bounds/priors are not logged: pile-up at the directory-wide extreme is used as a proxy for 'at bound'
- **NA** identical-queries-across-λ: only one λ per method in this directory
- **NA** fields absent from the logs that would make model-health checks direct: `hyperparameters` (kernel hyperparameters after every fit, with their bounds/priors); `fit_log` (per-fit convergence flag, iterations, gradient norm); `env` (OMP/MKL thread env, hostname, device)
- **INFO** identical-trajectory test across methods done for every method pair with common seeds
- **PASS** non-finite values: 0 log(s) affected

**Fit status (as logged)**

| method | runs | non-converged fits / run | per human comparison | fit exceptions | other events |
| --- | --- | --- | --- | --- | --- |
| bope | 20 | 0.0 | 0.00 | 0 | – |
| ours_v2_beta1 | 20 | 0.0 | 0.00 | 0 | – |
| sim_design_composite_v2_beta1 | 20 | 0.0 | 0.00 | 0 | – |

**Logged hyperparameters (checkpoint diagnostics); pile-up = share within 1 % of the directory-wide min / max**

| hyperparameter | method | n values | min | median | max | at min | at max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ls_a | ours_v2_beta1 | 12000 | 0.107 | 1.793 | 3.595 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_beta1 | 12000 | 0.104 | 2.022 | 3.519 | 0 % | 0 % |
| rho | ours_v2_beta1 | 240 | 0.276 | 1.312 | 2.867 | 0 % | 0 % |
| rho | sim_design_composite_v2_beta1 | 240 | 0.226 | 1.449 | 3.119 | 0 % | 0 % |
| s2 | ours_v2_beta1 | 240 | 1.821 | 6.800 | 25.318 | 0 % | 0 % |
| s2 | sim_design_composite_v2_beta1 | 240 | 1.926 | 4.538 | 17.178 | 0 % | 0 % |

**Logged model diagnostics at the final checkpoint (mean over seeds; computed by pmpbo, not re-derived)**

| task | method | slope Û | slope ĝĥ | slope â | corr â | corr Û | corr ĝĥ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | bope | – | 0.48 | – | – | 0.07 | 0.81 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | 0.18 | 0.55 | 0.17 | 0.46 | 0.46 | 0.94 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.22 | 0.11 | 0.21 | 0.58 | 0.58 | 0.74 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | bope | – | 0.49 | – | – | 0.22 | 0.57 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | 0.15 | 0.54 | 0.10 | 0.48 | 0.57 | 0.88 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.17 | 0.43 | 0.14 | 0.52 | 0.58 | 0.86 |

**Recommendations: cube corners and frozen recommendations**

| task | method | runs | final rec on exact vertex | final-rec coords exactly 0/1 | x* coords on bound | compared designs on vertex | frozen over 2nd half | never changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | bope | 10 | 4/10 | 98 % | 46/50 | – | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | 10 | 0/10 | 11 % | 46/50 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0/10 | 3 % | 46/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | bope | 10 | 0/10 | 64 % | 22/50 | – | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | 10 | 0/10 | 12 % | 22/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0/10 | 11 % | 22/50 | 0 % | 0 % | 0 % |

## F. Determinism (reruns) — NA

- **NA** determinism not checked in this invocation (use --rerun K --code-dir DIR)

## G. Statistics (independent recomputation) — WARN

- **WARN** 2 different tasks in this directory share λ = 1 (RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60; RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60): a summary or figure keyed by (λ, method) would overwrite or pool runs of different tasks — check the project's summary with --diff-summary
- **NA** no project summary given (--diff-summary FILE): the audit's tables were not diffed against the project's
- **INFO** statistics written to reports/v2E/v2_E2_dim_NS500_stats.csv (one row per task × method × checkpoint, and per method pair)
- **PASS** independent statistics computed per task for 2 task(s); nothing is pooled across tasks; paired differences use the seed intersection

**RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.02696**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.4856 ± 0.0212 | 0.5412 ± 0.0177 | 0.5422 ± 0.0158 | 20.11 | 0.5563 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.2177 ± 0.0120 | 0.1731 ± 0.0055 | 0.1523 ± 0.0096 | 5.65 | 0.1462 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.2269 ± 0.0100 | 0.1968 ± 0.0055 | 0.1789 ± 0.0057 | 6.63 | 0.1770 |

**RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.3899 ± 0.0160 | +14.46 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.3633 ± 0.0152 | +13.47 | 0/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0266 ± 0.0097 | -0.99 | 8/10 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.2109 ± 0.0220 | 0.1983 ± 0.0257 | 0.2120 ± 0.0230 | 12.89 | 0.1932 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0890 ± 0.0087 | 0.0795 ± 0.0060 | 0.0672 ± 0.0073 | 4.09 | 0.0638 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0934 ± 0.0046 | 0.0797 ± 0.0056 | 0.0677 ± 0.0057 | 4.12 | 0.0665 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.1448 ± 0.0282 | +8.81 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.1443 ± 0.0231 | +8.78 | 0/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0005 ± 0.0098 | -0.03 | 5/10 |

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
