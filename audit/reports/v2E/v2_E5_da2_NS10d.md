# Audit report — /pscratch/sd/i/istewart/prefbo_runs/v2_E5_da2_NS10d

Generated 2026-11-30 15:26 by `audit/audit.py` (audit seed 20261130). Logs: 20 runs, 2 task(s). Code dir: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521` (snapshot bdad7f6e3f9c). Wall time 12 s.

## Verdict: **WARN**

| check | status | FAIL | CANNOT AUDIT | WARN | not checkable |
| --- | --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | WARN | 0 | 0 | 4 | 3 |
| B. Simulated human (calibration, orientation, dependence, query quality) | WARN | 0 | 0 | 2 | 0 |
| C. Information access and budgets | PASS | 0 | 0 | 0 | 1 |
| D. Completeness, balance, mixtures | WARN | 0 | 0 | 2 | 0 |
| E. Model health | WARN | 0 | 0 | 1 | 3 |
| F. Determinism (reruns) | NA | 0 | 0 | 0 | 1 |
| G. Statistics (independent recomputation) | WARN | 0 | 0 | 1 | 1 |
| H. Metamorphic tests on the code | NA | 0 | 0 | 0 | 1 |

## A. Ground truth (U, regret, optimum, reference levels) — WARN

- **WARN** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: boundary optimum — 14/20 coordinates of x* on a bound; best cube corner has regret 8.6 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: near-deterministic human — sd(U)/s = 10.0, range(U)/s = 59, random pairs answered against the true order 4.5 % of the time; latent variance 99 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: boundary optimum — 26/50 coordinates of x* on a bound; best cube corner has regret 8.6 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: near-deterministic human — sd(U)/s = 9.6, range(U)/s = 54, random pairs answered against the true order 4.8 % of the time; latent variance 91 must be representable by every preference model (check output-scale priors/bounds)
- **NA** the lift matrix is not in the logs (field to add: `lift_matrix`)
- **NA** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **INFO** recomputed: U at 300 recommendations (max |diff| 1.7e-16), 300 regrets (max 1.9e-16), 7020 simulation outputs (max 2.2e-16), 0 oracle values (max 0.0e+00)
- **PASS** RE37: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: logged c_a equals the audit's recomputation (0.7884736567)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 2.2e-16)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.1e-16)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: the code's lift matrix (4 x 20) satisfies its written definition (disjoint supports, variable j in group j, group sizes within one, rows sum to one, weight ratio ≤ 3)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = 0.00e+00)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: logged u_opt agrees with the audit's own optimum (audit − log = 2.78e-17 = 1.7e-15 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: reference levels written in the logs (`refs`: BOPE floor 0.06416, best corner 0.14202) agree with the audit's (0.06115, 0.14202) (lifted: floor is set-valued; logged 0.0642, audit's representative 0.0611)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: logged c_a equals the audit's recomputation (0.7884736567)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 2.2e-16)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.1e-16)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: the code's lift matrix (4 x 50) satisfies its written definition (disjoint supports, variable j in group j, group sizes within one, rows sum to one, weight ratio ≤ 3)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = -2.78e-17)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: logged u_opt agrees with the audit's own optimum (audit − log = 2.78e-17 = 1.7e-15 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: reference levels written in the logs (`refs`: BOPE floor 0.06118, best corner 0.14199) agree with the audit's (0.06118, 0.14205) (lifted: floor is set-valued; logged 0.0612, audit's representative 0.0612) (best corner is a search bound at this dimension: logged 0.142, audit 0.142; the log has the better vertex)

**Reference levels per task (regret in U units and in noise scales s; all from the audit's own optimum)**

| task | s | sd(U)/s | BT error, random pairs | x* coords on bound | BOPE floor | best corner | centre |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | 0.01644 | 10.0 | 4.5 % | 14/20 | 0.0611 (3.7 s) (set-valued argmax; group-constant representative) | 0.1420 (8.6 s) (upper bound) | 0.1616 (10 s) |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | 0.01644 | 9.6 | 4.8 % | 26/50 | 0.0612 (3.7 s) (set-valued argmax; group-constant representative) | 0.1420 (8.6 s) (upper bound) | 0.1616 (10 s) |

**Methods against the reference levels (design count N = N_S + 2 N_D; 'seeds below' = seeds whose final regret is below the level)**

| task | method | seeds | mean final regret | N | E[best of N random] | seeds below best corner | seeds below BOPE floor | levels NOT beaten in mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | 10 | 0.0253 | 478 | 0.0647 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | 10 | 0.0339 | 772 | 0.0763 | 10/10 | 9/10 | – |

## B. Simulated human (calibration, orientation, dependence, query quality) — WARN

- **WARN** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1 [O] 82 % (median |gap| 6.1 s)
- **WARN** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1 [O] 76 % (median |gap| 5.4 s)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: ours_v2_beta1 [D] n = 1380: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.33, agreement 0.719 vs expected 0.714, scale multiplier 0.95)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: ours_v2_beta1 [O] n = 120: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -0.39, agreement 0.925 vs expected 0.951, scale multiplier 0.76)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: ours_v2_beta1 [D] n = 1361: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.66, agreement 0.713 vs expected 0.717, scale multiplier 0.97)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: ours_v2_beta1 [O] n = 139: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.92, agreement 0.957 vs expected 0.943, scale multiplier 1.91)
- **PASS** all O-comparisons pooled (n = 259, 207 independent human draws (seed × comparison index) shared across runs): cluster-robust z = +0.44, p = 0.661 (naive z assuming independent runs: +0.44)
- **PASS** all D-comparisons pooled (n = 2741, 1448 independent human draws (seed × comparison index) shared across runs): cluster-robust z = +0.54, p = 0.587 (naive z assuming independent runs: +0.70)

**Simulated human: calibration, orientation, dependence (per task, method, query type)**

| task | method | type | n | observed P(first) | expected | z | agreement with true order (obs / exp) | fitted 1/s multiplier | dependence on a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | D | 1380 | 0.506 | 0.502 | +0.33 (z) | 0.719 / 0.714 | 0.95 (p=0.51) | weight of a: 0.98 (should be 1; LR p = 0.77; logL(U) − logL(g∘h only) = +361.9) |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | O | 120 | 0.550 | 0.557 | -0.39 (MC) | 0.925 / 0.951 | 0.76 (p=0.2) | weight of a: -0.03 (should be 0; LR p = 0.41; logL(g) − logL(g + a) = +168.8) |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | D | 1361 | 0.519 | 0.512 | +0.66 (z) | 0.713 / 0.717 | 0.97 (p=0.66) | weight of a: 0.92 (should be 1; LR p = 0.22; logL(U) − logL(g∘h only) = +287.9) |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | O | 139 | 0.583 | 0.567 | +0.92 (MC) | 0.957 / 0.943 | 1.91 (p=0.039) | weight of a: -0.01 (should be 0; LR p = 0.8; logL(g) − logL(g + a) = +200.5) |

**Query quality**

| task | method | type | n | foregone (|gap| > 3 s) | median |gap| / s | near-duplicate | repeated pair | comparison designs on a cube vertex |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | D | 1380 | 20 % | 0.6 | 0.0 % | 6 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | O | 120 | 82 % | 6.1 | 0.0 % | 2 % | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | D | 1361 | 20 % | 0.7 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | O | 139 | 76 % | 5.4 | 0.0 % | 1 % | – |

**Binned reliability, all O-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 80 | 0.003 | 0.000 | -0.53 |
| [0.02, 0.10) | 16 | 0.047 | 0.062 | +0.30 |
| [0.10, 0.30) | 7 | 0.182 | 0.143 | -0.27 |
| [0.30, 0.50) | 8 | 0.427 | 0.625 | +1.14 |
| [0.50, 0.70) | 12 | 0.629 | 0.667 | +0.27 |
| [0.70, 0.90) | 16 | 0.840 | 0.812 | -0.30 |
| [0.90, 0.98) | 17 | 0.953 | 0.941 | -0.24 |
| [0.98, 1.00) | 103 | 0.997 | 1.000 | +0.54 |

**Binned reliability, all D-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 207 | 0.003 | 0.005 | +0.37 |
| [0.02, 0.10) | 103 | 0.051 | 0.019 | -1.45 |
| [0.10, 0.30) | 261 | 0.215 | 0.211 | -0.16 |
| [0.30, 0.50) | 771 | 0.420 | 0.433 | +0.77 |
| [0.50, 0.70) | 794 | 0.579 | 0.596 | +0.97 |
| [0.70, 0.90) | 256 | 0.788 | 0.770 | -0.72 |
| [0.90, 0.98) | 106 | 0.949 | 0.943 | -0.25 |
| [0.98, 1.00) | 243 | 0.998 | 1.000 | +0.75 |

## C. Information access and budgets — PASS

- **NA** λ-invariance of methods without design comparisons: no such method was run independently at two values of λ in this directory
- **PASS** per-run information access, counts and budgets: 0 violation(s) in 20 runs
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: simulation and comparison counts equal across methods that should match
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: simulation and comparison counts equal across methods that should match
- **PASS** initial designs identical across methods (and λ) for the same problem/dimension/seed: 20/20 (problem, seed) cells consistent

**Query counts per task and method (mean [min–max] over seeds)**

| task | method | runs | N_S | N_O | N_D |
| --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | 10 | 201.8 [200–203] | 12.0 [3–20] | 138.0 [130–147] |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | 10 | 500.2 [500–501] | 13.9 [3–29] | 136.1 [121–147] |

## D. Completeness, balance, mixtures — WARN

- **WARN** method ours_v2_beta1: its configuration differs between the tasks of this directory (fields ['n_init_sim']; one configuration per task) — rows of different tasks are not the same method setting
- **WARN** run options vary within the directory: {'n_init_sim': ['200', '500']}
- **PASS** 20/20 logs have the full checkpoint sequence
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: 1 methods, identical seed set (10 seeds) for all
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: 1 methods, identical seed set (10 seeds) for all
- **PASS** all 20 runs of the task list (lines for this directory) have a log
- **PASS** library versions: 1 distinct set(s)
- **PASS** one thread count (1) for all runs
- **PASS** one code version for all logs: 584c521550c7dbea (written over 10 min)

**Seeds present per task and method**

| task | method | n | seeds | missing vs union |
| --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |

## E. Model health — WARN

- **WARN** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: amplitude shrinkage at the final checkpoint for 1 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.18, slope_a = 0.16
- **NA** hyperparameter bounds/priors are not logged: pile-up at the directory-wide extreme is used as a proxy for 'at bound'
- **NA** identical-queries-across-λ: only one λ per method in this directory
- **NA** fields absent from the logs that would make model-health checks direct: `hyperparameters` (kernel hyperparameters after every fit, with their bounds/priors); `fit_log` (per-fit convergence flag, iterations, gradient norm); `env` (OMP/MKL thread env, hostname, device)
- **INFO** identical-trajectory test across methods done for every method pair with common seeds
- **PASS** non-finite values: 0 log(s) affected

**Fit status (as logged)**

| method | runs | non-converged fits / run | per human comparison | fit exceptions | other events |
| --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 20 | 10.1 | 0.07 | 0 | – |

**Logged hyperparameters (checkpoint diagnostics); pile-up = share within 1 % of the directory-wide min / max**

| hyperparameter | method | n values | min | median | max | at min | at max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ls_a | ours_v2_beta1 | 10500 | 0.102 | 2.109 | 18.624 | 0 % | 0 % |
| rho | ours_v2_beta1 | 300 | 0.295 | 1.694 | 251.774 | 0 % | 0 % |
| s2 | ours_v2_beta1 | 300 | 1.956 | 15.118 | 800.846 | 0 % | 0 % |

**Logged model diagnostics at the final checkpoint (mean over seeds; computed by pmpbo, not re-derived)**

| task | method | slope Û | slope ĝĥ | slope â | corr â | corr Û | corr ĝĥ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | 0.79 | 0.65 | 0.78 | 0.75 | 0.78 | 0.93 |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | 0.18 | 0.60 | 0.16 | 0.57 | 0.60 | 0.87 |

**Recommendations: cube corners and frozen recommendations**

| task | method | runs | final rec on exact vertex | final-rec coords exactly 0/1 | x* coords on bound | compared designs on vertex | frozen over 2nd half | never changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | 10 | 0/10 | 56 % | 14/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | 10 | 0/10 | 43 % | 26/50 | 0 % | 0 % | 0 % |

## F. Determinism (reruns) — NA

- **NA** determinism not checked in this invocation (use --rerun K --code-dir DIR)

## G. Statistics (independent recomputation) — WARN

- **WARN** 2 different tasks in this directory share λ = 2 (RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150; RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150): a summary or figure keyed by (λ, method) would overwrite or pool runs of different tasks — check the project's summary with --diff-summary
- **NA** no project summary given (--diff-summary FILE): the audit's tables were not diffed against the project's
- **INFO** statistics written to reports/v2E/v2_E5_da2_NS10d_stats.csv (one row per task × method × checkpoint, and per method pair)
- **PASS** independent statistics computed per task for 2 task(s); nothing is pooled across tasks; paired differences use the seed intersection

**RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @50 | @100 | final @150 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0391 ± 0.0076 | 0.0258 ± 0.0054 | 0.0253 ± 0.0060 | 1.54 | 0.0169 |

**RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @50 | @100 | final @150 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0606 ± 0.0071 | 0.0398 ± 0.0058 | 0.0339 ± 0.0059 | 2.06 | 0.0314 |

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
