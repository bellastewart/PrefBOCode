# Audit report — /pscratch/sd/i/istewart/prefbo_runs/v2_E4_cost8

Generated 2026-11-30 15:25 by `audit/audit.py` (audit seed 20261130). Logs: 80 runs, 2 task(s). Code dir: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521` (snapshot bdad7f6e3f9c). Wall time 12 s.

## Verdict: **WARN**

| check | status | FAIL | CANNOT AUDIT | WARN | not checkable |
| --- | --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | WARN | 0 | 0 | 2 | 0 |
| B. Simulated human (calibration, orientation, dependence, query quality) | WARN | 0 | 0 | 2 | 0 |
| C. Information access and budgets | WARN | 0 | 0 | 2 | 1 |
| D. Completeness, balance, mixtures | PASS | 0 | 0 | 0 | 0 |
| E. Model health | WARN | 0 | 0 | 2 | 3 |
| F. Determinism (reruns) | NA | 0 | 0 | 0 | 1 |
| G. Statistics (independent recomputation) | WARN | 0 | 0 | 1 | 1 |
| H. Metamorphic tests on the code | NA | 0 | 0 | 0 | 1 |

## A. Ground truth (U, regret, optimum, reference levels) — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: trivial design nearly optimal — the cube centre has regret 0.67 s (< 1 s): a method can score well on this task without learning anything
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: near-deterministic human — sd(U)/s = 8.2, range(U)/s = 52, random pairs answered against the true order 4.7 % of the time; latent variance 68 must be representable by every preference model (check output-scale priors/bounds)
- **INFO** recomputed: U at 960 recommendations (max |diff| 1.1e-16), 960 regrets (max 1.4e-16), 1768 simulation outputs (max 0.0e+00), 0 oracle values (max 0.0e+00)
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
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0.0144 | 99 | 0.0187 | 20/20 | 20/20 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0.0097 | 142 | 0.0155 | 20/20 | 20/20 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0.0058 | 90 | 0.0245 | 20/20 | 20/20 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0.0027 | 146 | 0.0193 | 20/20 | 20/20 | – |

## B. Simulated human (calibration, orientation, dependence, query quality) — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1 [O] 85 % (median |gap| 8.6 s)
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1 [O] 76 % (median |gap| 8.1 s)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: ours_v2_beta1 [D] n = 799: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.96, agreement 0.855 vs expected 0.853, scale multiplier 1.00)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: ours_v2_beta1 [O] n = 401: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.89, agreement 0.960 vs expected 0.971, scale multiplier 0.90)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: sim_design_composite_v2_beta1 [D] n = 1200: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -0.40, agreement 0.794 vs expected 0.789, scale multiplier 1.08)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: ours_v2_beta1 [D] n = 679: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -0.44, agreement 0.841 vs expected 0.843, scale multiplier 1.03)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: ours_v2_beta1 [O] n = 521: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -0.88, agreement 0.935 vs expected 0.938, scale multiplier 0.95)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: sim_design_composite_v2_beta1 [D] n = 1200: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.09, agreement 0.812 vs expected 0.802, scale multiplier 0.95)
- **PASS** all O-comparisons pooled (n = 922, 626 independent human draws (seed × comparison index) shared across runs): cluster-robust z = -0.25, p = 0.801 (naive z assuming independent runs: -0.27)
- **PASS** all D-comparisons pooled (n = 3878, 1200 independent human draws (seed × comparison index) shared across runs): cluster-robust z = +0.03, p = 0.979 (naive z assuming independent runs: +0.04)

**Simulated human: calibration, orientation, dependence (per task, method, query type)**

| task | method | type | n | observed P(first) | expected | z | agreement with true order (obs / exp) | fitted 1/s multiplier | dependence on a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 799 | 0.502 | 0.491 | +0.96 (z) | 0.855 / 0.853 | 1.00 (p=0.95) | weight of a: 1.02 (should be 1; LR p = 0.3; logL(U) − logL(g∘h only) = +1197.8) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 401 | 0.444 | 0.437 | +0.89 (MC) | 0.960 / 0.971 | 0.90 (p=0.48) | weight of a: 0.05 (should be 0; LR p = 0.32; logL(g) − logL(g + a) = +726.5) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 0.490 | 0.494 | -0.40 (z) | 0.794 / 0.789 | 1.08 (p=0.25) | weight of a: 0.98 (should be 1; LR p = 0.23; logL(U) − logL(g∘h only) = +1294.5) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 679 | 0.480 | 0.486 | -0.44 (z) | 0.841 / 0.843 | 1.03 (p=0.76) | weight of a: 1.04 (should be 1; LR p = 0.52; logL(U) − logL(g∘h only) = +258.1) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 521 | 0.568 | 0.576 | -0.88 (MC) | 0.935 / 0.938 | 0.95 (p=0.72) | weight of a: -0.04 (should be 0; LR p = 0.39; logL(g) − logL(g + a) = +197.9) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 0.518 | 0.517 | +0.09 (z) | 0.812 / 0.802 | 0.95 (p=0.5) | weight of a: 0.95 (should be 1; LR p = 0.32; logL(U) − logL(g∘h only) = +371.7) |

**Query quality**

| task | method | type | n | foregone (|gap| > 3 s) | median |gap| / s | near-duplicate | repeated pair | comparison designs on a cube vertex |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 799 | 44 % | 2.6 | 0.0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 401 | 85 % | 8.6 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 29 % | 1.5 | 0.0 % | 2 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 679 | 42 % | 2.3 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 521 | 76 % | 8.1 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 35 % | 1.7 | 0.0 % | 5 % | 0 % |

**Binned reliability, all O-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 342 | 0.002 | 0.003 | +0.65 |
| [0.02, 0.10) | 37 | 0.052 | 0.054 | +0.07 |
| [0.10, 0.30) | 33 | 0.174 | 0.212 | +0.59 |
| [0.30, 0.50) | 34 | 0.405 | 0.412 | +0.08 |
| [0.50, 0.70) | 28 | 0.596 | 0.607 | +0.12 |
| [0.70, 0.90) | 39 | 0.804 | 0.692 | -1.78 |
| [0.90, 0.98) | 55 | 0.944 | 0.945 | +0.04 |
| [0.98, 1.00) | 354 | 0.999 | 1.000 | +0.65 |

**Binned reliability, all D-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 556 | 0.004 | 0.004 | -0.00 |
| [0.02, 0.10) | 321 | 0.058 | 0.053 | -0.39 |
| [0.10, 0.30) | 456 | 0.202 | 0.186 | -0.82 |
| [0.30, 0.50) | 651 | 0.408 | 0.409 | +0.01 |
| [0.50, 0.70) | 579 | 0.591 | 0.611 | +1.00 |
| [0.70, 0.90) | 427 | 0.809 | 0.806 | -0.19 |
| [0.90, 0.98) | 292 | 0.946 | 0.935 | -0.81 |
| [0.98, 1.00) | 596 | 0.996 | 1.000 | +1.50 |

## C. Information access and budgets — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'ours_v2_beta1': '18.9', 'sim_design_composite_v2_beta1': '21.6'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'ours_v2_beta1': '22.3', 'sim_design_composite_v2_beta1': '25.5'}); a regret comparison at equal human budget is not at equal simulation budget
- **NA** λ-invariance of methods without design comparisons: no such method was run independently at two values of λ in this directory
- **PASS** per-run information access, counts and budgets: 0 violation(s) in 80 runs
- **PASS** initial designs identical across methods (and λ) for the same problem/dimension/seed: 40/40 (problem, seed) cells consistent

**Query counts per task and method (mean [min–max] over seeds)**

| task | method | runs | N_S | N_O | N_D |
| --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 18.9 [14–26] | 20.1 [8–33] | 40.0 [27–52] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 21.6 [14–36] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 22.3 [16–28] | 26.1 [19–38] | 34.0 [22–41] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 25.5 [17–40] | 0.0 [0–0] | 60.0 [60–60] |

## D. Completeness, balance, mixtures — PASS

- **PASS** 80/80 logs have the full checkpoint sequence
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: 2 methods, identical seed set (20 seeds) for all
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: 2 methods, identical seed set (20 seeds) for all
- **PASS** all 80 runs of the task list (lines for this directory) have a log
- **PASS** library versions: 1 distinct set(s)
- **PASS** one thread count (1) for all runs
- **PASS** one code version for all logs: 584c521550c7dbea (written over 0 min)

**Seeds present per task and method**

| task | method | n | seeds | missing vs union |
| --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |

## E. Model health — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: amplitude shrinkage at the final checkpoint for 2 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_gh = 0.44; sim_design_composite_v2_beta1: slope_gh = 0.40, slope_a = 0.47
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: amplitude shrinkage at the final checkpoint for 2 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.36, slope_gh = 0.44, slope_a = 0.31; sim_design_composite_v2_beta1: slope_U = 0.47, slope_gh = 0.25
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
| ls_a | ours_v2_beta1 | 1920 | 0.047 | 0.426 | 2.828 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_beta1 | 1920 | 0.074 | 0.624 | 3.914 | 0 % | 0 % |
| rho | ours_v2_beta1 | 480 | 0.319 | 0.993 | 5.952 | 0 % | 0 % |
| rho | sim_design_composite_v2_beta1 | 480 | 0.352 | 1.239 | 20.348 | 0 % | 1 % |
| s2 | ours_v2_beta1 | 480 | 2.590 | 12.162 | 41.782 | 0 % | 0 % |
| s2 | sim_design_composite_v2_beta1 | 480 | 1.861 | 9.466 | 301.522 | 0 % | 0 % |

**Logged model diagnostics at the final checkpoint (mean over seeds; computed by pmpbo, not re-derived)**

| task | method | slope Û | slope ĝĥ | slope â | corr â | corr Û | corr ĝĥ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 0.68 | 0.44 | 0.55 | 0.67 | 0.76 | 0.91 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.99 | 0.40 | 0.47 | 0.44 | 0.76 | 0.62 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 0.36 | 0.44 | 0.31 | 0.68 | 0.87 | 0.95 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.47 | 0.25 | 0.63 | 0.79 | 0.85 | 0.83 |

**Recommendations: cube corners and frozen recommendations**

| task | method | runs | final rec on exact vertex | final-rec coords exactly 0/1 | x* coords on bound | compared designs on vertex | frozen over 2nd half | never changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0/20 | 1 % | 0/4 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0/20 | 1 % | 0/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0/20 | 19 % | 1/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0/20 | 21 % | 1/4 | 0 % | 0 % | 0 % |

## F. Determinism (reruns) — NA

- **NA** determinism not checked in this invocation (use --rerun K --code-dir DIR)

## G. Statistics (independent recomputation) — WARN

- **WARN** 2 different tasks in this directory share λ = 1 (RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60; RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60): a summary or figure keyed by (λ, method) would overwrite or pool runs of different tasks — check the project's summary with --diff-summary
- **NA** no project summary given (--diff-summary FILE): the audit's tables were not diffed against the project's
- **INFO** statistics written to reports/v2E/v2_E4_cost8_stats.csv (one row per task × method × checkpoint, and per method pair)
- **PASS** independent statistics computed per task for 2 task(s); nothing is pooled across tasks; paired differences use the seed intersection

**RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.02696**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.1746 ± 0.0141 | 0.0828 ± 0.0140 | 0.0144 ± 0.0033 | 0.53 | 0.0108 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0835 ± 0.0100 | 0.0186 ± 0.0050 | 0.0097 ± 0.0024 | 0.36 | 0.0067 |

**RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0047 ± 0.0046 | +0.18 | 8/20 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0704 ± 0.0113 | 0.0277 ± 0.0044 | 0.0058 ± 0.0014 | 0.35 | 0.0032 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0448 ± 0.0044 | 0.0077 ± 0.0016 | 0.0027 ± 0.0006 | 0.17 | 0.0021 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0031 ± 0.0016 | +0.19 | 9/20 |

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
