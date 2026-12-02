# Audit report — /pscratch/sd/i/istewart/prefbo_runs/v2_E5_da4_lam2_NS10d

Generated 2026-11-30 15:26 by `audit/audit.py` (audit seed 20261130). Logs: 20 runs, 2 task(s). Code dir: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521` (snapshot bdad7f6e3f9c). Wall time 12 s.

## Verdict: **WARN**

| check | status | FAIL | CANNOT AUDIT | WARN | not checkable |
| --- | --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | WARN | 0 | 0 | 3 | 3 |
| B. Simulated human (calibration, orientation, dependence, query quality) | WARN | 0 | 0 | 2 | 0 |
| C. Information access and budgets | PASS | 0 | 0 | 0 | 1 |
| D. Completeness, balance, mixtures | WARN | 0 | 0 | 2 | 0 |
| E. Model health | WARN | 0 | 0 | 1 | 3 |
| F. Determinism (reruns) | NA | 0 | 0 | 0 | 1 |
| G. Statistics (independent recomputation) | WARN | 0 | 0 | 1 | 1 |
| H. Metamorphic tests on the code | NA | 0 | 0 | 0 | 1 |

## A. Ground truth (U, regret, optimum, reference levels) — WARN

- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: boundary optimum — 10/20 coordinates of x* on a bound; best cube corner has regret 11.7 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: near-deterministic human — sd(U)/s = 10.0, range(U)/s = 75, random pairs answered against the true order 3.9 % of the time; latent variance 99 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150: near-deterministic human — sd(U)/s = 9.6, range(U)/s = 65, random pairs answered against the true order 4.2 % of the time; latent variance 92 must be representable by every preference model (check output-scale priors/bounds)
- **NA** the lift matrix is not in the logs (field to add: `lift_matrix`)
- **NA** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **INFO** recomputed: U at 300 recommendations (max |diff| 1.4e-16), 300 regrets (max 1.9e-16), 7011 simulation outputs (max 2.2e-16), 0 oracle values (max 0.0e+00)
- **PASS** RE37: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: logged c_a equals the audit's recomputation (1.115025149)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 4.4e-16)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 2.2e-16)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: the code's lift matrix (4 x 20) satisfies its written definition (disjoint supports, variable j in group j, group sizes within one, rows sum to one, weight ratio ≤ 3)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = 0.00e+00)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: logged u_opt agrees with the audit's own optimum (audit − log = 5.55e-17 = 3.4e-15 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: reference levels written in the logs (`refs`: BOPE floor 0.35905, best corner 0.19278) agree with the audit's (0.35692, 0.19314) (lifted: floor is set-valued; logged 0.3590, audit's representative 0.3569) (best corner is a search bound at this dimension: logged 0.1928, audit 0.1931; the log has the better vertex)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150: logged c_a equals the audit's recomputation (1.115025149)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 2.2e-16)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 2.2e-16)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150: the code's lift matrix (4 x 50) satisfies its written definition (disjoint supports, variable j in group j, group sizes within one, rows sum to one, weight ratio ≤ 3)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = 0.00e+00)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150: logged u_opt agrees with the audit's own optimum (audit − log = 8.33e-17 = 5.1e-15 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150: reference levels written in the logs (`refs`: BOPE floor 0.36211, best corner 0.19715) agree with the audit's (0.36211, 0.19722) (lifted: floor is set-valued; logged 0.3621, audit's representative 0.3621) (best corner is a search bound at this dimension: logged 0.1972, audit 0.1972; the log has the better vertex)

**Reference levels per task (regret in U units and in noise scales s; all from the audit's own optimum)**

| task | s | sd(U)/s | BT error, random pairs | x* coords on bound | BOPE floor | best corner | centre |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | 0.01644 | 10.0 | 3.9 % | 10/20 | 0.3569 (21.7 s) (set-valued argmax; group-constant representative) | 0.1931 (11.7 s) (upper bound) | 0.1780 (11 s) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | 0.01644 | 9.6 | 4.2 % | 23/50 | 0.3621 (22.0 s) (set-valued argmax; group-constant representative) | 0.1972 (12.0 s) (upper bound) | 0.1832 (11 s) |

**Methods against the reference levels (design count N = N_S + 2 N_D; 'seeds below' = seeds whose final regret is below the level)**

| task | method | seeds | mean final regret | N | E[best of N random] | seeds below best corner | seeds below BOPE floor | levels NOT beaten in mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | 10 | 0.0329 | 482 | 0.0775 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | 10 | 0.0479 | 775 | 0.0903 | 10/10 | 10/10 | – |

## B. Simulated human (calibration, orientation, dependence, query quality) — WARN

- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1 [O] 82 % (median |gap| 5.9 s)
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1 [O] 68 % (median |gap| 4.3 s)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: ours_v2_beta1 [D] n = 1405: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.13, agreement 0.749 vs expected 0.746, scale multiplier 1.03)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: ours_v2_beta1 [O] n = 95: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.11, agreement 0.947 vs expected 0.955, scale multiplier 0.80)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150: ours_v2_beta1 [D] n = 1376: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +1.18, agreement 0.749 vs expected 0.760, scale multiplier 1.04)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150: ours_v2_beta1 [O] n = 124: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +1.03, agreement 0.903 vs expected 0.926, scale multiplier 1.20)
- **PASS** all O-comparisons pooled (n = 219, 179 independent human draws (seed × comparison index) shared across runs): cluster-robust z = +0.91, p = 0.365 (naive z assuming independent runs: +0.91)
- **PASS** all D-comparisons pooled (n = 2781, 1460 independent human draws (seed × comparison index) shared across runs): cluster-robust z = +0.73, p = 0.468 (naive z assuming independent runs: +0.91)

**Simulated human: calibration, orientation, dependence (per task, method, query type)**

| task | method | type | n | observed P(first) | expected | z | agreement with true order (obs / exp) | fitted 1/s multiplier | dependence on a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | D | 1405 | 0.500 | 0.499 | +0.13 (z) | 0.749 / 0.746 | 1.03 (p=0.65) | weight of a: 1.08 (should be 1; LR p = 0.15; logL(U) − logL(g∘h only) = +453.8) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | O | 95 | 0.568 | 0.566 | +0.11 (MC) | 0.947 / 0.955 | 0.80 (p=0.38) | weight of a: -0.05 (should be 0; LR p = 0.17; logL(g) − logL(g + a) = +242.0) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | D | 1376 | 0.532 | 0.520 | +1.18 (z) | 0.749 / 0.760 | 1.04 (p=0.6) | weight of a: 1.08 (should be 1; LR p = 0.23; logL(U) − logL(g∘h only) = +428.9) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | O | 124 | 0.589 | 0.567 | +1.03 (MC) | 0.903 / 0.926 | 1.20 (p=0.42) | weight of a: 0.04 (should be 0; LR p = 0.15; logL(g) − logL(g + a) = +228.1) |

**Query quality**

| task | method | type | n | foregone (|gap| > 3 s) | median |gap| / s | near-duplicate | repeated pair | comparison designs on a cube vertex |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | D | 1405 | 24 % | 0.9 | 0.0 % | 5 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | O | 95 | 82 % | 5.9 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | D | 1376 | 25 % | 1.0 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | O | 124 | 68 % | 4.3 | 0.0 % | 2 % | – |

**Binned reliability, all O-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 65 | 0.004 | 0.000 | -0.51 |
| [0.02, 0.10) | 12 | 0.061 | 0.083 | +0.33 |
| [0.10, 0.30) | 7 | 0.165 | 0.143 | -0.16 |
| [0.30, 0.50) | 9 | 0.410 | 0.778 | +2.26 |
| [0.50, 0.70) | 11 | 0.623 | 0.545 | -0.53 |
| [0.70, 0.90) | 12 | 0.831 | 0.833 | +0.02 |
| [0.90, 0.98) | 22 | 0.949 | 1.000 | +1.10 |
| [0.98, 1.00) | 81 | 0.996 | 0.988 | -1.09 |

**Binned reliability, all D-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 269 | 0.003 | 0.000 | -0.89 |
| [0.02, 0.10) | 126 | 0.059 | 0.024 | -1.68 |
| [0.10, 0.30) | 323 | 0.208 | 0.217 | +0.40 |
| [0.30, 0.50) | 642 | 0.414 | 0.441 | +1.38 |
| [0.50, 0.70) | 661 | 0.590 | 0.581 | -0.50 |
| [0.70, 0.90) | 327 | 0.794 | 0.832 | +1.72 |
| [0.90, 0.98) | 129 | 0.943 | 0.938 | -0.23 |
| [0.98, 1.00) | 304 | 0.998 | 0.993 | -1.53 |

## C. Information access and budgets — PASS

- **NA** λ-invariance of methods without design comparisons: no such method was run independently at two values of λ in this directory
- **PASS** per-run information access, counts and budgets: 0 violation(s) in 20 runs
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: simulation and comparison counts equal across methods that should match
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150: simulation and comparison counts equal across methods that should match
- **PASS** initial designs identical across methods (and λ) for the same problem/dimension/seed: 20/20 (problem, seed) cells consistent

**Query counts per task and method (mean [min–max] over seeds)**

| task | method | runs | N_S | N_O | N_D |
| --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | 10 | 201.1 [200–202] | 9.5 [4–17] | 140.5 [133–146] |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | 10 | 500.0 [500–500] | 12.4 [2–29] | 137.6 [121–148] |

## D. Completeness, balance, mixtures — WARN

- **WARN** method ours_v2_beta1: its configuration differs between the tasks of this directory (fields ['n_init_sim']; one configuration per task) — rows of different tasks are not the same method setting
- **WARN** run options vary within the directory: {'n_init_sim': ['200', '500']}
- **PASS** 20/20 logs have the full checkpoint sequence
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: 1 methods, identical seed set (10 seeds) for all
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150: 1 methods, identical seed set (10 seeds) for all
- **PASS** all 20 runs of the task list (lines for this directory) have a log
- **PASS** library versions: 1 distinct set(s)
- **PASS** one thread count (1) for all runs
- **PASS** one code version for all logs: 584c521550c7dbea (written over 10 min)

**Seeds present per task and method**

| task | method | n | seeds | missing vs union |
| --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |

## E. Model health — WARN

- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150: amplitude shrinkage at the final checkpoint for 1 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.33, slope_a = 0.32
- **NA** hyperparameter bounds/priors are not logged: pile-up at the directory-wide extreme is used as a proxy for 'at bound'
- **NA** identical-queries-across-λ: only one λ per method in this directory
- **NA** fields absent from the logs that would make model-health checks direct: `hyperparameters` (kernel hyperparameters after every fit, with their bounds/priors); `fit_log` (per-fit convergence flag, iterations, gradient norm); `env` (OMP/MKL thread env, hostname, device)
- **INFO** identical-trajectory test across methods done for every method pair with common seeds
- **PASS** non-finite values: 0 log(s) affected

**Fit status (as logged)**

| method | runs | non-converged fits / run | per human comparison | fit exceptions | other events |
| --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 20 | 9.8 | 0.07 | 0 | – |

**Logged hyperparameters (checkpoint diagnostics); pile-up = share within 1 % of the directory-wide min / max**

| hyperparameter | method | n values | min | median | max | at min | at max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ls_a | ours_v2_beta1 | 10500 | 0.178 | 2.130 | 11.579 | 0 % | 0 % |
| rho | ours_v2_beta1 | 300 | 0.305 | 1.982 | 85.174 | 0 % | 0 % |
| s2 | ours_v2_beta1 | 300 | 1.956 | 16.472 | 407.863 | 0 % | 0 % |

**Logged model diagnostics at the final checkpoint (mean over seeds; computed by pmpbo, not re-derived)**

| task | method | slope Û | slope ĝĥ | slope â | corr â | corr Û | corr ĝĥ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | 0.62 | 0.59 | 0.62 | 0.74 | 0.76 | 0.84 |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | 0.33 | 0.71 | 0.32 | 0.70 | 0.72 | 0.89 |

**Recommendations: cube corners and frozen recommendations**

| task | method | runs | final rec on exact vertex | final-rec coords exactly 0/1 | x* coords on bound | compared designs on vertex | frozen over 2nd half | never changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | 10 | 0/10 | 44 % | 10/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | 10 | 0/10 | 42 % | 23/50 | 0 % | 0 % | 0 % |

## F. Determinism (reruns) — NA

- **NA** determinism not checked in this invocation (use --rerun K --code-dir DIR)

## G. Statistics (independent recomputation) — WARN

- **WARN** 2 different tasks in this directory share λ = 2 (RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150; RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150): a summary or figure keyed by (λ, method) would overwrite or pool runs of different tasks — check the project's summary with --diff-summary
- **NA** no project summary given (--diff-summary FILE): the audit's tables were not diffed against the project's
- **INFO** statistics written to reports/v2E/v2_E5_da4_lam2_NS10d_stats.csv (one row per task × method × checkpoint, and per method pair)
- **PASS** independent statistics computed per task for 2 task(s); nothing is pooled across tasks; paired differences use the seed intersection

**RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @50 | @100 | final @150 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0654 ± 0.0068 | 0.0239 ± 0.0029 | 0.0329 ± 0.0078 | 2.00 | 0.0286 |

**RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @50 | @100 | final @150 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1017 ± 0.0108 | 0.0648 ± 0.0074 | 0.0479 ± 0.0047 | 2.91 | 0.0438 |

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
