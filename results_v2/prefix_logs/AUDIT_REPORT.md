# Audit report — ../results_v2/prefix_logs

Generated 2026-11-30 13:15 by `audit/audit.py` (audit seed 20261130). Logs: 5 runs, 1 task(s). Code dir: `../code_v2`. Wall time 8 s.

## Verdict: **FAIL**

| check | status | FAIL | WARN | not checkable |
| --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | WARN | 0 | 2 | 1 |
| B. Simulated human (calibration, orientation, dependence, query quality) | WARN | 0 | 2 | 0 |
| C. Information access and budgets | PASS | 0 | 0 | 1 |
| D. Completeness, balance, mixtures | PASS | 0 | 0 | 2 |
| E. Model health | FAIL | 1 | 1 | 3 |
| F. Determinism (reruns) | NA | 0 | 0 | 1 |
| G. Statistics (independent recomputation) | PASS | 0 | 0 | 1 |
| H. Metamorphic tests on the code | NA | 0 | 0 | 1 |

## All FAIL findings

- **E** pbo_eubo: 37 hyperparameter fits per run end 'not converged' (0.61 per human comparison) — the model fits are not at an optimum; typical of a hyperparameter pinned at a bound/prior cliff

## A. Ground truth (U, regret, optimum, reference levels) — WARN

- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.3/b60: boundary optimum — 3/4 coordinates of x* on a bound; best cube corner has regret 1.5 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.3/b60: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0249, centre 0.3264, BOPE floor 0.0948)
  - pbo_eubo (0.0359, n = 5): best corner
- **NA** normalisation ranges (lo, hi), the lift matrix and the cached x_opt are not in the logs; ranges were read from the config file given to the audit
- **INFO** recomputed: U at 60 recommendations (max |diff| 2.2e-16), 60 regrets (max 1.1e-16), 0 simulation outputs (max 0.0e+00), 0 oracle values (max 0.0e+00)
- **PASS** RE37: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00)
- **PASS** RE37/chebyshev/held_back/lam=1/native/err=0.3/b60: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/held_back/lam=1/native/err=0.3/b60: logged c_a equals the audit's recomputation (0.3412275861)
- **PASS** RE37/chebyshev/held_back/lam=1/native/err=0.3/b60: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/held_back/lam=1/native/err=0.3/b60: cached u_opt is attained at the cached x_opt under the audit's U (diff 1.11e-16)
- **PASS** RE37/chebyshev/held_back/lam=1/native/err=0.3/b60: logged u_opt agrees with the audit's own optimum (audit − log = 1.67e-16 = 1.0e-14 s; best by audit optimiser (lbfgs))

**Reference levels per task (regret in U units and in noise scales s; all from the audit's own optimum)**

| task | s | sd(U)/s | BT error, random pairs | x* coords on bound | BOPE floor | best corner | centre |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | 0.01644 | 6.4 | 6.0 % | 3/4 | 0.0948 (5.8 s) | 0.0249 (1.5 s) | 0.3264 (20 s) |

**Methods against the reference levels (design count N = N_S + 2 N_D; 'seeds below' = seeds whose final regret is below the level)**

| task | method | seeds | mean final regret | N | E[best of N random] | seeds below best corner | seeds below BOPE floor | levels NOT beaten in mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_eubo | 5 | 0.0359 | 120 | 0.0917 | 2/5 | 4/5 | best corner |

## B. Simulated human (calibration, orientation, dependence, query quality) — WARN

- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.3/b60: pbo_eubo [D] 37 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.3/b60: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - pbo_eubo [D] 92 % (median |gap| 23.5 s)
- **PASS** RE37/chebyshev/held_back/lam=1/native/err=0.3/b60: pbo_eubo [D] n = 300: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -0.24, agreement 0.987 vs expected 0.978, scale multiplier 1.44)
- **PASS** all D-comparisons pooled (n = 300): z = -0.24, p = 0.812

**Simulated human: calibration, orientation, dependence (per task, method, query type)**

| task | method | type | n | observed P(first) | expected | z | agreement with true order (obs / exp) | fitted 1/s multiplier | dependence on a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_eubo | D | 300 | 0.520 | 0.522 | -0.24 (MC) | 0.987 / 0.978 | 1.44 (p=0.38) | weight of a: 0.97 (should be 1; LR p = 0.69; logL(U) − logL(g∘h only) = +438.0) |

**Query quality**

| task | method | type | n | foregone (|gap| > 3 s) | median |gap| / s | near-duplicate | repeated pair | comparison designs on a cube vertex |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_eubo | D | 300 | 92 % | 23.5 | 0.0 % | 37 % | 58 % |

**Binned reliability, all D-comparisons in the directory**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 132 | 0.000 | 0.000 | -0.17 |
| [0.02, 0.10) | 2 | 0.079 | 0.000 | -0.42 |
| [0.10, 0.30) | 4 | 0.217 | 0.000 | -1.07 |
| [0.30, 0.50) | 6 | 0.413 | 0.333 | -0.40 |
| [0.50, 0.70) | 6 | 0.619 | 0.833 | +1.09 |
| [0.70, 0.90) | 5 | 0.878 | 0.800 | -0.53 |
| [0.90, 0.98) | 1 | 0.901 | 1.000 | +0.33 |
| [0.98, 1.00) | 144 | 1.000 | 1.000 | +0.18 |

## C. Information access and budgets — PASS

- **NA** λ-invariance of methods without design comparisons: no such method was run at two values of λ in this directory
- **PASS** per-run information access, counts and budgets: 0 violation(s) in 5 runs
- **PASS** initial designs identical across methods (and λ) for the same problem/dimension/seed: 0/0 (problem, seed) cells consistent

**Query counts per task and method (mean [min–max] over seeds)**

| task | method | runs | N_S | N_O | N_D |
| --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_eubo | 5 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |

## D. Completeness, balance, mixtures — PASS

- **NA** no task list given (--tasks): cells or whole methods/problems that never produced a log cannot be detected, only imbalance among what is present
- **NA** code version (commit/hash of pmpbo) is not in the logs: mixed code versions can only be inferred from schema/engine/config differences. Log files were written over 1 min
- **PASS** 5/5 logs have the full checkpoint sequence
- **PASS** RE37/chebyshev/held_back/lam=1/native/err=0.3/b60: 1 methods, identical seed set (5 seeds) for all
- **PASS** library versions: 1 distinct set(s)
- **PASS** one thread count (1) for all runs

**Seeds present per task and method**

| task | method | n | seeds | missing vs union |
| --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_eubo | 5 | 0,1,2,3,4 | – |

## E. Model health — FAIL

- **FAIL** pbo_eubo: 37 hyperparameter fits per run end 'not converged' (0.61 per human comparison) — the model fits are not at an optimum; typical of a hyperparameter pinned at a bound/prior cliff
- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.3/b60: pbo_eubo — final recommendation is an exact cube vertex in 2/5 runs (true optimum is not a vertex: 3/4 coordinates on a bound); its regret is then the regret of a corner (best corner: 0.0249), not evidence of learning
- **NA** kernel hyperparameters (output scales, lengthscales, rho) are NOT logged in this directory: 'hyperparameter at bound' cannot be checked directly; only its symptoms (non-converged fits, amplitude slopes, λ-identical query sequences) are checked
- **NA** identical-queries-across-λ: only one λ per method in this directory
- **NA** fields absent from the logs that would make model-health checks direct: `code_version` (commit / content hash of pmpbo); `outcome_ranges` (normalisation ranges lo/hi used by the run); `x_opt` (the cached optimiser, not only u_opt); `hyperparameters` (kernel hyperparameters after every fit, with their bounds/priors); `fit_log` (per-fit convergence flag, iterations, gradient norm); `env` (OMP/MKL thread env, hostname, device)
- **INFO** identical-trajectory test across methods done for every method pair with common seeds
- **PASS** non-finite values: 0 log(s) affected

**Fit status (as logged)**

| method | runs | non-converged fits / run | per human comparison | fit exceptions | other events |
| --- | --- | --- | --- | --- | --- |
| pbo_eubo | 5 | 36.6 | 0.61 | 0 | – |

**Logged model diagnostics at the final checkpoint (mean over seeds; computed by pmpbo, not re-derived)**

| task | method | slope Û | slope ĝĥ | slope â | corr â | corr Û | corr ĝĥ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_eubo | – | – | – | – | 0.64 | – |

**Recommendations: cube corners and frozen recommendations**

| task | method | runs | final rec on exact vertex | final-rec coords exactly 0/1 | x* coords on bound | compared designs on vertex | frozen over 2nd half | never changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_eubo | 5 | 2/5 | 85 % | 3/4 | 58 % | 40 % | 0 % |

## F. Determinism (reruns) — NA

- **NA** determinism not checked in this invocation (use --rerun K --code-dir DIR)

## G. Statistics (independent recomputation) — PASS

- **NA** no project summary given (--diff-summary FILE): the audit's tables were not diffed against the project's
- **INFO** statistics written to ../results_v2/prefix_logs/AUDIT_REPORT_stats.csv (one row per task × method × checkpoint, and per method pair)
- **PASS** independent statistics computed per task for 1 task(s); nothing is pooled across tasks; paired differences use the seed intersection

**RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| pbo_eubo | 5 | 0,1,2,3,4 | 0.0383 ± 0.0238 | 0.0360 ± 0.0240 | 0.0359 ± 0.0238 | 2.18 | 0.0249 |

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
