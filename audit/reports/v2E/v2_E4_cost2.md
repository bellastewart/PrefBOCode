# Audit report — /pscratch/sd/i/istewart/prefbo_runs/v2_E4_cost2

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
- **INFO** recomputed: U at 960 recommendations (max |diff| 1.1e-16), 960 regrets (max 1.4e-16), 1519 simulation outputs (max 0.0e+00), 0 oracle values (max 0.0e+00)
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
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0.0122 | 123 | 0.0167 | 20/20 | 20/20 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0.0110 | 137 | 0.0158 | 20/20 | 20/20 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0.0079 | 124 | 0.0209 | 20/20 | 20/20 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0.0044 | 142 | 0.0196 | 20/20 | 20/20 | – |

## B. Simulated human (calibration, orientation, dependence, query quality) — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1 [O] 70 % (median |gap| 6.7 s)
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1 [O] 73 % (median |gap| 7.6 s)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: ours_v2_beta1 [D] n = 1058: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.79, agreement 0.813 vs expected 0.798, scale multiplier 1.11)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: ours_v2_beta1 [O] n = 142: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.06, agreement 0.944 vs expected 0.945, scale multiplier 1.38)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: sim_design_composite_v2_beta1 [D] n = 1200: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -0.48, agreement 0.791 vs expected 0.798, scale multiplier 0.97)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: ours_v2_beta1 [D] n = 1042: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.60, agreement 0.798 vs expected 0.789, scale multiplier 0.99)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: ours_v2_beta1 [O] n = 158: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -0.63, agreement 0.924 vs expected 0.937, scale multiplier 1.04)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: sim_design_composite_v2_beta1 [D] n = 1200: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -0.43, agreement 0.820 vs expected 0.788, scale multiplier 1.19)
- **PASS** all O-comparisons pooled (n = 300, 209 independent human draws (seed × comparison index) shared across runs): cluster-robust z = -0.45, p = 0.652 (naive z assuming independent runs: -0.42)
- **PASS** all D-comparisons pooled (n = 4500, 1200 independent human draws (seed × comparison index) shared across runs): cluster-robust z = +0.13, p = 0.894 (naive z assuming independent runs: +0.21)

**Simulated human: calibration, orientation, dependence (per task, method, query type)**

| task | method | type | n | observed P(first) | expected | z | agreement with true order (obs / exp) | fitted 1/s multiplier | dependence on a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 1058 | 0.508 | 0.499 | +0.79 (z) | 0.813 / 0.798 | 1.11 (p=0.16) | weight of a: 1.03 (should be 1; LR p = 0.25; logL(U) − logL(g∘h only) = +1182.5) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 142 | 0.261 | 0.260 | +0.06 (MC) | 0.944 / 0.945 | 1.38 (p=0.19) | weight of a: -0.12 (should be 0; LR p = 0.21; logL(g) − logL(g + a) = +204.5) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 0.496 | 0.501 | -0.48 (z) | 0.791 / 0.798 | 0.97 (p=0.67) | weight of a: 0.95 (should be 1; LR p = 0.02; logL(U) − logL(g∘h only) = +1234.5) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 1042 | 0.526 | 0.519 | +0.60 (z) | 0.798 / 0.789 | 0.99 (p=0.92) | weight of a: 1.03 (should be 1; LR p = 0.55; logL(U) − logL(g∘h only) = +350.7) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 158 | 0.563 | 0.574 | -0.63 (MC) | 0.924 / 0.937 | 1.04 (p=0.87) | weight of a: -0.01 (should be 0; LR p = 0.9; logL(g) − logL(g + a) = +88.6) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 0.500 | 0.504 | -0.43 (z) | 0.820 / 0.788 | 1.19 (p=0.032) | weight of a: 1.02 (should be 1; LR p = 0.64; logL(U) − logL(g∘h only) = +384.7) |

**Query quality**

| task | method | type | n | foregone (|gap| > 3 s) | median |gap| / s | near-duplicate | repeated pair | comparison designs on a cube vertex |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 1058 | 32 % | 1.6 | 0.0 % | 1 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 142 | 70 % | 6.7 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 32 % | 1.7 | 0.0 % | 2 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 1042 | 32 % | 1.4 | 0.0 % | 2 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 158 | 73 % | 7.6 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 35 % | 1.4 | 0.0 % | 4 % | 0 % |

**Binned reliability, all O-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 116 | 0.002 | 0.000 | -0.44 |
| [0.02, 0.10) | 23 | 0.057 | 0.000 | -1.19 |
| [0.10, 0.30) | 25 | 0.165 | 0.160 | -0.07 |
| [0.30, 0.50) | 10 | 0.397 | 0.600 | +1.32 |
| [0.50, 0.70) | 10 | 0.593 | 0.300 | -1.90 |
| [0.70, 0.90) | 14 | 0.802 | 0.857 | +0.52 |
| [0.90, 0.98) | 23 | 0.952 | 0.957 | +0.10 |
| [0.98, 1.00) | 79 | 0.998 | 1.000 | +0.36 |

**Binned reliability, all D-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 570 | 0.004 | 0.002 | -0.73 |
| [0.02, 0.10) | 312 | 0.056 | 0.048 | -0.58 |
| [0.10, 0.30) | 520 | 0.204 | 0.190 | -0.76 |
| [0.30, 0.50) | 835 | 0.415 | 0.396 | -1.07 |
| [0.50, 0.70) | 820 | 0.588 | 0.633 | +2.65 |
| [0.70, 0.90) | 520 | 0.802 | 0.785 | -0.99 |
| [0.90, 0.98) | 300 | 0.947 | 0.953 | +0.50 |
| [0.98, 1.00) | 623 | 0.996 | 0.997 | +0.29 |

## C. Information access and budgets — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'ours_v2_beta1': '17.6', 'sim_design_composite_v2_beta1': '16.9'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'ours_v2_beta1': '19.8', 'sim_design_composite_v2_beta1': '21.7'}); a regret comparison at equal human budget is not at equal simulation budget
- **NA** λ-invariance of methods without design comparisons: no such method was run independently at two values of λ in this directory
- **PASS** per-run information access, counts and budgets: 0 violation(s) in 80 runs
- **PASS** initial designs identical across methods (and λ) for the same problem/dimension/seed: 40/40 (problem, seed) cells consistent

**Query counts per task and method (mean [min–max] over seeds)**

| task | method | runs | N_S | N_O | N_D |
| --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 17.6 [13–23] | 7.1 [4–12] | 52.9 [48–56] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 16.9 [12–40] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 19.8 [15–24] | 7.9 [5–11] | 52.1 [49–55] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 21.7 [15–40] | 0.0 [0–0] | 60.0 [60–60] |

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
  - ours_v2_beta1: slope_gh = 0.45; sim_design_composite_v2_beta1: slope_gh = 0.32, slope_a = 0.48
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: amplitude shrinkage at the final checkpoint for 2 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.38, slope_gh = 0.36, slope_a = 0.39; sim_design_composite_v2_beta1: slope_gh = 0.38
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
| ls_a | ours_v2_beta1 | 1920 | 0.063 | 0.524 | 3.480 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_beta1 | 1920 | 0.119 | 0.605 | 3.914 | 0 % | 0 % |
| rho | ours_v2_beta1 | 480 | 0.313 | 1.158 | 10.909 | 0 % | 0 % |
| rho | sim_design_composite_v2_beta1 | 480 | 0.321 | 1.285 | 20.642 | 0 % | 0 % |
| s2 | ours_v2_beta1 | 480 | 2.590 | 9.751 | 196.466 | 0 % | 0 % |
| s2 | sim_design_composite_v2_beta1 | 480 | 1.506 | 9.010 | 780.953 | 0 % | 0 % |

**Logged model diagnostics at the final checkpoint (mean over seeds; computed by pmpbo, not re-derived)**

| task | method | slope Û | slope ĝĥ | slope â | corr â | corr Û | corr ĝĥ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 0.87 | 0.45 | 0.63 | 0.64 | 0.78 | 0.83 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.95 | 0.32 | 0.48 | 0.43 | 0.74 | 0.63 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 0.38 | 0.36 | 0.39 | 0.64 | 0.81 | 0.88 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.51 | 0.38 | 0.61 | 0.78 | 0.85 | 0.85 |

**Recommendations: cube corners and frozen recommendations**

| task | method | runs | final rec on exact vertex | final-rec coords exactly 0/1 | x* coords on bound | compared designs on vertex | frozen over 2nd half | never changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0/20 | 1 % | 0/4 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0/20 | 1 % | 0/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0/20 | 19 % | 1/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0/20 | 22 % | 1/4 | 0 % | 0 % | 0 % |

## F. Determinism (reruns) — NA

- **NA** determinism not checked in this invocation (use --rerun K --code-dir DIR)

## G. Statistics (independent recomputation) — WARN

- **WARN** 2 different tasks in this directory share λ = 1 (RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60; RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60): a summary or figure keyed by (λ, method) would overwrite or pool runs of different tasks — check the project's summary with --diff-summary
- **NA** no project summary given (--diff-summary FILE): the audit's tables were not diffed against the project's
- **INFO** statistics written to reports/v2E/v2_E4_cost2_stats.csv (one row per task × method × checkpoint, and per method pair)
- **PASS** independent statistics computed per task for 2 task(s); nothing is pooled across tasks; paired differences use the seed intersection

**RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.02696**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0989 ± 0.0127 | 0.0267 ± 0.0067 | 0.0122 ± 0.0025 | 0.45 | 0.0092 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.1064 ± 0.0095 | 0.0239 ± 0.0049 | 0.0110 ± 0.0024 | 0.41 | 0.0092 |

**RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0012 ± 0.0037 | +0.04 | 8/20 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0468 ± 0.0049 | 0.0164 ± 0.0039 | 0.0079 ± 0.0025 | 0.48 | 0.0029 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0316 ± 0.0041 | 0.0077 ± 0.0025 | 0.0044 ± 0.0015 | 0.27 | 0.0032 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0035 ± 0.0032 | +0.21 | 9/20 |

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
