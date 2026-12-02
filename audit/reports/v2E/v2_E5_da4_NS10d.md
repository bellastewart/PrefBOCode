# Audit report — /pscratch/sd/i/istewart/prefbo_runs/v2_E5_da4_NS10d

Generated 2026-11-30 15:26 by `audit/audit.py` (audit seed 20261130). Logs: 20 runs, 2 task(s). Code dir: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521` (snapshot bdad7f6e3f9c). Wall time 12 s.

## Verdict: **WARN**

| check | status | FAIL | CANNOT AUDIT | WARN | not checkable |
| --- | --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | WARN | 0 | 0 | 1 | 3 |
| B. Simulated human (calibration, orientation, dependence, query quality) | WARN | 0 | 0 | 2 | 0 |
| C. Information access and budgets | PASS | 0 | 0 | 0 | 1 |
| D. Completeness, balance, mixtures | WARN | 0 | 0 | 2 | 0 |
| E. Model health | WARN | 0 | 0 | 1 | 3 |
| F. Determinism (reruns) | NA | 0 | 0 | 0 | 1 |
| G. Statistics (independent recomputation) | WARN | 0 | 0 | 1 | 1 |
| H. Metamorphic tests on the code | NA | 0 | 0 | 0 | 1 |

## A. Ground truth (U, regret, optimum, reference levels) — WARN

- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150: boundary optimum — 11/20 coordinates of x* on a bound; best cube corner has regret 5.7 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **NA** the lift matrix is not in the logs (field to add: `lift_matrix`)
- **NA** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **INFO** recomputed: U at 300 recommendations (max |diff| 1.7e-16), 300 regrets (max 1.9e-16), 7034 simulation outputs (max 2.2e-16), 0 oracle values (max 0.0e+00)
- **PASS** RE37: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150: logged c_a equals the audit's recomputation (1.115025149)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 2.2e-16)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.1e-16)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150: the code's lift matrix (4 x 20) satisfies its written definition (disjoint supports, variable j in group j, group sizes within one, rows sum to one, weight ratio ≤ 3)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = 0.00e+00)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150: logged u_opt agrees with the audit's own optimum (audit − log = 2.78e-17 = 1.7e-15 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150: reference levels written in the logs (`refs`: BOPE floor 0.17508, best corner 0.09284) agree with the audit's (0.17401, 0.09319) (lifted: floor is set-valued; logged 0.1751, audit's representative 0.1740) (best corner is a search bound at this dimension: logged 0.09284, audit 0.09319; the log has the better vertex)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150: logged c_a equals the audit's recomputation (1.115025149)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.1e-16)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.1e-16)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150: the code's lift matrix (4 x 50) satisfies its written definition (disjoint supports, variable j in group j, group sizes within one, rows sum to one, weight ratio ≤ 3)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = 0.00e+00)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150: logged u_opt agrees with the audit's own optimum (audit − log = 0.00e+00 = 0.0e+00 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150: reference levels written in the logs (`refs`: BOPE floor 0.17888, best corner 0.09688) agree with the audit's (0.17888, 0.09694) (lifted: floor is set-valued; logged 0.1789, audit's representative 0.1789) (best corner is a search bound at this dimension: logged 0.09688, audit 0.09694; the log has the better vertex)

**Reference levels per task (regret in U units and in noise scales s; all from the audit's own optimum)**

| task | s | sd(U)/s | BT error, random pairs | x* coords on bound | BOPE floor | best corner | centre |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | 0.01644 | 5.5 | 7.1 % | 11/20 | 0.1740 (10.6 s) (set-valued argmax; group-constant representative) | 0.0932 (5.7 s) (upper bound) | 0.1338 (8 s) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | 0.01644 | 5.0 | 7.7 % | 22/50 | 0.1789 (10.9 s) (set-valued argmax; group-constant representative) | 0.0969 (5.9 s) (upper bound) | 0.1387 (8 s) |

**Methods against the reference levels (design count N = N_S + 2 N_D; 'seeds below' = seeds whose final regret is below the level)**

| task | method | seeds | mean final regret | N | E[best of N random] | seeds below best corner | seeds below BOPE floor | levels NOT beaten in mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | ours_v2_beta1 | 10 | 0.0184 | 480 | 0.0646 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | ours_v2_beta1 | 10 | 0.0380 | 774 | 0.0806 | 10/10 | 10/10 | – |

## B. Simulated human (calibration, orientation, dependence, query quality) — WARN

- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1 [O] 87 % (median |gap| 6.1 s)
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1 [O] 73 % (median |gap| 4.6 s)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150: ours_v2_beta1 [D] n = 1383: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -0.04, agreement 0.719 vs expected 0.710, scale multiplier 1.12)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150: ours_v2_beta1 [O] n = 117: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.28, agreement 0.957 vs expected 0.963, scale multiplier 0.95)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150: ours_v2_beta1 [D] n = 1372: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.52, agreement 0.713 vs expected 0.724, scale multiplier 0.95)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150: ours_v2_beta1 [O] n = 128: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.53, agreement 0.945 vs expected 0.939, scale multiplier 1.39)
- **PASS** all O-comparisons pooled (n = 245, 192 independent human draws (seed × comparison index) shared across runs): cluster-robust z = +0.63, p = 0.529 (naive z assuming independent runs: +0.59)
- **PASS** all D-comparisons pooled (n = 2755, 1447 independent human draws (seed × comparison index) shared across runs): cluster-robust z = +0.27, p = 0.791 (naive z assuming independent runs: +0.34)

**Simulated human: calibration, orientation, dependence (per task, method, query type)**

| task | method | type | n | observed P(first) | expected | z | agreement with true order (obs / exp) | fitted 1/s multiplier | dependence on a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | ours_v2_beta1 | D | 1383 | 0.505 | 0.506 | -0.04 (z) | 0.719 / 0.710 | 1.12 (p=0.12) | weight of a: 1.04 (should be 1; LR p = 0.53; logL(U) − logL(g∘h only) = +267.7) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | ours_v2_beta1 | O | 117 | 0.521 | 0.517 | +0.28 (MC) | 0.957 / 0.963 | 0.95 (p=0.86) | weight of a: -0.01 (should be 0; LR p = 0.94; logL(g) − logL(g + a) = +66.3) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | ours_v2_beta1 | D | 1372 | 0.522 | 0.516 | +0.52 (z) | 0.713 / 0.724 | 0.95 (p=0.45) | weight of a: 0.96 (should be 1; LR p = 0.55; logL(U) − logL(g∘h only) = +273.6) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | ours_v2_beta1 | O | 128 | 0.609 | 0.599 | +0.53 (MC) | 0.945 / 0.939 | 1.39 (p=0.19) | weight of a: 0.03 (should be 0; LR p = 0.56; logL(g) − logL(g + a) = +98.3) |

**Query quality**

| task | method | type | n | foregone (|gap| > 3 s) | median |gap| / s | near-duplicate | repeated pair | comparison designs on a cube vertex |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | ours_v2_beta1 | D | 1383 | 15 % | 0.7 | 0.0 % | 8 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | ours_v2_beta1 | O | 117 | 87 % | 6.1 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | ours_v2_beta1 | D | 1372 | 16 % | 0.8 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | ours_v2_beta1 | O | 128 | 73 % | 4.6 | 0.0 % | 2 % | – |

**Binned reliability, all O-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 79 | 0.004 | 0.000 | -0.55 |
| [0.02, 0.10) | 13 | 0.050 | 0.077 | +0.45 |
| [0.10, 0.30) | 8 | 0.201 | 0.125 | -0.54 |
| [0.30, 0.50) | 6 | 0.433 | 0.667 | +1.16 |
| [0.50, 0.70) | 9 | 0.639 | 0.778 | +0.87 |
| [0.70, 0.90) | 14 | 0.827 | 0.714 | -1.13 |
| [0.90, 0.98) | 20 | 0.955 | 1.000 | +0.98 |
| [0.98, 1.00) | 96 | 0.996 | 1.000 | +0.60 |

**Binned reliability, all D-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 170 | 0.003 | 0.000 | -0.73 |
| [0.02, 0.10) | 92 | 0.063 | 0.054 | -0.33 |
| [0.10, 0.30) | 319 | 0.208 | 0.194 | -0.60 |
| [0.30, 0.50) | 764 | 0.414 | 0.428 | +0.81 |
| [0.50, 0.70) | 754 | 0.588 | 0.582 | -0.32 |
| [0.70, 0.90) | 353 | 0.790 | 0.813 | +1.07 |
| [0.90, 0.98) | 103 | 0.945 | 0.922 | -0.99 |
| [0.98, 1.00) | 200 | 0.997 | 1.000 | +0.75 |

## C. Information access and budgets — PASS

- **NA** λ-invariance of methods without design comparisons: no such method was run independently at two values of λ in this directory
- **PASS** per-run information access, counts and budgets: 0 violation(s) in 20 runs
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150: simulation and comparison counts equal across methods that should match
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150: simulation and comparison counts equal across methods that should match
- **PASS** initial designs identical across methods (and λ) for the same problem/dimension/seed: 20/20 (problem, seed) cells consistent

**Query counts per task and method (mean [min–max] over seeds)**

| task | method | runs | N_S | N_O | N_D |
| --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | ours_v2_beta1 | 10 | 203.3 [200–211] | 11.7 [4–17] | 138.3 [133–146] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | ours_v2_beta1 | 10 | 500.1 [500–501] | 12.8 [2–29] | 137.2 [121–148] |

## D. Completeness, balance, mixtures — WARN

- **WARN** method ours_v2_beta1: its configuration differs between the tasks of this directory (fields ['n_init_sim']; one configuration per task) — rows of different tasks are not the same method setting
- **WARN** run options vary within the directory: {'n_init_sim': ['200', '500']}
- **PASS** 20/20 logs have the full checkpoint sequence
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150: 1 methods, identical seed set (10 seeds) for all
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150: 1 methods, identical seed set (10 seeds) for all
- **PASS** all 20 runs of the task list (lines for this directory) have a log
- **PASS** library versions: 1 distinct set(s)
- **PASS** one thread count (1) for all runs
- **PASS** one code version for all logs: 584c521550c7dbea (written over 10 min)

**Seeds present per task and method**

| task | method | n | seeds | missing vs union |
| --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |

## E. Model health — WARN

- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150: amplitude shrinkage at the final checkpoint for 1 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.29, slope_a = 0.24
- **NA** hyperparameter bounds/priors are not logged: pile-up at the directory-wide extreme is used as a proxy for 'at bound'
- **NA** identical-queries-across-λ: only one λ per method in this directory
- **NA** fields absent from the logs that would make model-health checks direct: `hyperparameters` (kernel hyperparameters after every fit, with their bounds/priors); `fit_log` (per-fit convergence flag, iterations, gradient norm); `env` (OMP/MKL thread env, hostname, device)
- **INFO** identical-trajectory test across methods done for every method pair with common seeds
- **PASS** non-finite values: 0 log(s) affected

**Fit status (as logged)**

| method | runs | non-converged fits / run | per human comparison | fit exceptions | other events |
| --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 20 | 8.3 | 0.06 | 0 | – |

**Logged hyperparameters (checkpoint diagnostics); pile-up = share within 1 % of the directory-wide min / max**

| hyperparameter | method | n values | min | median | max | at min | at max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ls_a | ours_v2_beta1 | 10500 | 0.081 | 1.911 | 16.769 | 0 % | 0 % |
| rho | ours_v2_beta1 | 300 | 0.132 | 1.081 | 218.350 | 0 % | 0 % |
| s2 | ours_v2_beta1 | 300 | 1.956 | 17.582 | 696.721 | 0 % | 0 % |

**Logged model diagnostics at the final checkpoint (mean over seeds; computed by pmpbo, not re-derived)**

| task | method | slope Û | slope ĝĥ | slope â | corr â | corr Û | corr ĝĥ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | ours_v2_beta1 | 0.69 | 0.71 | 0.64 | 0.53 | 0.64 | 0.91 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | ours_v2_beta1 | 0.29 | 0.64 | 0.24 | 0.41 | 0.51 | 0.81 |

**Recommendations: cube corners and frozen recommendations**

| task | method | runs | final rec on exact vertex | final-rec coords exactly 0/1 | x* coords on bound | compared designs on vertex | frozen over 2nd half | never changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | ours_v2_beta1 | 10 | 0/10 | 52 % | 11/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | ours_v2_beta1 | 10 | 0/10 | 35 % | 22/50 | 0 % | 0 % | 0 % |

## F. Determinism (reruns) — NA

- **NA** determinism not checked in this invocation (use --rerun K --code-dir DIR)

## G. Statistics (independent recomputation) — WARN

- **WARN** 2 different tasks in this directory share λ = 1 (RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150; RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150): a summary or figure keyed by (λ, method) would overwrite or pool runs of different tasks — check the project's summary with --diff-summary
- **NA** no project summary given (--diff-summary FILE): the audit's tables were not diffed against the project's
- **INFO** statistics written to reports/v2E/v2_E5_da4_NS10d_stats.csv (one row per task × method × checkpoint, and per method pair)
- **PASS** independent statistics computed per task for 2 task(s); nothing is pooled across tasks; paired differences use the seed intersection

**RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @50 | @100 | final @150 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0434 ± 0.0065 | 0.0220 ± 0.0036 | 0.0184 ± 0.0041 | 1.12 | 0.0112 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @50 | @100 | final @150 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0651 ± 0.0043 | 0.0493 ± 0.0078 | 0.0380 ± 0.0062 | 2.31 | 0.0312 |

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
