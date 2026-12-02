# Audit report — /pscratch/sd/i/istewart/prefbo_runs/v2_E4_cost1

Generated 2026-11-30 15:25 by `audit/audit.py` (audit seed 20261130). Logs: 80 runs, 2 task(s). Code dir: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521` (snapshot bdad7f6e3f9c). Wall time 14 s.

## Verdict: **WARN**

| check | status | FAIL | CANNOT AUDIT | WARN | not checkable |
| --- | --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | WARN | 0 | 0 | 2 | 0 |
| B. Simulated human (calibration, orientation, dependence, query quality) | WARN | 0 | 0 | 2 | 0 |
| C. Information access and budgets | WARN | 0 | 0 | 2 | 1 |
| D. Completeness, balance, mixtures | PASS | 0 | 0 | 0 | 0 |
| E. Model health | WARN | 0 | 0 | 4 | 3 |
| F. Determinism (reruns) | NA | 0 | 0 | 0 | 1 |
| G. Statistics (independent recomputation) | WARN | 0 | 0 | 1 | 1 |
| H. Metamorphic tests on the code | NA | 0 | 0 | 0 | 1 |

## A. Ground truth (U, regret, optimum, reference levels) — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: trivial design nearly optimal — the cube centre has regret 0.67 s (< 1 s): a method can score well on this task without learning anything
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: near-deterministic human — sd(U)/s = 8.2, range(U)/s = 52, random pairs answered against the true order 4.7 % of the time; latent variance 68 must be representable by every preference model (check output-scale priors/bounds)
- **INFO** recomputed: U at 960 recommendations (max |diff| 1.1e-16), 960 regrets (max 1.1e-16), 1324 simulation outputs (max 0.0e+00), 0 oracle values (max 0.0e+00)
- **PASS** RE33: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00)
- **PASS** RE37: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: logged noise_scale_s equals the audit's recomputation (0.02696442769)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: logged c_a equals the audit's recomputation (1.460621257)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: logged std_g equals the audit's recomputation (0.1003787061)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.1e-16)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = 0.00e+00)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: logged u_opt agrees with the audit's own optimum (audit − log = 0.00e+00 = 0.0e+00 s; best by audit optimiser (lbfgs))
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: reference levels written in the logs (`refs`: BOPE floor 0.32007, best corner 0.32007) agree with the audit's (0.32007, 0.32007)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: logged c_a equals the audit's recomputation (1.115025149)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 2.2e-16)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.1e-16)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = -2.78e-17)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: logged u_opt agrees with the audit's own optimum (audit − log = 2.78e-17 = 1.7e-15 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: reference levels written in the logs (`refs`: BOPE floor 0.14857, best corner 0.14057) agree with the audit's (0.14857, 0.14057)

**Reference levels per task (regret in U units and in noise scales s; all from the audit's own optimum)**

| task | s | sd(U)/s | BT error, random pairs | x* coords on bound | BOPE floor | best corner | centre |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | 0.02696 | 3.8 | 10.7 % | 0/4 | 0.3201 (11.9 s) | 0.3201 (11.9 s) | 0.0180 (1 s) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | 0.01644 | 8.2 | 4.7 % | 1/4 | 0.1486 (9.0 s) | 0.1406 (8.5 s) | 0.1084 (7 s) |

**Methods against the reference levels (design count N = N_S + 2 N_D; 'seeds below' = seeds whose final regret is below the level)**

| task | method | seeds | mean final regret | N | E[best of N random] | seeds below best corner | seeds below BOPE floor | levels NOT beaten in mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0.0132 | 131 | 0.0162 | 20/20 | 20/20 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0.0108 | 134 | 0.0160 | 20/20 | 20/20 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0.0033 | 134 | 0.0201 | 20/20 | 20/20 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0.0060 | 139 | 0.0198 | 20/20 | 20/20 | – |

## B. Simulated human (calibration, orientation, dependence, query quality) — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1 [O] 79 % (median |gap| 8.2 s)
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1 [O] 89 % (median |gap| 9.5 s)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: ours_v2_beta1 [D] n = 1158: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +1.88, agreement 0.801 vs expected 0.800, scale multiplier 1.03)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: ours_v2_beta1 [O] n = 42: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -0.15, agreement 0.905 vs expected 0.934, scale multiplier 0.87)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: sim_design_composite_v2_beta1 [D] n = 1200: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -0.56, agreement 0.783 vs expected 0.792, scale multiplier 0.97)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: ours_v2_beta1 [D] n = 1156: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.52, agreement 0.780 vs expected 0.790, scale multiplier 1.03)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: ours_v2_beta1 [O] n = 44: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.45, agreement 1.000 vs expected 0.967, scale multiplier 20.00)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: sim_design_composite_v2_beta1 [D] n = 1200: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.03, agreement 0.816 vs expected 0.799, scale multiplier 1.08)
- **PASS** all O-comparisons pooled (n = 86, 81 independent human draws (seed × comparison index) shared across runs): cluster-robust z = +0.15, p = 0.884 (naive z assuming independent runs: +0.14)
- **PASS** all D-comparisons pooled (n = 4714, 1200 independent human draws (seed × comparison index) shared across runs): cluster-robust z = +0.58, p = 0.563 (naive z assuming independent runs: +0.93)

**Simulated human: calibration, orientation, dependence (per task, method, query type)**

| task | method | type | n | observed P(first) | expected | z | agreement with true order (obs / exp) | fitted 1/s multiplier | dependence on a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 1158 | 0.513 | 0.493 | +1.88 (z) | 0.801 / 0.800 | 1.03 (p=0.64) | weight of a: 0.98 (should be 1; LR p = 0.24; logL(U) − logL(g∘h only) = +1281.9) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 42 | 0.429 | 0.433 | -0.15 (MC) | 0.905 / 0.934 | 0.87 (p=0.77) | weight of a: 0.13 (should be 0; LR p = 0.45; logL(g) − logL(g + a) = +46.5) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 0.502 | 0.508 | -0.56 (z) | 0.783 / 0.792 | 0.97 (p=0.69) | weight of a: 0.97 (should be 1; LR p = 0.097; logL(U) − logL(g∘h only) = +1277.8) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 1156 | 0.523 | 0.518 | +0.52 (z) | 0.780 / 0.790 | 1.03 (p=0.72) | weight of a: 0.99 (should be 1; LR p = 0.81; logL(U) − logL(g∘h only) = +366.5) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 44 | 0.523 | 0.513 | +0.45 (MC) | 1.000 / 0.967 | 20.00 (p=0.086) | weight of a: -0.09 (should be 0; LR p = 0.56; logL(g) − logL(g + a) = +17.8) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 0.514 | 0.514 | +0.03 (z) | 0.816 / 0.799 | 1.08 (p=0.31) | weight of a: 1.04 (should be 1; LR p = 0.42; logL(U) − logL(g∘h only) = +388.1) |

**Query quality**

| task | method | type | n | foregone (|gap| > 3 s) | median |gap| / s | near-duplicate | repeated pair | comparison designs on a cube vertex |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 1158 | 30 % | 1.6 | 0.0 % | 1 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 42 | 79 % | 8.2 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 30 % | 1.5 | 0.0 % | 1 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 1156 | 32 % | 1.4 | 0.0 % | 2 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 44 | 89 % | 9.5 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 36 % | 1.6 | 0.0 % | 3 % | 0 % |

**Binned reliability, all O-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 35 | 0.001 | 0.000 | -0.16 |
| [0.02, 0.10) | 4 | 0.024 | 0.000 | -0.32 |
| [0.10, 0.30) | 2 | 0.226 | 0.500 | +0.94 |
| [0.30, 0.50) | 4 | 0.354 | 0.250 | -0.44 |
| [0.50, 0.70) | 2 | 0.581 | 1.000 | +1.21 |
| [0.70, 0.90) | 6 | 0.786 | 0.667 | -0.72 |
| [0.90, 0.98) | 4 | 0.978 | 1.000 | +0.30 |
| [0.98, 1.00) | 29 | 0.999 | 1.000 | +0.16 |

**Binned reliability, all D-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 574 | 0.003 | 0.002 | -0.70 |
| [0.02, 0.10) | 343 | 0.058 | 0.041 | -1.34 |
| [0.10, 0.30) | 548 | 0.199 | 0.197 | -0.10 |
| [0.30, 0.50) | 845 | 0.411 | 0.434 | +1.39 |
| [0.50, 0.70) | 868 | 0.586 | 0.608 | +1.34 |
| [0.70, 0.90) | 549 | 0.805 | 0.791 | -0.84 |
| [0.90, 0.98) | 331 | 0.946 | 0.937 | -0.77 |
| [0.98, 1.00) | 656 | 0.996 | 1.000 | +1.61 |

## C. Information access and budgets — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'ours_v2_beta1': '15.2', 'sim_design_composite_v2_beta1': '13.9'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'ours_v2_beta1': '18.2', 'sim_design_composite_v2_beta1': '18.8'}); a regret comparison at equal human budget is not at equal simulation budget
- **NA** λ-invariance of methods without design comparisons: no such method was run independently at two values of λ in this directory
- **PASS** per-run information access, counts and budgets: 0 violation(s) in 80 runs
- **PASS** initial designs identical across methods (and λ) for the same problem/dimension/seed: 40/40 (problem, seed) cells consistent

**Query counts per task and method (mean [min–max] over seeds)**

| task | method | runs | N_S | N_O | N_D |
| --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 15.2 [11–20] | 2.1 [0–4] | 57.9 [56–60] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 13.9 [11–18] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 18.2 [14–24] | 2.2 [0–5] | 57.8 [55–60] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 18.8 [13–40] | 0.0 [0–0] | 60.0 [60–60] |

## D. Completeness, balance, mixtures — PASS

- **PASS** 80/80 logs have the full checkpoint sequence
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: 2 methods, identical seed set (20 seeds) for all
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: 2 methods, identical seed set (20 seeds) for all
- **PASS** all 80 runs of the task list (lines for this directory) have a log
- **PASS** library versions: 1 distinct set(s)
- **PASS** one thread count (1) for all runs
- **PASS** one code version for all logs: 584c521550c7dbea (written over 1 min)

**Seeds present per task and method**

| task | method | n | seeds | missing vs union |
| --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |

## E. Model health — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: amplitude shrinkage at the final checkpoint for 2 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_gh = 0.38; sim_design_composite_v2_beta1: slope_gh = 0.34
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: amplitude shrinkage at the final checkpoint for 2 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.44, slope_gh = 0.32; sim_design_composite_v2_beta1: slope_gh = 0.30
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 3/20 seeds and identical recommendations at every checkpoint in 3/20 — the two settings do not differ in effect
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 4/20 seeds and identical recommendations at every checkpoint in 4/20 — the two settings do not differ in effect
- **NA** hyperparameter bounds/priors are not logged: pile-up at the directory-wide extreme is used as a proxy for 'at bound'
- **NA** identical-queries-across-λ: only one λ per method in this directory
- **NA** fields absent from the logs that would make model-health checks direct: `hyperparameters` (kernel hyperparameters after every fit, with their bounds/priors); `fit_log` (per-fit convergence flag, iterations, gradient norm); `env` (OMP/MKL thread env, hostname, device)
- **INFO** identical-trajectory test across methods done for every method pair with common seeds
- **PASS** non-finite values: 0 log(s) affected

**Fit status (as logged)**

| method | runs | non-converged fits / run | per human comparison | fit exceptions | other events |
| --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 40 | 0.0 | 0.00 | 0 | – |
| sim_design_composite_v2_beta1 | 40 | 0.0 | 0.00 | 0 | – |

**Logged hyperparameters (checkpoint diagnostics); pile-up = share within 1 % of the directory-wide min / max**

| hyperparameter | method | n values | min | median | max | at min | at max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ls_a | ours_v2_beta1 | 1920 | 0.077 | 0.609 | 3.624 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_beta1 | 1920 | 0.068 | 0.599 | 3.875 | 0 % | 0 % |
| rho | ours_v2_beta1 | 480 | 0.278 | 1.046 | 30.227 | 0 % | 0 % |
| rho | sim_design_composite_v2_beta1 | 480 | 0.383 | 1.218 | 34.374 | 0 % | 0 % |
| s2 | ours_v2_beta1 | 480 | 1.398 | 9.028 | 250.065 | 0 % | 0 % |
| s2 | sim_design_composite_v2_beta1 | 480 | 1.398 | 9.068 | 682.665 | 0 % | 0 % |

**Logged model diagnostics at the final checkpoint (mean over seeds; computed by pmpbo, not re-derived)**

| task | method | slope Û | slope ĝĥ | slope â | corr â | corr Û | corr ĝĥ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 0.89 | 0.38 | 0.53 | 0.51 | 0.73 | 0.69 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 1.09 | 0.34 | 0.51 | 0.46 | 0.77 | 0.56 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 0.44 | 0.32 | 0.56 | 0.77 | 0.85 | 0.80 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.50 | 0.30 | 0.65 | 0.74 | 0.83 | 0.84 |

**Recommendations: cube corners and frozen recommendations**

| task | method | runs | final rec on exact vertex | final-rec coords exactly 0/1 | x* coords on bound | compared designs on vertex | frozen over 2nd half | never changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0/20 | 2 % | 0/4 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0/20 | 1 % | 0/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0/20 | 18 % | 1/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0/20 | 21 % | 1/4 | 0 % | 0 % | 0 % |

**Methods sharing a prefix of identical comparisons (same seed); expected when they share a code path and schedule**

| task | method 1 | method 2 | seeds | mean identical prefix (comparisons) | fully identical | identical recommendations |
| --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 13.4 | 3 | 3 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 13.4 | 4 | 4 |

## F. Determinism (reruns) — NA

- **NA** determinism not checked in this invocation (use --rerun K --code-dir DIR)

## G. Statistics (independent recomputation) — WARN

- **WARN** 2 different tasks in this directory share λ = 1 (RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60; RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60): a summary or figure keyed by (λ, method) would overwrite or pool runs of different tasks — check the project's summary with --diff-summary
- **NA** no project summary given (--diff-summary FILE): the audit's tables were not diffed against the project's
- **INFO** statistics written to reports/v2E/v2_E4_cost1_stats.csv (one row per task × method × checkpoint, and per method pair)
- **PASS** independent statistics computed per task for 2 task(s); nothing is pooled across tasks; paired differences use the seed intersection

**RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.02696**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0840 ± 0.0086 | 0.0299 ± 0.0062 | 0.0132 ± 0.0034 | 0.49 | 0.0058 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0913 ± 0.0101 | 0.0221 ± 0.0050 | 0.0108 ± 0.0024 | 0.40 | 0.0076 |

**RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0024 ± 0.0037 | +0.09 | 9/20 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0324 ± 0.0039 | 0.0082 ± 0.0022 | 0.0033 ± 0.0006 | 0.20 | 0.0027 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0370 ± 0.0046 | 0.0108 ± 0.0028 | 0.0060 ± 0.0024 | 0.37 | 0.0022 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0027 ± 0.0023 | -0.16 | 8/20 |

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
