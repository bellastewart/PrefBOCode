# Audit report — /pscratch/sd/i/istewart/prefbo_runs/v2_E4_cost4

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
- **INFO** recomputed: U at 960 recommendations (max |diff| 1.1e-16), 960 regrets (max 1.4e-16), 1680 simulation outputs (max 0.0e+00), 0 oracle values (max 0.0e+00)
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
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0.0163 | 112 | 0.0175 | 20/20 | 20/20 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0.0153 | 139 | 0.0157 | 20/20 | 20/20 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0.0052 | 111 | 0.0221 | 20/20 | 20/20 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0.0057 | 143 | 0.0195 | 20/20 | 20/20 | – |

## B. Simulated human (calibration, orientation, dependence, query quality) — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1 [O] 79 % (median |gap| 7.5 s)
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1 [O] 75 % (median |gap| 7.8 s)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: ours_v2_beta1 [D] n = 918: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +1.35, agreement 0.828 vs expected 0.826, scale multiplier 0.99)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: ours_v2_beta1 [O] n = 282: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.30, agreement 0.968 vs expected 0.960, scale multiplier 1.38)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: sim_design_composite_v2_beta1 [D] n = 1200: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -0.25, agreement 0.784 vs expected 0.789, scale multiplier 0.97)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: ours_v2_beta1 [D] n = 884: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.55, agreement 0.778 vs expected 0.798, scale multiplier 0.98)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: ours_v2_beta1 [O] n = 316: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -0.84, agreement 0.946 vs expected 0.928, scale multiplier 1.09)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: sim_design_composite_v2_beta1 [D] n = 1200: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.27, agreement 0.802 vs expected 0.801, scale multiplier 0.98)
- **PASS** all O-comparisons pooled (n = 598, 420 independent human draws (seed × comparison index) shared across runs): cluster-robust z = -0.51, p = 0.61 (naive z assuming independent runs: -0.49)
- **PASS** all D-comparisons pooled (n = 4202, 1200 independent human draws (seed × comparison index) shared across runs): cluster-robust z = +0.55, p = 0.58 (naive z assuming independent runs: +0.87)

**Simulated human: calibration, orientation, dependence (per task, method, query type)**

| task | method | type | n | observed P(first) | expected | z | agreement with true order (obs / exp) | fitted 1/s multiplier | dependence on a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 918 | 0.516 | 0.501 | +1.35 (z) | 0.828 / 0.826 | 0.99 (p=0.94) | weight of a: 1.01 (should be 1; LR p = 0.59; logL(U) − logL(g∘h only) = +1108.6) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 282 | 0.411 | 0.408 | +0.30 (MC) | 0.968 / 0.960 | 1.38 (p=0.11) | weight of a: 0.04 (should be 0; LR p = 0.48; logL(g) − logL(g + a) = +541.1) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 0.498 | 0.501 | -0.25 (z) | 0.784 / 0.789 | 0.97 (p=0.71) | weight of a: 0.99 (should be 1; LR p = 0.59; logL(U) − logL(g∘h only) = +1316.1) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 884 | 0.531 | 0.524 | +0.55 (z) | 0.778 / 0.798 | 0.98 (p=0.83) | weight of a: 0.94 (should be 1; LR p = 0.3; logL(U) − logL(g∘h only) = +242.0) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 316 | 0.592 | 0.602 | -0.84 (MC) | 0.946 / 0.928 | 1.09 (p=0.63) | weight of a: 0.00 (should be 0; LR p = 0.92; logL(g) − logL(g + a) = +173.4) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 0.514 | 0.511 | +0.27 (z) | 0.802 / 0.801 | 0.98 (p=0.81) | weight of a: 0.98 (should be 1; LR p = 0.68; logL(U) − logL(g∘h only) = +361.0) |

**Query quality**

| task | method | type | n | foregone (|gap| > 3 s) | median |gap| / s | near-duplicate | repeated pair | comparison designs on a cube vertex |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 918 | 35 % | 2.0 | 0.0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 282 | 79 % | 7.5 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 30 % | 1.5 | 0.0 % | 2 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 884 | 32 % | 1.4 | 0.0 % | 1 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 316 | 75 % | 7.8 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 35 % | 1.6 | 0.0 % | 4 % | 0 % |

**Binned reliability, all O-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 208 | 0.001 | 0.000 | -0.55 |
| [0.02, 0.10) | 29 | 0.050 | 0.034 | -0.38 |
| [0.10, 0.30) | 31 | 0.177 | 0.097 | -1.18 |
| [0.30, 0.50) | 27 | 0.407 | 0.333 | -0.78 |
| [0.50, 0.70) | 24 | 0.603 | 0.708 | +1.06 |
| [0.70, 0.90) | 24 | 0.836 | 0.792 | -0.60 |
| [0.90, 0.98) | 42 | 0.951 | 0.976 | +0.76 |
| [0.98, 1.00) | 213 | 0.999 | 1.000 | +0.55 |

**Binned reliability, all D-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 522 | 0.004 | 0.000 | -1.38 |
| [0.02, 0.10) | 346 | 0.056 | 0.049 | -0.60 |
| [0.10, 0.30) | 472 | 0.204 | 0.210 | +0.31 |
| [0.30, 0.50) | 711 | 0.409 | 0.440 | +1.69 |
| [0.50, 0.70) | 752 | 0.594 | 0.612 | +0.98 |
| [0.70, 0.90) | 512 | 0.807 | 0.781 | -1.52 |
| [0.90, 0.98) | 284 | 0.944 | 0.937 | -0.53 |
| [0.98, 1.00) | 603 | 0.996 | 1.000 | +1.50 |

## C. Information access and budgets — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'ours_v2_beta1': '19.9', 'sim_design_composite_v2_beta1': '18.8'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'ours_v2_beta1': '22.1', 'sim_design_composite_v2_beta1': '23.1'}); a regret comparison at equal human budget is not at equal simulation budget
- **NA** λ-invariance of methods without design comparisons: no such method was run independently at two values of λ in this directory
- **PASS** per-run information access, counts and budgets: 0 violation(s) in 80 runs
- **PASS** initial designs identical across methods (and λ) for the same problem/dimension/seed: 40/40 (problem, seed) cells consistent

**Query counts per task and method (mean [min–max] over seeds)**

| task | method | runs | N_S | N_O | N_D |
| --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 19.9 [14–28] | 14.1 [6–21] | 45.9 [39–54] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 18.8 [13–24] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 22.1 [18–29] | 15.8 [11–25] | 44.2 [35–49] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 23.1 [15–40] | 0.0 [0–0] | 60.0 [60–60] |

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
  - ours_v2_beta1: slope_gh = 0.49; sim_design_composite_v2_beta1: slope_gh = 0.33, slope_a = 0.50
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: amplitude shrinkage at the final checkpoint for 2 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.40, slope_gh = 0.48, slope_a = 0.35; sim_design_composite_v2_beta1: slope_gh = 0.40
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
| ls_a | ours_v2_beta1 | 1920 | 0.092 | 0.480 | 3.769 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_beta1 | 1920 | 0.078 | 0.599 | 3.914 | 0 % | 0 % |
| rho | ours_v2_beta1 | 480 | 0.326 | 1.022 | 6.796 | 0 % | 0 % |
| rho | sim_design_composite_v2_beta1 | 480 | 0.337 | 1.244 | 19.566 | 0 % | 0 % |
| s2 | ours_v2_beta1 | 480 | 2.590 | 11.190 | 345.955 | 0 % | 0 % |
| s2 | sim_design_composite_v2_beta1 | 480 | 1.506 | 9.446 | 1000.000 | 0 % | 1 % |

**Logged model diagnostics at the final checkpoint (mean over seeds; computed by pmpbo, not re-derived)**

| task | method | slope Û | slope ĝĥ | slope â | corr â | corr Û | corr ĝĥ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 0.71 | 0.49 | 0.57 | 0.68 | 0.76 | 0.92 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.90 | 0.33 | 0.50 | 0.49 | 0.74 | 0.63 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 0.40 | 0.48 | 0.35 | 0.61 | 0.83 | 0.92 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.52 | 0.40 | 0.59 | 0.74 | 0.84 | 0.80 |

**Recommendations: cube corners and frozen recommendations**

| task | method | runs | final rec on exact vertex | final-rec coords exactly 0/1 | x* coords on bound | compared designs on vertex | frozen over 2nd half | never changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0/20 | 1 % | 0/4 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0/20 | 2 % | 0/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0/20 | 22 % | 1/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0/20 | 20 % | 1/4 | 0 % | 0 % | 0 % |

## F. Determinism (reruns) — NA

- **NA** determinism not checked in this invocation (use --rerun K --code-dir DIR)

## G. Statistics (independent recomputation) — WARN

- **WARN** 2 different tasks in this directory share λ = 1 (RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60; RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60): a summary or figure keyed by (λ, method) would overwrite or pool runs of different tasks — check the project's summary with --diff-summary
- **NA** no project summary given (--diff-summary FILE): the audit's tables were not diffed against the project's
- **INFO** statistics written to reports/v2E/v2_E4_cost4_stats.csv (one row per task × method × checkpoint, and per method pair)
- **PASS** independent statistics computed per task for 2 task(s); nothing is pooled across tasks; paired differences use the seed intersection

**RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.02696**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.1463 ± 0.0199 | 0.0498 ± 0.0080 | 0.0163 ± 0.0055 | 0.60 | 0.0077 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.1011 ± 0.0101 | 0.0269 ± 0.0052 | 0.0153 ± 0.0030 | 0.57 | 0.0123 |

**RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0010 ± 0.0062 | +0.04 | 9/20 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0361 ± 0.0072 | 0.0123 ± 0.0023 | 0.0052 ± 0.0015 | 0.32 | 0.0036 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0334 ± 0.0042 | 0.0083 ± 0.0022 | 0.0057 ± 0.0016 | 0.35 | 0.0037 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0005 ± 0.0022 | -0.03 | 8/20 |

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
