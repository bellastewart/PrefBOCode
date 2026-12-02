# Audit report — /pscratch/sd/i/istewart/prefbo_runs/v2_E2_dim_NS200

Generated 2026-11-30 15:24 by `audit/audit.py` (audit seed 20261130). Logs: 60 runs, 2 task(s). Code dir: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521` (snapshot bdad7f6e3f9c). Wall time 13 s.

## Verdict: **WARN**

| check | status | FAIL | CANNOT AUDIT | WARN | not checkable |
| --- | --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | WARN | 0 | 0 | 4 | 3 |
| B. Simulated human (calibration, orientation, dependence, query quality) | WARN | 0 | 0 | 2 | 0 |
| C. Information access and budgets | WARN | 0 | 0 | 2 | 1 |
| D. Completeness, balance, mixtures | WARN | 0 | 0 | 1 | 0 |
| E. Model health | WARN | 0 | 0 | 4 | 3 |
| F. Determinism (reruns) | NA | 0 | 0 | 0 | 1 |
| G. Statistics (independent recomputation) | WARN | 0 | 0 | 1 | 1 |
| H. Metamorphic tests on the code | NA | 0 | 0 | 0 | 1 |

## A. Ground truth (U, regret, optimum, reference levels) — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: boundary optimum — 16/20 coordinates of x* on a bound; best cube corner has regret 5.9 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1587, centre 0.2224, BOPE floor 0.5245)
  - bope (0.5109, n = 10): centre, best of 230 random, best corner
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: boundary optimum — 11/20 coordinates of x* on a bound; best cube corner has regret 5.7 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0932, centre 0.1338, BOPE floor 0.1740)
  - bope (0.1998, n = 10): centre, best of 230 random, best corner
- **NA** the lift matrix is not in the logs (field to add: `lift_matrix`)
- **NA** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **INFO** recomputed: U at 720 recommendations (max |diff| 2.2e-16), 720 regrets (max 2.5e-16), 12602 simulation outputs (max 3.3e-16), 0 oracle values (max 0.0e+00)
- **PASS** RE33: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00)
- **PASS** RE37: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: logged noise_scale_s equals the audit's recomputation (0.02696442769)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: logged c_a equals the audit's recomputation (1.460621257)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: logged std_g equals the audit's recomputation (0.1003787061)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.1e-16)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: the code's lift matrix (4 x 20) satisfies its written definition (disjoint supports, variable j in group j, group sizes within one, rows sum to one, weight ratio ≤ 3)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = 0.00e+00)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: logged u_opt agrees with the audit's own optimum (audit − log = 5.55e-17 = 2.1e-15 s; best by audit optimiser (lbfgs))
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: reference levels written in the logs (`refs`: BOPE floor 0.52451, best corner 0.15875) agree with the audit's (0.52451, 0.15875) (lifted: floor is set-valued; logged 0.5245, audit's representative 0.5245)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: logged c_a equals the audit's recomputation (1.115025149)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 2.2e-16)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.1e-16)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: the code's lift matrix (4 x 20) satisfies its written definition (disjoint supports, variable j in group j, group sizes within one, rows sum to one, weight ratio ≤ 3)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = 0.00e+00)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: logged u_opt agrees with the audit's own optimum (audit − log = 2.78e-17 = 1.7e-15 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: reference levels written in the logs (`refs`: BOPE floor 0.17508, best corner 0.09284) agree with the audit's (0.17401, 0.09319) (lifted: floor is set-valued; logged 0.1751, audit's representative 0.1740) (best corner is a search bound at this dimension: logged 0.09284, audit 0.09319; the log has the better vertex)

**Reference levels per task (regret in U units and in noise scales s; all from the audit's own optimum)**

| task | s | sd(U)/s | BT error, random pairs | x* coords on bound | BOPE floor | best corner | centre |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | 0.02696 | 3.6 | 10.3 % | 16/20 | 0.5245 (19.5 s) (set-valued argmax; group-constant representative) | 0.1587 (5.9 s) (upper bound) | 0.2224 (8 s) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | 0.01644 | 5.5 | 7.1 % | 11/20 | 0.1740 (10.6 s) (set-valued argmax; group-constant representative) | 0.0932 (5.7 s) (upper bound) | 0.1338 (8 s) |

**Methods against the reference levels (design count N = N_S + 2 N_D; 'seeds below' = seeds whose final regret is below the level)**

| task | method | seeds | mean final regret | N | E[best of N random] | seeds below best corner | seeds below BOPE floor | levels NOT beaten in mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | 10 | 0.5109 | 230 | 0.1501 | 0/10 | 1/10 | centre, best of 230 random, best corner |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | 10 | 0.0710 | 312 | 0.1460 | 10/10 | 10/10 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0.0945 | 320 | 0.1457 | 9/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | 10 | 0.1998 | 230 | 0.0717 | 0/10 | 3/10 | centre, best of 230 random, best corner |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | 10 | 0.0306 | 297 | 0.0691 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0.0329 | 320 | 0.0684 | 10/10 | 10/10 | – |

## B. Simulated human (calibration, orientation, dependence, query quality) — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: for 2 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 86 % (median |gap| 18.3 s); ours_v2_beta1 [O] 76 % (median |gap| 6.5 s)
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: for 2 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 79 % (median |gap| 18.1 s); ours_v2_beta1 [O] 78 % (median |gap| 6.2 s)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: bope [O] n = 600: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +1.09, agreement 0.977 vs expected 0.977, scale multiplier 0.97)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: ours_v2_beta1 [D] n = 559: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.54, agreement 0.837 vs expected 0.841, scale multiplier 0.96)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: ours_v2_beta1 [O] n = 41: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.45, agreement 0.927 vs expected 0.940, scale multiplier 1.54)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: sim_design_composite_v2_beta1 [D] n = 600: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -0.91, agreement 0.852 vs expected 0.843, scale multiplier 1.11)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: bope [O] n = 600: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.75, agreement 0.945 vs expected 0.946, scale multiplier 1.02)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: ours_v2_beta1 [D] n = 484: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +1.06, agreement 0.851 vs expected 0.845, scale multiplier 1.07)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: ours_v2_beta1 [O] n = 116: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -0.53, agreement 0.974 vs expected 0.957, scale multiplier 1.50)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: sim_design_composite_v2_beta1 [D] n = 600: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -1.51, agreement 0.883 vs expected 0.852, scale multiplier 1.20)
- **PASS** all O-comparisons pooled (n = 1357, 600 independent human draws (seed × comparison index) shared across runs): cluster-robust z = +0.97, p = 0.332 (naive z assuming independent runs: +1.08)
- **PASS** all D-comparisons pooled (n = 2243, 600 independent human draws (seed × comparison index) shared across runs): cluster-robust z = -0.35, p = 0.729 (naive z assuming independent runs: -0.49)

**Simulated human: calibration, orientation, dependence (per task, method, query type)**

| task | method | type | n | observed P(first) | expected | z | agreement with true order (obs / exp) | fitted 1/s multiplier | dependence on a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | O | 600 | 0.510 | 0.504 | +1.09 (MC) | 0.977 / 0.977 | 0.97 (p=0.83) | weight of a: 0.05 (should be 0; LR p = 0.32; logL(g) − logL(g + a) = +265.2) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | D | 559 | 0.551 | 0.543 | +0.54 (z) | 0.837 / 0.841 | 0.96 (p=0.67) | weight of a: 0.93 (should be 1; LR p = 0.15; logL(U) − logL(g∘h only) = +398.3) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | O | 41 | 0.390 | 0.376 | +0.45 (MC) | 0.927 / 0.940 | 1.54 (p=0.42) | weight of a: -0.05 (should be 0; LR p = 0.88; logL(g) − logL(g + a) = +60.5) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 600 | 0.522 | 0.534 | -0.91 (z) | 0.852 / 0.843 | 1.11 (p=0.27) | weight of a: 1.04 (should be 1; LR p = 0.43; logL(U) − logL(g∘h only) = +500.2) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | O | 600 | 0.508 | 0.502 | +0.75 (MC) | 0.945 / 0.946 | 1.02 (p=0.9) | weight of a: 0.05 (should be 0; LR p = 0.24; logL(g) − logL(g + a) = +274.5) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | D | 484 | 0.537 | 0.522 | +1.06 (z) | 0.851 / 0.845 | 1.07 (p=0.57) | weight of a: 0.91 (should be 1; LR p = 0.22; logL(U) − logL(g∘h only) = +158.6) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | O | 116 | 0.612 | 0.621 | -0.53 (MC) | 0.974 / 0.957 | 1.50 (p=0.2) | weight of a: -0.06 (should be 0; LR p = 0.41; logL(g) − logL(g + a) = +73.6) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 600 | 0.512 | 0.531 | -1.51 (z) | 0.883 / 0.852 | 1.20 (p=0.06) | weight of a: 1.07 (should be 1; LR p = 0.22; logL(U) − logL(g∘h only) = +311.3) |

**Query quality**

| task | method | type | n | foregone (|gap| > 3 s) | median |gap| / s | near-duplicate | repeated pair | comparison designs on a cube vertex |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | O | 600 | 86 % | 18.3 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | D | 559 | 37 % | 2.2 | 0.0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | O | 41 | 76 % | 6.5 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 600 | 39 % | 2.1 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | O | 600 | 79 % | 18.1 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | D | 484 | 44 % | 2.4 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | O | 116 | 78 % | 6.2 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 600 | 41 % | 2.4 | 0.0 % | 0 % | 0 % |

**Binned reliability, all O-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 523 | 0.001 | 0.000 | -0.56 |
| [0.02, 0.10) | 57 | 0.056 | 0.035 | -0.69 |
| [0.10, 0.30) | 52 | 0.176 | 0.250 | +1.42 |
| [0.30, 0.50) | 34 | 0.418 | 0.441 | +0.27 |
| [0.50, 0.70) | 31 | 0.593 | 0.710 | +1.33 |
| [0.70, 0.90) | 62 | 0.830 | 0.806 | -0.51 |
| [0.90, 0.98) | 49 | 0.942 | 0.959 | +0.53 |
| [0.98, 1.00) | 549 | 0.999 | 1.000 | +0.71 |

**Binned reliability, all D-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 319 | 0.003 | 0.003 | -0.05 |
| [0.02, 0.10) | 176 | 0.059 | 0.074 | +0.86 |
| [0.10, 0.30) | 296 | 0.197 | 0.172 | -1.08 |
| [0.30, 0.50) | 242 | 0.399 | 0.351 | -1.54 |
| [0.50, 0.70) | 257 | 0.591 | 0.588 | -0.10 |
| [0.70, 0.90) | 314 | 0.800 | 0.815 | +0.67 |
| [0.90, 0.98) | 204 | 0.943 | 0.961 | +1.10 |
| [0.98, 1.00) | 435 | 0.997 | 1.000 | +1.18 |

## C. Information access and budgets — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'bope': '230.0', 'ours_v2_beta1': '200.0', 'sim_design_composite_v2_beta1': '200.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'bope': '230.0', 'ours_v2_beta1': '200.2', 'sim_design_composite_v2_beta1': '200.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **NA** λ-invariance of methods without design comparisons: no such method was run independently at two values of λ in this directory
- **PASS** per-run information access, counts and budgets: 0 violation(s) in 60 runs
- **PASS** initial designs identical across methods (and λ) for the same problem/dimension/seed: 20/20 (problem, seed) cells consistent

**Query counts per task and method (mean [min–max] over seeds)**

| task | method | runs | N_S | N_O | N_D |
| --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | 10 | 230.0 [230–230] | 60.0 [60–60] | 0.0 [0–0] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | 10 | 200.0 [200–200] | 4.1 [2–8] | 55.9 [52–58] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 200.0 [200–200] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | 10 | 230.0 [230–230] | 60.0 [60–60] | 0.0 [0–0] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | 10 | 200.2 [200–201] | 11.6 [8–15] | 48.4 [45–52] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 200.0 [200–200] | 0.0 [0–0] | 60.0 [60–60] |

## D. Completeness, balance, mixtures — WARN

- **WARN** mixed engines in one directory: {'pilot': ['bope'], 'v2': ['ours_v2_beta1', 'sim_design_composite_v2_beta1']}
- **PASS** 60/60 logs have the full checkpoint sequence
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: 3 methods, identical seed set (10 seeds) for all
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: 3 methods, identical seed set (10 seeds) for all
- **PASS** all 60 runs of the task list (lines for this directory) have a log
- **PASS** library versions: 1 distinct set(s)
- **PASS** one thread count (1) for all runs
- **PASS** one code version for all logs: 584c521550c7dbea (written over 24 min)

**Seeds present per task and method**

| task | method | n | seeds | missing vs union |
| --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |

## E. Model health — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: amplitude shrinkage at the final checkpoint for 2 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.36, slope_gh = 0.36, slope_a = 0.34; sim_design_composite_v2_beta1: slope_U = 0.38, slope_gh = 0.19, slope_a = 0.36
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: amplitude shrinkage at the final checkpoint for 2 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.20, slope_gh = 0.46, slope_a = 0.14; sim_design_composite_v2_beta1: slope_U = 0.26, slope_gh = 0.40, slope_a = 0.21
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: bope — final recommendation is an exact cube vertex in 9/10 runs (true optimum is not a vertex: 16/20 coordinates on a bound); its regret is then the regret of a corner (best corner: 0.1587), not evidence of learning
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: bope — recommendation frozen (bit-identical) over the second half of the run in 90 % of runs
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
| ls_a | ours_v2_beta1 | 4800 | 0.176 | 1.337 | 3.434 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_beta1 | 4800 | 0.170 | 1.545 | 3.758 | 0 % | 0 % |
| rho | ours_v2_beta1 | 240 | 0.156 | 1.053 | 2.772 | 0 % | 0 % |
| rho | sim_design_composite_v2_beta1 | 240 | 0.242 | 1.638 | 4.280 | 0 % | 0 % |
| s2 | ours_v2_beta1 | 240 | 2.052 | 8.199 | 23.370 | 0 % | 0 % |
| s2 | sim_design_composite_v2_beta1 | 240 | 2.369 | 5.603 | 22.113 | 0 % | 0 % |

**Logged model diagnostics at the final checkpoint (mean over seeds; computed by pmpbo, not re-derived)**

| task | method | slope Û | slope ĝĥ | slope â | corr â | corr Û | corr ĝĥ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | – | 0.51 | – | – | 0.10 | 0.88 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | 0.36 | 0.36 | 0.34 | 0.63 | 0.63 | 0.83 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.38 | 0.19 | 0.36 | 0.68 | 0.68 | 0.73 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | – | 0.54 | – | – | 0.44 | 0.79 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | 0.20 | 0.46 | 0.14 | 0.53 | 0.66 | 0.98 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.26 | 0.40 | 0.21 | 0.61 | 0.71 | 0.90 |

**Recommendations: cube corners and frozen recommendations**

| task | method | runs | final rec on exact vertex | final-rec coords exactly 0/1 | x* coords on bound | compared designs on vertex | frozen over 2nd half | never changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | 10 | 9/10 | 98 % | 16/20 | – | 90 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | 10 | 0/10 | 38 % | 16/20 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0/10 | 44 % | 16/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | 10 | 0/10 | 60 % | 11/20 | – | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | 10 | 0/10 | 26 % | 11/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0/10 | 25 % | 11/20 | 0 % | 0 % | 0 % |

## F. Determinism (reruns) — NA

- **NA** determinism not checked in this invocation (use --rerun K --code-dir DIR)

## G. Statistics (independent recomputation) — WARN

- **WARN** 2 different tasks in this directory share λ = 1 (RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60; RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60): a summary or figure keyed by (λ, method) would overwrite or pool runs of different tasks — check the project's summary with --diff-summary
- **NA** no project summary given (--diff-summary FILE): the audit's tables were not diffed against the project's
- **INFO** statistics written to reports/v2E/v2_E2_dim_NS200_stats.csv (one row per task × method × checkpoint, and per method pair)
- **PASS** independent statistics computed per task for 2 task(s); nothing is pooled across tasks; paired differences use the seed intersection

**RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.02696**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.4969 ± 0.0168 | 0.5111 ± 0.0134 | 0.5109 ± 0.0136 | 18.95 | 0.5245 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1557 ± 0.0129 | 0.1035 ± 0.0126 | 0.0710 ± 0.0051 | 2.63 | 0.0713 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1977 ± 0.0156 | 0.1439 ± 0.0072 | 0.0945 ± 0.0137 | 3.50 | 0.0779 |

**RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.4400 ± 0.0162 | +16.32 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.4165 ± 0.0219 | +15.44 | 0/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0235 ± 0.0129 | -0.87 | 9/10 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.2008 ± 0.0154 | 0.2014 ± 0.0151 | 0.1998 ± 0.0150 | 12.15 | 0.1812 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0609 ± 0.0138 | 0.0474 ± 0.0042 | 0.0306 ± 0.0058 | 1.86 | 0.0261 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0683 ± 0.0065 | 0.0599 ± 0.0071 | 0.0329 ± 0.0057 | 2.00 | 0.0279 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.1692 ± 0.0145 | +10.29 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.1669 ± 0.0128 | +10.15 | 0/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0023 ± 0.0072 | -0.14 | 7/10 |

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
