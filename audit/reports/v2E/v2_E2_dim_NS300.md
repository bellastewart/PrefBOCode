# Audit report — /pscratch/sd/i/istewart/prefbo_runs/v2_E2_dim_NS300

Generated 2026-11-30 15:24 by `audit/audit.py` (audit seed 20261130). Logs: 60 runs, 2 task(s). Code dir: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521` (snapshot bdad7f6e3f9c). Wall time 12 s.

## Verdict: **WARN**

| check | status | FAIL | CANNOT AUDIT | WARN | not checkable |
| --- | --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | WARN | 0 | 0 | 3 | 3 |
| B. Simulated human (calibration, orientation, dependence, query quality) | WARN | 0 | 0 | 3 | 0 |
| C. Information access and budgets | WARN | 0 | 0 | 2 | 1 |
| D. Completeness, balance, mixtures | WARN | 0 | 0 | 1 | 0 |
| E. Model health | WARN | 0 | 0 | 4 | 3 |
| F. Determinism (reruns) | NA | 0 | 0 | 0 | 1 |
| G. Statistics (independent recomputation) | WARN | 0 | 0 | 1 | 1 |
| H. Metamorphic tests on the code | NA | 0 | 0 | 0 | 1 |

## A. Ground truth (U, regret, optimum, reference levels) — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: boundary optimum — 6/10 coordinates of x* on a bound; best cube corner has regret 6.8 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1826, centre 0.1818, BOPE floor 0.4839)
  - bope (0.4839, n = 10): centre, best of 330 random, best corner
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0870, centre 0.1214, BOPE floor 0.1616)
  - bope (0.1704, n = 10): centre, best of 330 random, best corner
- **NA** the lift matrix is not in the logs (field to add: `lift_matrix`)
- **NA** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **INFO** recomputed: U at 720 recommendations (max |diff| 1.7e-16), 720 regrets (max 2.8e-16), 18601 simulation outputs (max 3.3e-16), 0 oracle values (max 0.0e+00)
- **PASS** RE33: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00)
- **PASS** RE37: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: logged noise_scale_s equals the audit's recomputation (0.02696442769)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: logged c_a equals the audit's recomputation (1.460621257)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: logged std_g equals the audit's recomputation (0.1003787061)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.1e-16)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: the code's lift matrix (4 x 10) satisfies its written definition (disjoint supports, variable j in group j, group sizes within one, rows sum to one, weight ratio ≤ 3)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = 1.39e-17)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: audit optimiser started at the logged x_opt improves it by 4.16e-17 (1.5e-15 s)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: logged u_opt agrees with the audit's own optimum (audit − log = 9.71e-17 = 3.6e-15 s; best by audit optimiser (lbfgs))
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: reference levels written in the logs (`refs`: BOPE floor 0.48394, best corner 0.18259) agree with the audit's (0.48394, 0.18259) (lifted: floor is set-valued; logged 0.4839, audit's representative 0.4839)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: logged c_a equals the audit's recomputation (1.115025149)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 2.2e-16)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.1e-16)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: the code's lift matrix (4 x 10) satisfies its written definition (disjoint supports, variable j in group j, group sizes within one, rows sum to one, weight ratio ≤ 3)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = -2.78e-17)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: logged u_opt agrees with the audit's own optimum (audit − log = 2.78e-17 = 1.7e-15 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: reference levels written in the logs (`refs`: BOPE floor 0.16163, best corner 0.08704) agree with the audit's (0.16163, 0.08704) (lifted: floor is set-valued; logged 0.1616, audit's representative 0.1616)

**Reference levels per task (regret in U units and in noise scales s; all from the audit's own optimum)**

| task | s | sd(U)/s | BT error, random pairs | x* coords on bound | BOPE floor | best corner | centre |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | 0.02696 | 3.6 | 10.5 % | 6/10 | 0.4839 (17.9 s) (set-valued argmax; group-constant representative) | 0.1826 (6.8 s) | 0.1818 (7 s) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | 0.01644 | 6.1 | 6.4 % | 2/10 | 0.1616 (9.8 s) (set-valued argmax; group-constant representative) | 0.0870 (5.3 s) | 0.1214 (7 s) |

**Methods against the reference levels (design count N = N_S + 2 N_D; 'seeds below' = seeds whose final regret is below the level)**

| task | method | seeds | mean final regret | N | E[best of N random] | seeds below best corner | seeds below BOPE floor | levels NOT beaten in mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | 10 | 0.4839 | 330 | 0.1026 | 0/10 | 0/10 | centre, best of 330 random, best corner |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | 10 | 0.0543 | 412 | 0.0991 | 10/10 | 10/10 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0.0476 | 420 | 0.0989 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | 10 | 0.1704 | 330 | 0.0390 | 0/10 | 2/10 | centre, best of 330 random, best corner |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | 10 | 0.0191 | 410 | 0.0369 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0.0191 | 420 | 0.0366 | 10/10 | 10/10 | – |

## B. Simulated human (calibration, orientation, dependence, query quality) — WARN

- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: sim_design_composite_v2_beta1 [D] n = 600: calibration borderline (z = -3.0, Bonferroni p = 0.019)
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: for 2 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 88 % (median |gap| 21.3 s); ours_v2_beta1 [O] 82 % (median |gap| 7.7 s)
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: for 2 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 83 % (median |gap| 18.0 s); ours_v2_beta1 [O] 87 % (median |gap| 8.6 s)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: bope [O] n = 600: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -1.02, agreement 0.982 vs expected 0.977, scale multiplier 1.00)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: ours_v2_beta1 [D] n = 560: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -1.66, agreement 0.848 vs expected 0.854, scale multiplier 0.95)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: ours_v2_beta1 [O] n = 40: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -0.17, agreement 1.000 vs expected 0.951, scale multiplier 20.00)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: sim_design_composite_v2_beta1 [D] n = 600: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.47, agreement 0.850 vs expected 0.853, scale multiplier 0.96)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: bope [O] n = 600: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.93, agreement 0.948 vs expected 0.949, scale multiplier 1.19)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: ours_v2_beta1 [D] n = 548: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -1.16, agreement 0.841 vs expected 0.838, scale multiplier 1.03)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: ours_v2_beta1 [O] n = 52: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.22, agreement 1.000 vs expected 0.975, scale multiplier 20.00)
- **PASS** all O-comparisons pooled (n = 1292, 600 independent human draws (seed × comparison index) shared across runs): cluster-robust z = +0.14, p = 0.891 (naive z assuming independent runs: +0.15)
- **PASS** all D-comparisons pooled (n = 2308, 600 independent human draws (seed × comparison index) shared across runs): cluster-robust z = -1.83, p = 0.0669 (naive z assuming independent runs: -2.72)

**Simulated human: calibration, orientation, dependence (per task, method, query type)**

| task | method | type | n | observed P(first) | expected | z | agreement with true order (obs / exp) | fitted 1/s multiplier | dependence on a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | O | 600 | 0.465 | 0.471 | -1.02 (MC) | 0.982 / 0.977 | 1.00 (p=0.99) | weight of a: 0.03 (should be 0; LR p = 0.68; logL(g) − logL(g + a) = +296.8) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | D | 560 | 0.495 | 0.517 | -1.66 (z) | 0.848 / 0.854 | 0.95 (p=0.59) | weight of a: 0.96 (should be 1; LR p = 0.4; logL(U) − logL(g∘h only) = +462.7) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | O | 40 | 0.400 | 0.405 | -0.17 (MC) | 1.000 / 0.951 | 20.00 (p=0.031) | weight of a: 0.10 (should be 0; LR p = 0.48; logL(g) − logL(g + a) = +30.6) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 600 | 0.550 | 0.544 | +0.47 (z) | 0.850 / 0.853 | 0.96 (p=0.69) | weight of a: 0.99 (should be 1; LR p = 0.85; logL(U) − logL(g∘h only) = +518.8) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | O | 600 | 0.512 | 0.505 | +0.93 (MC) | 0.948 / 0.949 | 1.19 (p=0.37) | weight of a: -0.06 (should be 0; LR p = 0.31; logL(g) − logL(g + a) = +165.7) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | D | 548 | 0.500 | 0.516 | -1.16 (z) | 0.841 / 0.838 | 1.03 (p=0.77) | weight of a: 1.05 (should be 1; LR p = 0.45; logL(U) − logL(g∘h only) = +190.4) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | O | 52 | 0.558 | 0.554 | +0.22 (MC) | 1.000 / 0.975 | 20.00 (p=0.08) | weight of a: 0.00 (should be 0; LR p = 0.98; logL(g) − logL(g + a) = +6.8) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 600 | 0.458 | 0.500 | -3.04 (z) | 0.840 / 0.832 | 1.01 (p=0.9) | weight of a: 1.06 (should be 1; LR p = 0.35; logL(U) − logL(g∘h only) = +206.8) |

**Query quality**

| task | method | type | n | foregone (|gap| > 3 s) | median |gap| / s | near-duplicate | repeated pair | comparison designs on a cube vertex |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | O | 600 | 88 % | 21.3 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | D | 560 | 42 % | 2.4 | 0.0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | O | 40 | 82 % | 7.7 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 600 | 43 % | 2.4 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | O | 600 | 83 % | 18.0 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | D | 548 | 40 % | 2.1 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | O | 52 | 87 % | 8.6 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 600 | 41 % | 2.2 | 0.0 % | 0 % | 0 % |

**Binned reliability, all O-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 548 | 0.000 | 0.000 | -0.46 |
| [0.02, 0.10) | 41 | 0.053 | 0.049 | -0.13 |
| [0.10, 0.30) | 38 | 0.188 | 0.105 | -1.32 |
| [0.30, 0.50) | 36 | 0.411 | 0.444 | +0.41 |
| [0.50, 0.70) | 32 | 0.581 | 0.625 | +0.50 |
| [0.70, 0.90) | 36 | 0.809 | 0.833 | +0.38 |
| [0.90, 0.98) | 47 | 0.944 | 0.979 | +1.05 |
| [0.98, 1.00) | 514 | 0.999 | 0.998 | -1.47 |

**Binned reliability, all D-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 339 | 0.003 | 0.003 | -0.15 |
| [0.02, 0.10) | 198 | 0.054 | 0.030 | -1.48 |
| [0.10, 0.30) | 304 | 0.197 | 0.168 | -1.29 |
| [0.30, 0.50) | 265 | 0.401 | 0.370 | -1.03 |
| [0.50, 0.70) | 282 | 0.605 | 0.592 | -0.43 |
| [0.70, 0.90) | 289 | 0.802 | 0.768 | -1.44 |
| [0.90, 0.98) | 205 | 0.946 | 0.907 | -2.47 |
| [0.98, 1.00) | 426 | 0.997 | 0.998 | +0.32 |

## C. Information access and budgets — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'bope': '330.0', 'ours_v2_beta1': '300.1', 'sim_design_composite_v2_beta1': '300.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'bope': '330.0', 'ours_v2_beta1': '300.0', 'sim_design_composite_v2_beta1': '300.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **NA** λ-invariance of methods without design comparisons: no such method was run independently at two values of λ in this directory
- **PASS** per-run information access, counts and budgets: 0 violation(s) in 60 runs
- **PASS** initial designs identical across methods (and λ) for the same problem/dimension/seed: 20/20 (problem, seed) cells consistent

**Query counts per task and method (mean [min–max] over seeds)**

| task | method | runs | N_S | N_O | N_D |
| --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | 10 | 330.0 [330–330] | 60.0 [60–60] | 0.0 [0–0] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | 10 | 300.1 [300–301] | 4.0 [2–7] | 56.0 [53–58] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 300.0 [300–300] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | 10 | 330.0 [330–330] | 60.0 [60–60] | 0.0 [0–0] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | 10 | 300.0 [300–300] | 5.2 [2–11] | 54.8 [49–58] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 300.0 [300–300] | 0.0 [0–0] | 60.0 [60–60] |

## D. Completeness, balance, mixtures — WARN

- **WARN** mixed engines in one directory: {'pilot': ['bope'], 'v2': ['ours_v2_beta1', 'sim_design_composite_v2_beta1']}
- **PASS** 60/60 logs have the full checkpoint sequence
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: 3 methods, identical seed set (10 seeds) for all
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: 3 methods, identical seed set (10 seeds) for all
- **PASS** all 60 runs of the task list (lines for this directory) have a log
- **PASS** library versions: 1 distinct set(s)
- **PASS** one thread count (1) for all runs
- **PASS** one code version for all logs: 584c521550c7dbea (written over 33 min)

**Seeds present per task and method**

| task | method | n | seeds | missing vs union |
| --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |

## E. Model health — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: amplitude shrinkage at the final checkpoint for 3 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.43; ours_v2_beta1: slope_U = 0.48, slope_gh = 0.36, slope_a = 0.42; sim_design_composite_v2_beta1: slope_gh = 0.26
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: amplitude shrinkage at the final checkpoint for 3 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.39; ours_v2_beta1: slope_U = 0.32, slope_gh = 0.38, slope_a = 0.27; sim_design_composite_v2_beta1: slope_U = 0.31, slope_gh = 0.34, slope_a = 0.26
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: bope — final recommendation is an exact cube vertex in 10/10 runs (true optimum is not a vertex: 6/10 coordinates on a bound); its regret is then the regret of a corner (best corner: 0.1826), not evidence of learning
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: bope — recommendation never changes over the whole run in 20 % of runs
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
| ls_a | ours_v2_beta1 | 2400 | 0.089 | 1.044 | 3.954 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_beta1 | 2400 | 0.164 | 1.109 | 4.449 | 0 % | 0 % |
| rho | ours_v2_beta1 | 240 | 0.346 | 1.035 | 6.235 | 0 % | 0 % |
| rho | sim_design_composite_v2_beta1 | 240 | 0.328 | 1.181 | 8.193 | 0 % | 0 % |
| s2 | ours_v2_beta1 | 240 | 2.638 | 8.263 | 39.902 | 0 % | 0 % |
| s2 | sim_design_composite_v2_beta1 | 240 | 2.915 | 6.776 | 34.900 | 0 % | 0 % |

**Logged model diagnostics at the final checkpoint (mean over seeds; computed by pmpbo, not re-derived)**

| task | method | slope Û | slope ĝĥ | slope â | corr â | corr Û | corr ĝĥ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | – | 0.43 | – | – | 0.13 | 0.79 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | 0.48 | 0.36 | 0.42 | 0.68 | 0.72 | 0.79 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.55 | 0.26 | 0.51 | 0.68 | 0.71 | 0.78 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | – | 0.39 | – | – | 0.51 | 0.72 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | 0.32 | 0.38 | 0.27 | 0.59 | 0.75 | 0.87 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.31 | 0.34 | 0.26 | 0.64 | 0.78 | 0.88 |

**Recommendations: cube corners and frozen recommendations**

| task | method | runs | final rec on exact vertex | final-rec coords exactly 0/1 | x* coords on bound | compared designs on vertex | frozen over 2nd half | never changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | 10 | 10/10 | 100 % | 6/10 | – | 90 % | 20 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | 10 | 0/10 | 46 % | 6/10 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0/10 | 42 % | 6/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | 10 | 0/10 | 61 % | 2/10 | – | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | 10 | 0/10 | 33 % | 2/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0/10 | 37 % | 2/10 | 0 % | 0 % | 0 % |

**Methods sharing a prefix of identical comparisons (same seed); expected when they share a code path and schedule**

| task | method 1 | method 2 | seeds | mean identical prefix (comparisons) | fully identical | identical recommendations |
| --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 1.3 | 0 | 0 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 1.0 | 0 | 0 |

## F. Determinism (reruns) — NA

- **NA** determinism not checked in this invocation (use --rerun K --code-dir DIR)

## G. Statistics (independent recomputation) — WARN

- **WARN** 2 different tasks in this directory share λ = 1 (RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60; RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60): a summary or figure keyed by (λ, method) would overwrite or pool runs of different tasks — check the project's summary with --diff-summary
- **NA** no project summary given (--diff-summary FILE): the audit's tables were not diffed against the project's
- **INFO** statistics written to reports/v2E/v2_E2_dim_NS300_stats.csv (one row per task × method × checkpoint, and per method pair)
- **PASS** independent statistics computed per task for 2 task(s); nothing is pooled across tasks; paired differences use the seed intersection

**RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.02696**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.4839 ± 0.0000 | 0.4839 ± 0.0000 | 0.4839 ± 0.0000 | 17.95 | 0.4839 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1411 ± 0.0130 | 0.0755 ± 0.0114 | 0.0543 ± 0.0110 | 2.01 | 0.0539 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1636 ± 0.0168 | 0.1097 ± 0.0114 | 0.0476 ± 0.0099 | 1.77 | 0.0312 |

**RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.4296 ± 0.0110 | +15.93 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.4363 ± 0.0099 | +16.18 | 0/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0067 ± 0.0157 | +0.25 | 4/10 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1668 ± 0.0019 | 0.1705 ± 0.0021 | 0.1704 ± 0.0028 | 10.36 | 0.1702 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0509 ± 0.0048 | 0.0361 ± 0.0057 | 0.0191 ± 0.0028 | 1.16 | 0.0190 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0427 ± 0.0056 | 0.0340 ± 0.0041 | 0.0191 ± 0.0019 | 1.16 | 0.0190 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.1513 ± 0.0034 | +9.20 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.1514 ± 0.0036 | +9.21 | 0/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0001 ± 0.0034 | +0.00 | 7/10 |

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
