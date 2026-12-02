# Audit report — /pscratch/sd/i/istewart/prefbo_runs/v2_E5_da1_NS10d

Generated 2026-11-30 15:25 by `audit/audit.py` (audit seed 20261130). Logs: 20 runs, 2 task(s). Code dir: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521` (snapshot bdad7f6e3f9c). Wall time 13 s.

## Verdict: **WARN**

| check | status | FAIL | CANNOT AUDIT | WARN | not checkable |
| --- | --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | WARN | 0 | 0 | 2 | 3 |
| B. Simulated human (calibration, orientation, dependence, query quality) | WARN | 0 | 0 | 1 | 0 |
| C. Information access and budgets | PASS | 0 | 0 | 0 | 1 |
| D. Completeness, balance, mixtures | WARN | 0 | 0 | 2 | 0 |
| E. Model health | WARN | 0 | 0 | 2 | 3 |
| F. Determinism (reruns) | NA | 0 | 0 | 0 | 1 |
| G. Statistics (independent recomputation) | WARN | 0 | 0 | 1 | 1 |
| H. Metamorphic tests on the code | NA | 0 | 0 | 0 | 1 |

## A. Ground truth (U, regret, optimum, reference levels) — WARN

- **WARN** RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150: boundary optimum — 14/20 coordinates of x* on a bound; best cube corner has regret 6.2 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150: boundary optimum — 36/50 coordinates of x* on a bound; best cube corner has regret 6.1 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **NA** the lift matrix is not in the logs (field to add: `lift_matrix`)
- **NA** RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **INFO** recomputed: U at 300 recommendations (max |diff| 1.1e-16), 300 regrets (max 1.1e-16), 7077 simulation outputs (max 3.3e-16), 0 oracle values (max 0.0e+00)
- **PASS** RE37: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150: logged c_a equals the audit's recomputation (0.5575350567)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 2.2e-16)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.1e-16)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150: the code's lift matrix (4 x 20) satisfies its written definition (disjoint supports, variable j in group j, group sizes within one, rows sum to one, weight ratio ≤ 3)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = 0.00e+00)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150: logged u_opt agrees with the audit's own optimum (audit − log = 0.00e+00 = 0.0e+00 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150: reference levels written in the logs (`refs`: BOPE floor 0.52019, best corner 0.10155) agree with the audit's (0.48707, 0.10154) (lifted: floor is set-valued; logged 0.5202, audit's representative 0.4871) (best corner is a search bound at this dimension: logged 0.1015, audit 0.1015; the audit found a better vertex)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150: logged c_a equals the audit's recomputation (0.5575350567)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 2.2e-16)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.1e-16)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150: the code's lift matrix (4 x 50) satisfies its written definition (disjoint supports, variable j in group j, group sizes within one, rows sum to one, weight ratio ≤ 3)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = -2.78e-17)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150: logged u_opt agrees with the audit's own optimum (audit − log = 0.00e+00 = 0.0e+00 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150: reference levels written in the logs (`refs`: BOPE floor 0.48773, best corner 0.10053) agree with the audit's (0.48773, 0.10049) (lifted: floor is set-valued; logged 0.4877, audit's representative 0.4877) (best corner is a search bound at this dimension: logged 0.1005, audit 0.1005; the audit found a better vertex)

**Reference levels per task (regret in U units and in noise scales s; all from the audit's own optimum)**

| task | s | sd(U)/s | BT error, random pairs | x* coords on bound | BOPE floor | best corner | centre |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | 0.01644 | 9.1 | 6.2 % | 14/20 | 0.4871 (29.6 s) (set-valued argmax; group-constant representative) | 0.1015 (6.2 s) (upper bound) | 0.1424 (9 s) |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | 0.01644 | 9.2 | 6.9 % | 36/50 | 0.4877 (29.7 s) (set-valued argmax; group-constant representative) | 0.1005 (6.1 s) (upper bound) | 0.1431 (9 s) |

**Methods against the reference levels (design count N = N_S + 2 N_D; 'seeds below' = seeds whose final regret is below the level)**

| task | method | seeds | mean final regret | N | E[best of N random] | seeds below best corner | seeds below BOPE floor | levels NOT beaten in mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | 10 | 0.0226 | 496 | 0.0596 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | 10 | 0.0557 | 787 | 0.0701 | 10/10 | 10/10 | – |

## B. Simulated human (calibration, orientation, dependence, query quality) — WARN

- **WARN** RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1 [O] 75 % (median |gap| 6.3 s)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150: ours_v2_beta1 [D] n = 1441: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.52, agreement 0.667 vs expected 0.682, scale multiplier 0.92)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150: ours_v2_beta1 [O] n = 59: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -0.36, agreement 0.932 vs expected 0.937, scale multiplier 0.85)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150: ours_v2_beta1 [D] n = 1436: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -0.16, agreement 0.658 vs expected 0.667, scale multiplier 1.05)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150: ours_v2_beta1 [O] n = 64: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +1.43, agreement 0.891 vs expected 0.884, scale multiplier 1.97)
- **PASS** all O-comparisons pooled (n = 123, 93 independent human draws (seed × comparison index) shared across runs): cluster-robust z = +0.99, p = 0.32 (naive z assuming independent runs: +0.94)
- **PASS** all D-comparisons pooled (n = 2877, 1470 independent human draws (seed × comparison index) shared across runs): cluster-robust z = +0.19, p = 0.85 (naive z assuming independent runs: +0.25)

**Simulated human: calibration, orientation, dependence (per task, method, query type)**

| task | method | type | n | observed P(first) | expected | z | agreement with true order (obs / exp) | fitted 1/s multiplier | dependence on a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | D | 1441 | 0.491 | 0.485 | +0.52 (z) | 0.667 / 0.682 | 0.92 (p=0.32) | weight of a: 1.00 (should be 1; LR p = 0.99; logL(U) − logL(g∘h only) = +359.7) |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | O | 59 | 0.475 | 0.485 | -0.36 (MC) | 0.932 / 0.937 | 0.85 (p=0.64) | weight of a: 0.08 (should be 0; LR p = 0.033; logL(g) − logL(g + a) = +191.6) |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | D | 1436 | 0.501 | 0.503 | -0.16 (z) | 0.658 / 0.667 | 1.05 (p=0.58) | weight of a: 1.10 (should be 1; LR p = 0.22; logL(U) − logL(g∘h only) = +321.3) |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | O | 64 | 0.578 | 0.528 | +1.43 (MC) | 0.891 / 0.884 | 1.97 (p=0.056) | weight of a: -0.04 (should be 0; LR p = 0.32; logL(g) − logL(g + a) = +312.7) |

**Query quality**

| task | method | type | n | foregone (|gap| > 3 s) | median |gap| / s | near-duplicate | repeated pair | comparison designs on a cube vertex |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | D | 1441 | 13 % | 0.5 | 0.0 % | 10 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | O | 59 | 75 % | 6.3 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | D | 1436 | 13 % | 0.4 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | O | 64 | 48 % | 2.9 | 0.0 % | 0 % | – |

**Binned reliability, all O-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 37 | 0.003 | 0.000 | -0.36 |
| [0.02, 0.10) | 6 | 0.047 | 0.167 | +1.41 |
| [0.10, 0.30) | 10 | 0.191 | 0.100 | -0.74 |
| [0.30, 0.50) | 8 | 0.432 | 0.625 | +1.11 |
| [0.50, 0.70) | 7 | 0.590 | 0.571 | -0.10 |
| [0.70, 0.90) | 11 | 0.855 | 0.909 | +0.51 |
| [0.90, 0.98) | 14 | 0.940 | 1.000 | +0.95 |
| [0.98, 1.00) | 30 | 0.997 | 1.000 | +0.28 |

**Binned reliability, all D-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 167 | 0.003 | 0.000 | -0.71 |
| [0.02, 0.10) | 85 | 0.055 | 0.059 | +0.14 |
| [0.10, 0.30) | 221 | 0.220 | 0.199 | -0.74 |
| [0.30, 0.50) | 994 | 0.422 | 0.448 | +1.62 |
| [0.50, 0.70) | 975 | 0.578 | 0.570 | -0.52 |
| [0.70, 0.90) | 222 | 0.787 | 0.748 | -1.45 |
| [0.90, 0.98) | 66 | 0.942 | 0.970 | +0.96 |
| [0.98, 1.00) | 147 | 0.998 | 1.000 | +0.59 |

## C. Information access and budgets — PASS

- **NA** λ-invariance of methods without design comparisons: no such method was run independently at two values of λ in this directory
- **PASS** per-run information access, counts and budgets: 0 violation(s) in 20 runs
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150: simulation and comparison counts equal across methods that should match
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150: simulation and comparison counts equal across methods that should match
- **PASS** initial designs identical across methods (and λ) for the same problem/dimension/seed: 20/20 (problem, seed) cells consistent

**Query counts per task and method (mean [min–max] over seeds)**

| task | method | runs | N_S | N_O | N_D |
| --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | 10 | 207.5 [201–221] | 5.9 [3–14] | 144.1 [136–147] |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | 10 | 500.2 [500–501] | 6.4 [2–17] | 143.6 [133–148] |

## D. Completeness, balance, mixtures — WARN

- **WARN** method ours_v2_beta1: its configuration differs between the tasks of this directory (fields ['n_init_sim']; one configuration per task) — rows of different tasks are not the same method setting
- **WARN** run options vary within the directory: {'n_init_sim': ['200', '500']}
- **PASS** 20/20 logs have the full checkpoint sequence
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150: 1 methods, identical seed set (10 seeds) for all
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150: 1 methods, identical seed set (10 seeds) for all
- **PASS** all 20 runs of the task list (lines for this directory) have a log
- **PASS** library versions: 1 distinct set(s)
- **PASS** one thread count (1) for all runs
- **PASS** one code version for all logs: 584c521550c7dbea (written over 9 min)

**Seeds present per task and method**

| task | method | n | seeds | missing vs union |
| --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |

## E. Model health — WARN

- **WARN** RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150: amplitude shrinkage at the final checkpoint for 1 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.35, slope_a = 0.35
- **WARN** RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150: amplitude shrinkage at the final checkpoint for 1 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.39, slope_a = 0.38
- **NA** hyperparameter bounds/priors are not logged: pile-up at the directory-wide extreme is used as a proxy for 'at bound'
- **NA** identical-queries-across-λ: only one λ per method in this directory
- **NA** fields absent from the logs that would make model-health checks direct: `hyperparameters` (kernel hyperparameters after every fit, with their bounds/priors); `fit_log` (per-fit convergence flag, iterations, gradient norm); `env` (OMP/MKL thread env, hostname, device)
- **INFO** identical-trajectory test across methods done for every method pair with common seeds
- **PASS** non-finite values: 0 log(s) affected

**Fit status (as logged)**

| method | runs | non-converged fits / run | per human comparison | fit exceptions | other events |
| --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 20 | 5.7 | 0.04 | 0 | – |

**Logged hyperparameters (checkpoint diagnostics); pile-up = share within 1 % of the directory-wide min / max**

| hyperparameter | method | n values | min | median | max | at min | at max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ls_a | ours_v2_beta1 | 10500 | 0.121 | 2.444 | 8.190 | 0 % | 0 % |
| rho | ours_v2_beta1 | 300 | 0.455 | 1.882 | 25.956 | 0 % | 0 % |
| s2 | ours_v2_beta1 | 300 | 2.194 | 13.953 | 388.806 | 0 % | 0 % |

**Logged model diagnostics at the final checkpoint (mean over seeds; computed by pmpbo, not re-derived)**

| task | method | slope Û | slope ĝĥ | slope â | corr â | corr Û | corr ĝĥ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | 0.35 | 0.51 | 0.35 | 0.76 | 0.72 | 0.86 |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | 0.39 | 0.89 | 0.38 | 0.68 | 0.65 | 0.85 |

**Recommendations: cube corners and frozen recommendations**

| task | method | runs | final rec on exact vertex | final-rec coords exactly 0/1 | x* coords on bound | compared designs on vertex | frozen over 2nd half | never changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | 10 | 0/10 | 66 % | 14/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | 10 | 0/10 | 46 % | 36/50 | 0 % | 0 % | 0 % |

## F. Determinism (reruns) — NA

- **NA** determinism not checked in this invocation (use --rerun K --code-dir DIR)

## G. Statistics (independent recomputation) — WARN

- **WARN** 2 different tasks in this directory share λ = 2 (RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150; RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150): a summary or figure keyed by (λ, method) would overwrite or pool runs of different tasks — check the project's summary with --diff-summary
- **NA** no project summary given (--diff-summary FILE): the audit's tables were not diffed against the project's
- **INFO** statistics written to reports/v2E/v2_E5_da1_NS10d_stats.csv (one row per task × method × checkpoint, and per method pair)
- **PASS** independent statistics computed per task for 2 task(s); nothing is pooled across tasks; paired differences use the seed intersection

**RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @50 | @100 | final @150 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0359 ± 0.0067 | 0.0269 ± 0.0052 | 0.0226 ± 0.0048 | 1.37 | 0.0215 |

**RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @50 | @100 | final @150 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0682 ± 0.0064 | 0.0603 ± 0.0076 | 0.0557 ± 0.0056 | 3.39 | 0.0504 |

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
