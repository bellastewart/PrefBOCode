# Audit report — /pscratch/sd/i/istewart/prefbo_runs/v2_E2_dim_NS100

Generated 2026-11-30 15:24 by `audit/audit.py` (audit seed 20261130). Logs: 60 runs, 2 task(s). Code dir: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521` (snapshot bdad7f6e3f9c). Wall time 12 s.

## Verdict: **WARN**

| check | status | FAIL | CANNOT AUDIT | WARN | not checkable |
| --- | --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | WARN | 0 | 0 | 3 | 3 |
| B. Simulated human (calibration, orientation, dependence, query quality) | WARN | 0 | 0 | 2 | 0 |
| C. Information access and budgets | WARN | 0 | 0 | 2 | 1 |
| D. Completeness, balance, mixtures | WARN | 0 | 0 | 1 | 0 |
| E. Model health | WARN | 0 | 0 | 4 | 3 |
| F. Determinism (reruns) | NA | 0 | 0 | 0 | 1 |
| G. Statistics (independent recomputation) | WARN | 0 | 0 | 1 | 1 |
| H. Metamorphic tests on the code | NA | 0 | 0 | 0 | 1 |

## A. Ground truth (U, regret, optimum, reference levels) — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: boundary optimum — 6/10 coordinates of x* on a bound; best cube corner has regret 6.8 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1826, centre 0.1818, BOPE floor 0.4839)
  - bope (0.4839, n = 10): centre, best of 130 random, best corner
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0870, centre 0.1214, BOPE floor 0.1616)
  - bope (0.1750, n = 10): centre, best of 130 random, best corner
- **NA** the lift matrix is not in the logs (field to add: `lift_matrix`)
- **NA** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **INFO** recomputed: U at 720 recommendations (max |diff| 2.2e-16), 720 regrets (max 3.3e-16), 6609 simulation outputs (max 4.4e-16), 0 oracle values (max 0.0e+00)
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
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | 10 | 0.4839 | 130 | 0.1193 | 0/10 | 0/10 | centre, best of 130 random, best corner |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | 10 | 0.0547 | 212 | 0.1102 | 10/10 | 10/10 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0.0599 | 220 | 0.1095 | 9/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | 10 | 0.1750 | 130 | 0.0498 | 0/10 | 2/10 | centre, best of 130 random, best corner |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | 10 | 0.0144 | 210 | 0.0439 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0.0169 | 220 | 0.0434 | 10/10 | 10/10 | – |

## B. Simulated human (calibration, orientation, dependence, query quality) — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: for 2 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 88 % (median |gap| 20.4 s); ours_v2_beta1 [O] 86 % (median |gap| 8.3 s)
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: for 2 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 79 % (median |gap| 17.3 s); ours_v2_beta1 [O] 96 % (median |gap| 9.2 s)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: bope [O] n = 600: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.53, agreement 0.980 vs expected 0.979, scale multiplier 1.03)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: ours_v2_beta1 [D] n = 558: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -1.68, agreement 0.839 vs expected 0.843, scale multiplier 1.05)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: ours_v2_beta1 [O] n = 42: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -0.15, agreement 0.952 vs expected 0.964, scale multiplier 1.34)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: sim_design_composite_v2_beta1 [D] n = 600: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -1.43, agreement 0.838 vs expected 0.847, scale multiplier 1.03)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: bope [O] n = 600: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -0.36, agreement 0.948 vs expected 0.938, scale multiplier 1.05)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: ours_v2_beta1 [D] n = 551: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -0.91, agreement 0.831 vs expected 0.832, scale multiplier 1.15)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: ours_v2_beta1 [O] n = 49: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -0.80, agreement 0.980 vs expected 0.988, scale multiplier 0.84)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: sim_design_composite_v2_beta1 [D] n = 600: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -1.07, agreement 0.843 vs expected 0.845, scale multiplier 1.14)
- **PASS** all O-comparisons pooled (n = 1291, 600 independent human draws (seed × comparison index) shared across runs): cluster-robust z = -0.13, p = 0.897 (naive z assuming independent runs: -0.14)
- **PASS** all D-comparisons pooled (n = 2309, 600 independent human draws (seed × comparison index) shared across runs): cluster-robust z = -1.74, p = 0.0812 (naive z assuming independent runs: -2.54)

**Simulated human: calibration, orientation, dependence (per task, method, query type)**

| task | method | type | n | observed P(first) | expected | z | agreement with true order (obs / exp) | fitted 1/s multiplier | dependence on a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | O | 600 | 0.487 | 0.484 | +0.53 (MC) | 0.980 / 0.979 | 1.03 (p=0.86) | weight of a: 0.02 (should be 0; LR p = 0.79; logL(g) − logL(g + a) = +213.9) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | D | 558 | 0.514 | 0.538 | -1.68 (z) | 0.839 / 0.843 | 1.05 (p=0.61) | weight of a: 0.95 (should be 1; LR p = 0.23; logL(U) − logL(g∘h only) = +406.6) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | O | 42 | 0.405 | 0.409 | -0.15 (MC) | 0.952 / 0.964 | 1.34 (p=0.61) | weight of a: -0.12 (should be 0; LR p = 0.49; logL(g) − logL(g + a) = +46.6) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 600 | 0.508 | 0.527 | -1.43 (z) | 0.838 / 0.847 | 1.03 (p=0.74) | weight of a: 0.96 (should be 1; LR p = 0.27; logL(U) − logL(g∘h only) = +488.3) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | O | 600 | 0.467 | 0.470 | -0.36 (MC) | 0.948 / 0.938 | 1.05 (p=0.77) | weight of a: -0.08 (should be 0; LR p = 0.12; logL(g) − logL(g + a) = +275.5) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | D | 551 | 0.503 | 0.516 | -0.91 (z) | 0.831 / 0.832 | 1.15 (p=0.18) | weight of a: 1.01 (should be 1; LR p = 0.86; logL(U) − logL(g∘h only) = +210.2) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | O | 49 | 0.510 | 0.521 | -0.80 (MC) | 0.980 / 0.988 | 0.84 (p=0.76) | weight of a: -0.07 (should be 0; LR p = 0.74; logL(g) − logL(g + a) = +10.2) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 600 | 0.518 | 0.532 | -1.07 (z) | 0.843 / 0.845 | 1.14 (p=0.2) | weight of a: 1.08 (should be 1; LR p = 0.21; logL(U) − logL(g∘h only) = +296.7) |

**Query quality**

| task | method | type | n | foregone (|gap| > 3 s) | median |gap| / s | near-duplicate | repeated pair | comparison designs on a cube vertex |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | O | 600 | 88 % | 20.4 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | D | 558 | 38 % | 2.1 | 0.0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | O | 42 | 86 % | 8.3 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 600 | 40 % | 2.2 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | O | 600 | 79 % | 17.3 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | D | 551 | 38 % | 1.9 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | O | 49 | 96 % | 9.2 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 600 | 42 % | 2.2 | 0.0 % | 0 % | 0 % |

**Binned reliability, all O-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 546 | 0.001 | 0.000 | -0.56 |
| [0.02, 0.10) | 53 | 0.052 | 0.075 | +0.76 |
| [0.10, 0.30) | 38 | 0.180 | 0.184 | +0.06 |
| [0.30, 0.50) | 44 | 0.417 | 0.318 | -1.34 |
| [0.50, 0.70) | 32 | 0.594 | 0.656 | +0.72 |
| [0.70, 0.90) | 42 | 0.808 | 0.810 | +0.02 |
| [0.90, 0.98) | 40 | 0.943 | 0.950 | +0.20 |
| [0.98, 1.00) | 496 | 1.000 | 1.000 | +0.39 |

**Binned reliability, all D-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 318 | 0.004 | 0.000 | -1.08 |
| [0.02, 0.10) | 189 | 0.055 | 0.021 | -2.04 |
| [0.10, 0.30) | 306 | 0.198 | 0.160 | -1.67 |
| [0.30, 0.50) | 264 | 0.395 | 0.409 | +0.46 |
| [0.50, 0.70) | 281 | 0.602 | 0.530 | -2.49 |
| [0.70, 0.90) | 331 | 0.805 | 0.776 | -1.33 |
| [0.90, 0.98) | 209 | 0.948 | 0.976 | +1.82 |
| [0.98, 1.00) | 411 | 0.997 | 0.995 | -0.67 |

## C. Information access and budgets — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'bope': '130.0', 'ours_v2_beta1': '100.1', 'sim_design_composite_v2_beta1': '100.3'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'bope': '130.0', 'ours_v2_beta1': '100.3', 'sim_design_composite_v2_beta1': '100.2'}); a regret comparison at equal human budget is not at equal simulation budget
- **NA** λ-invariance of methods without design comparisons: no such method was run independently at two values of λ in this directory
- **PASS** per-run information access, counts and budgets: 0 violation(s) in 60 runs
- **PASS** initial designs identical across methods (and λ) for the same problem/dimension/seed: 20/20 (problem, seed) cells consistent

**Query counts per task and method (mean [min–max] over seeds)**

| task | method | runs | N_S | N_O | N_D |
| --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | 10 | 130.0 [130–130] | 60.0 [60–60] | 0.0 [0–0] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | 10 | 100.1 [100–101] | 4.2 [1–7] | 55.8 [53–59] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 100.3 [100–101] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | 10 | 130.0 [130–130] | 60.0 [60–60] | 0.0 [0–0] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | 10 | 100.3 [100–102] | 4.9 [1–7] | 55.1 [53–59] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 100.2 [100–101] | 0.0 [0–0] | 60.0 [60–60] |

## D. Completeness, balance, mixtures — WARN

- **WARN** mixed engines in one directory: {'pilot': ['bope'], 'v2': ['ours_v2_beta1', 'sim_design_composite_v2_beta1']}
- **PASS** 60/60 logs have the full checkpoint sequence
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: 3 methods, identical seed set (10 seeds) for all
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: 3 methods, identical seed set (10 seeds) for all
- **PASS** all 60 runs of the task list (lines for this directory) have a log
- **PASS** library versions: 1 distinct set(s)
- **PASS** one thread count (1) for all runs
- **PASS** one code version for all logs: 584c521550c7dbea (written over 8 min)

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
  - bope: slope_gh = 0.40; ours_v2_beta1: slope_U = 0.47, slope_gh = 0.42, slope_a = 0.41; sim_design_composite_v2_beta1: slope_gh = 0.28
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: amplitude shrinkage at the final checkpoint for 3 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.45; ours_v2_beta1: slope_U = 0.27, slope_gh = 0.37, slope_a = 0.21; sim_design_composite_v2_beta1: slope_U = 0.36, slope_gh = 0.28, slope_a = 0.36
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: bope — final recommendation is an exact cube vertex in 10/10 runs (true optimum is not a vertex: 6/10 coordinates on a bound); its regret is then the regret of a corner (best corner: 0.1826), not evidence of learning
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: bope — recommendation never changes over the whole run in 10 % of runs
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
| ls_a | ours_v2_beta1 | 2400 | 0.136 | 0.988 | 4.440 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_beta1 | 2400 | 0.168 | 1.109 | 5.049 | 0 % | 0 % |
| rho | ours_v2_beta1 | 240 | 0.290 | 0.911 | 3.539 | 0 % | 0 % |
| rho | sim_design_composite_v2_beta1 | 240 | 0.224 | 1.391 | 18.704 | 0 % | 0 % |
| s2 | ours_v2_beta1 | 240 | 2.242 | 8.195 | 28.570 | 0 % | 0 % |
| s2 | sim_design_composite_v2_beta1 | 240 | 2.730 | 6.430 | 63.751 | 0 % | 0 % |

**Logged model diagnostics at the final checkpoint (mean over seeds; computed by pmpbo, not re-derived)**

| task | method | slope Û | slope ĝĥ | slope â | corr â | corr Û | corr ĝĥ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | – | 0.40 | – | – | 0.13 | 0.78 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | 0.47 | 0.42 | 0.41 | 0.65 | 0.69 | 0.90 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.57 | 0.28 | 0.52 | 0.69 | 0.70 | 0.78 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | – | 0.45 | – | – | 0.54 | 0.74 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | 0.27 | 0.37 | 0.21 | 0.60 | 0.75 | 0.91 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.36 | 0.28 | 0.36 | 0.69 | 0.78 | 0.80 |

**Recommendations: cube corners and frozen recommendations**

| task | method | runs | final rec on exact vertex | final-rec coords exactly 0/1 | x* coords on bound | compared designs on vertex | frozen over 2nd half | never changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | 10 | 10/10 | 100 % | 6/10 | – | 100 % | 10 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | 10 | 0/10 | 44 % | 6/10 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0/10 | 47 % | 6/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | 10 | 0/10 | 56 % | 2/10 | – | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | 10 | 0/10 | 31 % | 2/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0/10 | 27 % | 2/10 | 0 % | 0 % | 0 % |

**Methods sharing a prefix of identical comparisons (same seed); expected when they share a code path and schedule**

| task | method 1 | method 2 | seeds | mean identical prefix (comparisons) | fully identical | identical recommendations |
| --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 1.8 | 0 | 0 |

## F. Determinism (reruns) — NA

- **NA** determinism not checked in this invocation (use --rerun K --code-dir DIR)

## G. Statistics (independent recomputation) — WARN

- **WARN** 2 different tasks in this directory share λ = 1 (RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60; RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60): a summary or figure keyed by (λ, method) would overwrite or pool runs of different tasks — check the project's summary with --diff-summary
- **NA** no project summary given (--diff-summary FILE): the audit's tables were not diffed against the project's
- **INFO** statistics written to reports/v2E/v2_E2_dim_NS100_stats.csv (one row per task × method × checkpoint, and per method pair)
- **PASS** independent statistics computed per task for 2 task(s); nothing is pooled across tasks; paired differences use the seed intersection

**RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.02696**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.4839 ± 0.0000 | 0.4839 ± 0.0000 | 0.4839 ± 0.0000 | 17.95 | 0.4839 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1843 ± 0.0165 | 0.1019 ± 0.0125 | 0.0547 ± 0.0098 | 2.03 | 0.0625 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1742 ± 0.0221 | 0.0774 ± 0.0163 | 0.0599 ± 0.0219 | 2.22 | 0.0431 |

**RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.4293 ± 0.0098 | +15.92 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.4240 ± 0.0219 | +15.73 | 0/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0052 ± 0.0270 | -0.19 | 4/10 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1746 ± 0.0044 | 0.1758 ± 0.0050 | 0.1750 ± 0.0047 | 10.64 | 0.1774 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0518 ± 0.0088 | 0.0303 ± 0.0041 | 0.0144 ± 0.0022 | 0.87 | 0.0113 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0547 ± 0.0050 | 0.0414 ± 0.0041 | 0.0169 ± 0.0023 | 1.03 | 0.0167 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.1606 ± 0.0056 | +9.77 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.1581 ± 0.0051 | +9.61 | 0/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0025 ± 0.0028 | -0.15 | 5/10 |

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
