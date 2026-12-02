# Audit report — /pscratch/sd/i/istewart/prefbo_runs/v2_E2_dim_NS600

Generated 2026-11-30 15:25 by `audit/audit.py` (audit seed 20261130). Logs: 54 runs, 2 task(s). Code dir: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521` (snapshot bdad7f6e3f9c). Wall time 13 s.

## Verdict: **FAIL**

| check | status | FAIL | CANNOT AUDIT | WARN | not checkable |
| --- | --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | WARN | 0 | 0 | 4 | 3 |
| B. Simulated human (calibration, orientation, dependence, query quality) | WARN | 0 | 0 | 2 | 0 |
| C. Information access and budgets | WARN | 0 | 0 | 2 | 1 |
| D. Completeness, balance, mixtures | FAIL | 3 | 0 | 1 | 0 |
| E. Model health | WARN | 0 | 0 | 4 | 3 |
| F. Determinism (reruns) | NA | 0 | 0 | 0 | 1 |
| G. Statistics (independent recomputation) | WARN | 0 | 0 | 1 | 1 |
| H. Metamorphic tests on the code | NA | 0 | 0 | 0 | 1 |

## All FAIL findings

- **D** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: seed sets differ across methods — 1/3 method(s) miss seeds (common seeds: 7 of 10); unpaired means are over different seeds (survivorship); paired analyses must use the intersection — bope: missing [1, 4, 7]
- **D** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: seed sets differ across methods — 1/3 method(s) miss seeds (common seeds: 7 of 10); unpaired means are over different seeds (survivorship); paired analyses must use the intersection — bope: missing [4, 6, 7]
- **D** 6 of 60 runs of the task list E2_dim_NS.tasks (lines for this directory) have no log — incomplete cells: [problem=RE33 a=bump a_coords=0 1 2 3 lam=1 lift_d=20 n_init_sim=600] bope: seeds [1, 4, 7]; [problem=RE37 a=bump a_coords=0 1 2 3 lam=1 lift_d=20 n_init_sim=600] bope: seeds [4, 6, 7]

## A. Ground truth (U, regret, optimum, reference levels) — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: boundary optimum — 16/20 coordinates of x* on a bound; best cube corner has regret 5.9 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1587, centre 0.2224, BOPE floor 0.5245)
  - bope (0.5245, n = 7): centre, best of 630 random, best corner
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: boundary optimum — 11/20 coordinates of x* on a bound; best cube corner has regret 5.7 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0932, centre 0.1338, BOPE floor 0.1740)
  - bope (0.1821, n = 7): centre, best of 630 random, best corner
- **NA** the lift matrix is not in the logs (field to add: `lift_matrix`)
- **NA** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **INFO** recomputed: U at 648 recommendations (max |diff| 2.2e-16), 648 regrets (max 1.9e-16), 32820 simulation outputs (max 3.3e-16), 0 oracle values (max 0.0e+00)
- **PASS** RE33: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00)
- **PASS** RE37: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: logged noise_scale_s equals the audit's recomputation (0.02696442769)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: logged c_a equals the audit's recomputation (1.460621257)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: logged std_g equals the audit's recomputation (0.1003787061)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.1e-16)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: the code's lift matrix (4 x 20) satisfies its written definition (disjoint supports, variable j in group j, group sizes within one, rows sum to one, weight ratio ≤ 3)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = 0.00e+00)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: logged u_opt agrees with the audit's own optimum (audit − log = 5.55e-17 = 2.1e-15 s; best by audit optimiser (lbfgs))
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: reference levels written in the logs (`refs`: BOPE floor 0.52451, best corner 0.15875) agree with the audit's (0.52451, 0.15875) (lifted: floor is set-valued; logged 0.5245, audit's representative 0.5245)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: logged c_a equals the audit's recomputation (1.115025149)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 2.2e-16)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.1e-16)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: the code's lift matrix (4 x 20) satisfies its written definition (disjoint supports, variable j in group j, group sizes within one, rows sum to one, weight ratio ≤ 3)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = 0.00e+00)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: logged u_opt agrees with the audit's own optimum (audit − log = 2.78e-17 = 1.7e-15 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: reference levels written in the logs (`refs`: BOPE floor 0.17508, best corner 0.09284) agree with the audit's (0.17401, 0.09319) (lifted: floor is set-valued; logged 0.1751, audit's representative 0.1740) (best corner is a search bound at this dimension: logged 0.09284, audit 0.09319; the log has the better vertex)

**Reference levels per task (regret in U units and in noise scales s; all from the audit's own optimum)**

| task | s | sd(U)/s | BT error, random pairs | x* coords on bound | BOPE floor | best corner | centre |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | 0.02696 | 3.6 | 10.3 % | 16/20 | 0.5245 (19.5 s) (set-valued argmax; group-constant representative) | 0.1587 (5.9 s) (upper bound) | 0.2224 (8 s) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | 0.01644 | 5.5 | 7.1 % | 11/20 | 0.1740 (10.6 s) (set-valued argmax; group-constant representative) | 0.0932 (5.7 s) (upper bound) | 0.1338 (8 s) |

**Methods against the reference levels (design count N = N_S + 2 N_D; 'seeds below' = seeds whose final regret is below the level)**

| task | method | seeds | mean final regret | N | E[best of N random] | seeds below best corner | seeds below BOPE floor | levels NOT beaten in mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | 7 | 0.5245 | 630 | 0.1373 | 0/7 | 0/7 | centre, best of 630 random, best corner |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | 10 | 0.0994 | 703 | 0.1361 | 9/10 | 10/10 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0.1086 | 720 | 0.1358 | 9/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | 7 | 0.1821 | 630 | 0.0622 | 0/7 | 3/7 | centre, best of 630 random, best corner |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | 10 | 0.0307 | 697 | 0.0613 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0.0332 | 720 | 0.0610 | 10/10 | 10/10 | – |

## B. Simulated human (calibration, orientation, dependence, query quality) — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: for 2 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 86 % (median |gap| 20.0 s); ours_v2_beta1 [O] 87 % (median |gap| 7.4 s)
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: for 2 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 83 % (median |gap| 17.7 s); ours_v2_beta1 [O] 83 % (median |gap| 6.6 s)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: bope [O] n = 420: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -1.16, agreement 0.974 vs expected 0.975, scale multiplier 0.97)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: ours_v2_beta1 [D] n = 514: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -0.41, agreement 0.854 vs expected 0.868, scale multiplier 0.86)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: ours_v2_beta1 [O] n = 86: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.21, agreement 0.977 vs expected 0.964, scale multiplier 2.05)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: sim_design_composite_v2_beta1 [D] n = 600: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -0.69, agreement 0.862 vs expected 0.861, scale multiplier 1.00)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: bope [O] n = 420: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.28, agreement 0.952 vs expected 0.950, scale multiplier 1.02)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: ours_v2_beta1 [D] n = 485: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -0.95, agreement 0.868 vs expected 0.860, scale multiplier 1.14)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: ours_v2_beta1 [O] n = 115: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.36, agreement 0.965 vs expected 0.954, scale multiplier 1.34)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: sim_design_composite_v2_beta1 [D] n = 600: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -0.26, agreement 0.882 vs expected 0.851, scale multiplier 1.23)
- **PASS** all O-comparisons pooled (n = 1041, 515 independent human draws (seed × comparison index) shared across runs): cluster-robust z = -0.23, p = 0.819 (naive z assuming independent runs: -0.24)
- **PASS** all D-comparisons pooled (n = 2199, 600 independent human draws (seed × comparison index) shared across runs): cluster-robust z = -0.80, p = 0.425 (naive z assuming independent runs: -1.14)

**Simulated human: calibration, orientation, dependence (per task, method, query type)**

| task | method | type | n | observed P(first) | expected | z | agreement with true order (obs / exp) | fitted 1/s multiplier | dependence on a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | O | 420 | 0.486 | 0.494 | -1.16 (MC) | 0.974 / 0.975 | 0.97 (p=0.88) | weight of a: 0.01 (should be 0; LR p = 0.86; logL(g) − logL(g + a) = +152.5) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | D | 514 | 0.518 | 0.523 | -0.41 (z) | 0.854 / 0.868 | 0.86 (p=0.11) | weight of a: 0.99 (should be 1; LR p = 0.84; logL(U) − logL(g∘h only) = +407.5) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | O | 86 | 0.535 | 0.531 | +0.21 (MC) | 0.977 / 0.964 | 2.05 (p=0.24) | weight of a: -0.21 (should be 0; LR p = 0.27; logL(g) − logL(g + a) = +130.4) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 600 | 0.525 | 0.534 | -0.69 (z) | 0.862 / 0.861 | 1.00 (p=0.99) | weight of a: 1.03 (should be 1; LR p = 0.49; logL(U) − logL(g∘h only) = +505.9) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | O | 420 | 0.474 | 0.471 | +0.28 (MC) | 0.952 / 0.950 | 1.02 (p=0.94) | weight of a: 0.15 (should be 0; LR p = 0.018; logL(g) − logL(g + a) = +122.6) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | D | 485 | 0.520 | 0.533 | -0.95 (z) | 0.868 / 0.860 | 1.14 (p=0.24) | weight of a: 1.06 (should be 1; LR p = 0.46; logL(U) − logL(g∘h only) = +197.9) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | O | 115 | 0.548 | 0.542 | +0.36 (MC) | 0.965 / 0.954 | 1.34 (p=0.39) | weight of a: -0.07 (should be 0; LR p = 0.3; logL(g) − logL(g + a) = +60.1) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 600 | 0.510 | 0.513 | -0.26 (z) | 0.882 / 0.851 | 1.23 (p=0.042) | weight of a: 1.14 (should be 1; LR p = 0.023; logL(U) − logL(g∘h only) = +334.8) |

**Query quality**

| task | method | type | n | foregone (|gap| > 3 s) | median |gap| / s | near-duplicate | repeated pair | comparison designs on a cube vertex |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | O | 420 | 86 % | 20.0 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | D | 514 | 46 % | 2.7 | 0.0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | O | 86 | 87 % | 7.4 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 600 | 45 % | 2.6 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | O | 420 | 83 % | 17.7 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | D | 485 | 43 % | 2.4 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | O | 115 | 83 % | 6.6 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 600 | 45 % | 2.5 | 0.0 % | 0 % | 0 % |

**Binned reliability, all O-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 432 | 0.001 | 0.002 | +1.21 |
| [0.02, 0.10) | 29 | 0.049 | 0.000 | -1.23 |
| [0.10, 0.30) | 39 | 0.175 | 0.154 | -0.35 |
| [0.30, 0.50) | 30 | 0.414 | 0.400 | -0.15 |
| [0.50, 0.70) | 23 | 0.594 | 0.565 | -0.28 |
| [0.70, 0.90) | 39 | 0.817 | 0.846 | +0.48 |
| [0.90, 0.98) | 41 | 0.953 | 0.951 | -0.06 |
| [0.98, 1.00) | 408 | 0.999 | 1.000 | +0.56 |

**Binned reliability, all D-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 342 | 0.004 | 0.006 | +0.51 |
| [0.02, 0.10) | 208 | 0.054 | 0.043 | -0.72 |
| [0.10, 0.30) | 274 | 0.195 | 0.175 | -0.84 |
| [0.30, 0.50) | 213 | 0.398 | 0.357 | -1.25 |
| [0.50, 0.70) | 229 | 0.601 | 0.642 | +1.28 |
| [0.70, 0.90) | 284 | 0.808 | 0.768 | -1.76 |
| [0.90, 0.98) | 192 | 0.947 | 0.948 | +0.03 |
| [0.98, 1.00) | 457 | 0.997 | 1.000 | +1.23 |

## C. Information access and budgets — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'bope': '630.0', 'ours_v2_beta1': '600.0', 'sim_design_composite_v2_beta1': '600.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'bope': '630.0', 'ours_v2_beta1': '600.0', 'sim_design_composite_v2_beta1': '600.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **NA** λ-invariance of methods without design comparisons: no such method was run independently at two values of λ in this directory
- **PASS** per-run information access, counts and budgets: 0 violation(s) in 54 runs
- **PASS** initial designs identical across methods (and λ) for the same problem/dimension/seed: 20/20 (problem, seed) cells consistent

**Query counts per task and method (mean [min–max] over seeds)**

| task | method | runs | N_S | N_O | N_D |
| --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | 7 | 630.0 [630–630] | 60.0 [60–60] | 0.0 [0–0] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | 10 | 600.0 [600–600] | 8.6 [1–23] | 51.4 [37–59] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 600.0 [600–600] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | 7 | 630.0 [630–630] | 60.0 [60–60] | 0.0 [0–0] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | 10 | 600.0 [600–600] | 11.5 [5–22] | 48.5 [38–55] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 600.0 [600–600] | 0.0 [0–0] | 60.0 [60–60] |

## D. Completeness, balance, mixtures — FAIL

- **FAIL** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: seed sets differ across methods — 1/3 method(s) miss seeds (common seeds: 7 of 10); unpaired means are over different seeds (survivorship); paired analyses must use the intersection
  - bope: missing [1, 4, 7]
- **FAIL** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: seed sets differ across methods — 1/3 method(s) miss seeds (common seeds: 7 of 10); unpaired means are over different seeds (survivorship); paired analyses must use the intersection
  - bope: missing [4, 6, 7]
- **FAIL** 6 of 60 runs of the task list E2_dim_NS.tasks (lines for this directory) have no log — incomplete cells: [problem=RE33 a=bump a_coords=0 1 2 3 lam=1 lift_d=20 n_init_sim=600] bope: seeds [1, 4, 7]; [problem=RE37 a=bump a_coords=0 1 2 3 lam=1 lift_d=20 n_init_sim=600] bope: seeds [4, 6, 7]
- **WARN** mixed engines in one directory: {'pilot': ['bope'], 'v2': ['ours_v2_beta1', 'sim_design_composite_v2_beta1']}
- **PASS** 54/54 logs have the full checkpoint sequence
- **PASS** library versions: 1 distinct set(s)
- **PASS** one thread count (1) for all runs
- **PASS** one code version for all logs: 584c521550c7dbea (written over 63 min)

**Seeds present per task and method**

| task | method | n | seeds | missing vs union |
| --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | 7 | 0,2,3,5,6,8,9 | 1,4,7 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | 7 | 0,1,2,3,5,8,9 | 4,6,7 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |

## E. Model health — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: amplitude shrinkage at the final checkpoint for 3 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.45; ours_v2_beta1: slope_U = 0.35, slope_gh = 0.38, slope_a = 0.33; sim_design_composite_v2_beta1: slope_U = 0.36, slope_gh = 0.27, slope_a = 0.33
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: amplitude shrinkage at the final checkpoint for 2 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.24, slope_gh = 0.45, slope_a = 0.18; sim_design_composite_v2_beta1: slope_U = 0.27, slope_gh = 0.36, slope_a = 0.23
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: bope — final recommendation is an exact cube vertex in 7/7 runs (true optimum is not a vertex: 16/20 coordinates on a bound); its regret is then the regret of a corner (best corner: 0.1587), not evidence of learning
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: bope — recommendation never changes over the whole run in 14 % of runs
- **NA** hyperparameter bounds/priors are not logged: pile-up at the directory-wide extreme is used as a proxy for 'at bound'
- **NA** identical-queries-across-λ: only one λ per method in this directory
- **NA** fields absent from the logs that would make model-health checks direct: `hyperparameters` (kernel hyperparameters after every fit, with their bounds/priors); `fit_log` (per-fit convergence flag, iterations, gradient norm); `env` (OMP/MKL thread env, hostname, device)
- **INFO** identical-trajectory test across methods done for every method pair with common seeds
- **PASS** non-finite values: 0 log(s) affected

**Fit status (as logged)**

| method | runs | non-converged fits / run | per human comparison | fit exceptions | other events |
| --- | --- | --- | --- | --- | --- |
| bope | 14 | 0.0 | 0.00 | 0 | – |
| ours_v2_beta1 | 20 | 0.0 | 0.00 | 0 | – |
| sim_design_composite_v2_beta1 | 20 | 0.0 | 0.00 | 0 | – |

**Logged hyperparameters (checkpoint diagnostics); pile-up = share within 1 % of the directory-wide min / max**

| hyperparameter | method | n values | min | median | max | at min | at max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ls_a | ours_v2_beta1 | 4800 | 0.186 | 1.324 | 3.367 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_beta1 | 4800 | 0.141 | 1.474 | 3.562 | 0 % | 0 % |
| rho | ours_v2_beta1 | 240 | 0.307 | 1.010 | 2.725 | 0 % | 0 % |
| rho | sim_design_composite_v2_beta1 | 240 | 0.280 | 1.406 | 3.608 | 0 % | 0 % |
| s2 | ours_v2_beta1 | 240 | 1.818 | 7.719 | 20.360 | 0 % | 0 % |
| s2 | sim_design_composite_v2_beta1 | 240 | 1.081 | 5.391 | 19.436 | 0 % | 0 % |

**Logged model diagnostics at the final checkpoint (mean over seeds; computed by pmpbo, not re-derived)**

| task | method | slope Û | slope ĝĥ | slope â | corr â | corr Û | corr ĝĥ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | – | 0.45 | – | – | 0.11 | 0.94 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | 0.35 | 0.38 | 0.33 | 0.72 | 0.72 | 0.92 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.36 | 0.27 | 0.33 | 0.68 | 0.69 | 0.86 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | – | 0.57 | – | – | 0.46 | 0.80 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | 0.24 | 0.45 | 0.18 | 0.59 | 0.69 | 0.92 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.27 | 0.36 | 0.23 | 0.65 | 0.72 | 0.72 |

**Recommendations: cube corners and frozen recommendations**

| task | method | runs | final rec on exact vertex | final-rec coords exactly 0/1 | x* coords on bound | compared designs on vertex | frozen over 2nd half | never changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | 7 | 7/7 | 100 % | 16/20 | – | 100 % | 14 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | 10 | 0/10 | 30 % | 16/20 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0/10 | 34 % | 16/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | 7 | 0/7 | 56 % | 11/20 | – | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | 10 | 0/10 | 28 % | 11/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0/10 | 19 % | 11/20 | 0 % | 0 % | 0 % |

## F. Determinism (reruns) — NA

- **NA** determinism not checked in this invocation (use --rerun K --code-dir DIR)

## G. Statistics (independent recomputation) — WARN

- **WARN** 2 different tasks in this directory share λ = 1 (RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60; RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60): a summary or figure keyed by (λ, method) would overwrite or pool runs of different tasks — check the project's summary with --diff-summary
- **NA** no project summary given (--diff-summary FILE): the audit's tables were not diffed against the project's
- **INFO** statistics written to reports/v2E/v2_E2_dim_NS600_stats.csv (one row per task × method × checkpoint, and per method pair)
- **PASS** independent statistics computed per task for 2 task(s); nothing is pooled across tasks; paired differences use the seed intersection

**RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.02696**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 7 | 0,2,3,5,6,8,9 | 0.5245 ± 0.0000 | 0.5245 ± 0.0000 | 0.5245 ± 0.0000 | 19.45 | 0.5245 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1986 ± 0.0251 | 0.1472 ± 0.0155 | 0.0994 ± 0.0145 | 3.69 | 0.0877 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1775 ± 0.0124 | 0.1474 ± 0.0099 | 0.1086 ± 0.0138 | 4.03 | 0.1149 |

**RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 7 of 10 | +0.4424 ± 0.0094 | +16.41 | 0/7 |
| bope − sim_design_composite_v2_beta1 | 7 of 10 | +0.4188 ± 0.0194 | +15.53 | 0/7 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0092 ± 0.0216 | -0.34 | 5/10 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 7 | 0,1,2,3,5,8,9 | 0.1834 ± 0.0123 | 0.1828 ± 0.0067 | 0.1821 ± 0.0088 | 11.07 | 0.1754 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0560 ± 0.0060 | 0.0501 ± 0.0054 | 0.0307 ± 0.0059 | 1.86 | 0.0227 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0746 ± 0.0061 | 0.0494 ± 0.0053 | 0.0332 ± 0.0038 | 2.02 | 0.0373 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 7 of 10 | +0.1515 ± 0.0140 | +9.21 | 0/7 |
| bope − sim_design_composite_v2_beta1 | 7 of 10 | +0.1498 ± 0.0116 | +9.11 | 0/7 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0026 ± 0.0074 | -0.16 | 6/10 |

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
