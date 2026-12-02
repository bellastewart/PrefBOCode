# Audit report — ../results_v2/lifted

Generated 2026-11-30 13:24 by `audit/audit.py` (audit seed 20261130). Logs: 64 runs, 3 task(s). Code dir: `../code_v2`. Wall time 11 s.

## Verdict: **FAIL**

| check | status | FAIL | WARN | not checkable |
| --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | WARN | 0 | 6 | 1 |
| B. Simulated human (calibration, orientation, dependence, query quality) | WARN | 0 | 3 | 0 |
| C. Information access and budgets | WARN | 0 | 3 | 1 |
| D. Completeness, balance, mixtures | FAIL | 4 | 1 | 2 |
| E. Model health | WARN | 0 | 3 | 3 |
| F. Determinism (reruns) | NA | 0 | 0 | 1 |
| G. Statistics (independent recomputation) | WARN | 0 | 1 | 0 |
| H. Metamorphic tests on the code | NA | 0 | 0 | 1 |

## All FAIL findings

- **D** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60: seed sets differ across methods — 1/5 method(s) miss seeds (common seeds: 3 of 5); unpaired means are over different seeds (survivorship); paired analyses must use the intersection — bope: missing [3, 4]
- **D** RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60: seed sets differ across methods — 2/6 method(s) miss seeds (common seeds: 3 of 5); unpaired means are over different seeds (survivorship); paired analyses must use the intersection — bope: missing [3, 4]; ours_v2: missing [3, 4]
- **D** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60: method(s) run on other tasks of this directory but absent here: ['ours_v2']
- **D** RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60: method(s) run on other tasks of this directory but absent here: ['ours_v2']

## A. Ground truth (U, regret, optimum, reference levels) — WARN

- **WARN** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60: boundary optimum — 8/10 coordinates of x* on a bound; best cube corner has regret 0.3 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60: 5 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0055, centre 0.4129, BOPE floor 0.1813)
  - bope (0.1785, n = 3): best corner; ours_v2_beta1 (0.0177, n = 5): best corner; pbo_eubo (0.0426, n = 5): best corner; pbo_v2_beta1 (0.0084, n = 5): best corner; sim_design_composite_v2_beta1 (0.0201, n = 5): best corner
- **WARN** RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60: boundary optimum — 12/20 coordinates of x* on a bound; best cube corner has regret 0.1 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60: 6 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0010, centre 0.4504, BOPE floor 0.2188)
  - bope (0.2337, n = 3): best corner, best of 72 random; ours_v2 (0.1897, n = 3): best corner; ours_v2_beta1 (0.0565, n = 5): best corner; pbo_eubo (0.0408, n = 5): best corner; pbo_v2_beta1 (0.0452, n = 5): best corner; sim_design_composite_v2_beta1 (0.0425, n = 5): best corner
- **WARN** RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60: boundary optimum — 33/50 coordinates of x* on a bound; best cube corner has regret 0.0 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60: 5 method(s) do not beat a trivial reference level in mean final regret (best corner 6.0e-05, centre 0.4663, BOPE floor 0.2348)
  - bope (0.2262, n = 3): best corner, best of 132 random; ours_v2_beta1 (0.1201, n = 3): best corner; pbo_eubo (0.1257, n = 3): best corner; pbo_v2_beta1 (0.1169, n = 3): best corner; sim_design_composite_v2_beta1 (0.0961, n = 3): best corner
- **NA** normalisation ranges (lo, hi), the lift matrix and the cached x_opt are not in the logs; ranges were read from the config file given to the audit
- **INFO** recomputed: U at 768 recommendations (max |diff| 3.3e-16), 768 regrets (max 2.8e-16), 2212 simulation outputs (max 3.3e-16), 0 oracle values (max 0.0e+00)
- **PASS** RE37: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00)
- **PASS** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60: logged c_a equals the audit's recomputation (0.3412275861)
- **PASS** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60: cached u_opt is attained at the cached x_opt under the audit's U (diff 1.11e-16)
- **PASS** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60: logged u_opt agrees with the audit's own optimum (audit − log = 1.67e-16 = 1.0e-14 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60: logged c_a equals the audit's recomputation (0.3412275861)
- **PASS** RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60: cached u_opt is attained at the cached x_opt under the audit's U (diff 2.22e-16)
- **PASS** RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60: logged u_opt agrees with the audit's own optimum (audit − log = 2.22e-16 = 1.4e-14 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60: logged c_a equals the audit's recomputation (0.3412275861)
- **PASS** RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60: cached u_opt is attained at the cached x_opt under the audit's U (diff 1.11e-16)
- **PASS** RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60: logged u_opt agrees with the audit's own optimum (audit − log = 1.67e-16 = 1.0e-14 s; best by audit optimiser (lbfgs))

**Reference levels per task (regret in U units and in noise scales s; all from the audit's own optimum)**

| task | s | sd(U)/s | BT error, random pairs | x* coords on bound | BOPE floor | best corner | centre |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 | 0.01644 | 5.3 | 7.3 % | 8/10 | 0.1813 (11.0 s) (set-valued argmax; group-constant representative) | 0.0055 (0.3 s) | 0.4129 (25 s) |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | 0.01644 | 5.0 | 7.7 % | 12/20 | 0.2188 (13.3 s) (set-valued argmax; group-constant representative) | 0.0010 (0.1 s) (upper bound) | 0.4504 (27 s) |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 | 0.01644 | 4.8 | 8.2 % | 33/50 | 0.2348 (14.3 s) (set-valued argmax; group-constant representative) | 6.0e-05 (0.0 s) (upper bound) | 0.4663 (28 s) |

**Methods against the reference levels (design count N = N_S + 2 N_D; 'seeds below' = seeds whose final regret is below the level)**

| task | method | seeds | mean final regret | N | E[best of N random] | seeds below best corner | seeds below BOPE floor | levels NOT beaten in mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 | bope | 3 | 0.1785 | 52 | 0.2049 | 0/3 | 1/3 | best corner |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | 5 | 0.0177 | 141 | 0.1731 | 0/5 | 5/5 | best corner |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 | pbo_eubo | 5 | 0.0426 | 120 | 0.1779 | 0/5 | 5/5 | best corner |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 | pbo_v2_beta1 | 5 | 0.0084 | 120 | 0.1779 | 1/5 | 5/5 | best corner |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | 5 | 0.0201 | 147 | 0.1719 | 0/5 | 5/5 | best corner |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | bope | 3 | 0.2337 | 72 | 0.2293 | 0/3 | 1/3 | best corner, best of 72 random |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | ours_v2 | 3 | 0.1897 | 137 | 0.2102 | 0/3 | 3/3 | best corner |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | 5 | 0.0565 | 150 | 0.2077 | 0/5 | 5/5 | best corner |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | pbo_eubo | 5 | 0.0408 | 120 | 0.2140 | 0/5 | 5/5 | best corner |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | pbo_v2_beta1 | 5 | 0.0452 | 120 | 0.2140 | 0/5 | 5/5 | best corner |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | 5 | 0.0425 | 163 | 0.2054 | 0/5 | 5/5 | best corner |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 | bope | 3 | 0.2262 | 132 | 0.2244 | 0/3 | 1/3 | best corner, best of 132 random |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | 3 | 0.1201 | 201 | 0.2132 | 0/3 | 3/3 | best corner |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 | pbo_eubo | 3 | 0.1257 | 120 | 0.2271 | 0/3 | 3/3 | best corner |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 | pbo_v2_beta1 | 3 | 0.1169 | 120 | 0.2271 | 0/3 | 3/3 | best corner |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1 | 3 | 0.0961 | 222 | 0.2106 | 0/3 | 3/3 | best corner |

## B. Simulated human (calibration, orientation, dependence, query quality) — WARN

- **WARN** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60: for 4 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 86 % (median |gap| 16.0 s); ours_v2_beta1 [O] 88 % (median |gap| 6.5 s); pbo_eubo [D] 59 % (median |gap| 4.5 s); sim_design_composite_v2_beta1 [D] 52 % (median |gap| 3.3 s)
- **WARN** RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60: for 8 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 75 % (median |gap| 10.4 s); ours_v2 [D] 90 % (median |gap| 10.9 s); ours_v2 [O] 74 % (median |gap| 5.7 s); ours_v2_beta1 [D] 57 % (median |gap| 3.6 s); ours_v2_beta1 [O] 66 % (median |gap| 4.2 s); pbo_eubo [D] 62 % (median |gap| 4.9 s); pbo_v2_beta1 [D] 59 % (median |gap| 3.7 s); sim_design_composite_v2_beta1 [D] 57 % (median |gap| 3.4 s)
- **WARN** RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60: for 5 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 66 % (median |gap| 11.8 s); ours_v2_beta1 [D] 61 % (median |gap| 4.8 s); ours_v2_beta1 [O] 59 % (median |gap| 3.3 s); pbo_v2_beta1 [D] 59 % (median |gap| 3.7 s); sim_design_composite_v2_beta1 [D] 64 % (median |gap| 4.3 s)
- PASS × 22 (e.g. RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60: bope [O] n = 180: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -0.02, agreement 0.972 vs expected 0.967, scale multiplier 1.11))
- **PASS** all O-comparisons pooled (n = 661): z = -1.30, p = 0.192
- **PASS** all D-comparisons pooled (n = 3179): z = +0.67, p = 0.501

**Simulated human: calibration, orientation, dependence (per task, method, query type)**

| task | method | type | n | observed P(first) | expected | z | agreement with true order (obs / exp) | fitted 1/s multiplier | dependence on a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 | bope | O | 180 | 0.506 | 0.506 | -0.02 (MC) | 0.972 / 0.967 | 1.11 (p=0.76) | weight of a: -0.01 (should be 0; LR p = 0.82; logL(g) − logL(g + a) = +72.7) |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | D | 284 | 0.521 | 0.515 | +0.32 (z) | 0.894 / 0.859 | 1.09 (p=0.55) | weight of a: 0.96 (should be 1; LR p = 0.46; logL(U) − logL(g∘h only) = +262.9) |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | O | 16 | 0.375 | 0.368 | +0.16 (MC) | 1.000 / 0.967 | 20.00 (p=0.28) | weight of a: 0.28 (should be 0; LR p = 0.34; logL(g) − logL(g + a) = +12.6) |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 | pbo_eubo | D | 300 | 0.500 | 0.510 | -0.63 (MC) | 0.873 / 0.895 | 0.81 (p=0.15) | weight of a: 0.99 (should be 1; LR p = 0.96; logL(U) − logL(g∘h only) = +145.5) |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 | pbo_v2_beta1 | D | 300 | 0.483 | 0.464 | +1.13 (z) | 0.873 / 0.868 | 0.99 (p=0.95) | weight of a: 1.09 (should be 1; LR p = 0.19; logL(U) − logL(g∘h only) = +249.9) |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 300 | 0.483 | 0.472 | +0.65 (z) | 0.850 / 0.873 | 0.91 (p=0.5) | weight of a: 1.03 (should be 1; LR p = 0.69; logL(U) − logL(g∘h only) = +282.3) |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | bope | O | 180 | 0.483 | 0.485 | -0.08 (MC) | 0.922 / 0.931 | 1.08 (p=0.8) | weight of a: 0.05 (should be 0; LR p = 0.41; logL(g) − logL(g + a) = +81.2) |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | ours_v2 | D | 142 | 0.486 | 0.495 | -0.78 (MC) | 0.993 / 0.976 | 2.21 (p=0.097) | weight of a: 1.29 (should be 1; LR p = 0.094; logL(U) − logL(g∘h only) = +179.5) |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | ours_v2 | O | 38 | 0.500 | 0.513 | -0.39 (MC) | 0.974 / 0.946 | 1.77 (p=0.3) | weight of a: -0.13 (should be 0; LR p = 0.39; logL(g) − logL(g + a) = +47.2) |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | D | 265 | 0.468 | 0.471 | -0.18 (MC) | 0.879 / 0.897 | 0.92 (p=0.53) | weight of a: 1.00 (should be 1; LR p = 0.99; logL(U) − logL(g∘h only) = +239.8) |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | O | 35 | 0.629 | 0.671 | -1.21 (MC) | 0.943 / 0.948 | 1.00 (p=1) | weight of a: 0.01 (should be 0; LR p = 0.95; logL(g) − logL(g + a) = +67.0) |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | pbo_eubo | D | 300 | 0.507 | 0.513 | -0.40 (MC) | 0.923 / 0.895 | 1.16 (p=0.38) | weight of a: 0.91 (should be 1; LR p = 0.49; logL(U) − logL(g∘h only) = +93.6) |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | pbo_v2_beta1 | D | 300 | 0.457 | 0.463 | -0.38 (MC) | 0.897 / 0.901 | 1.02 (p=0.89) | weight of a: 1.11 (should be 1; LR p = 0.24; logL(U) − logL(g∘h only) = +218.7) |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 300 | 0.487 | 0.484 | +0.16 (MC) | 0.887 / 0.888 | 1.05 (p=0.74) | weight of a: 1.08 (should be 1; LR p = 0.27; logL(U) − logL(g∘h only) = +280.8) |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 | bope | O | 180 | 0.500 | 0.541 | -2.24 (MC) | 0.894 / 0.909 | 0.73 (p=0.19) | weight of a: 0.00 (should be 0; LR p = 0.99; logL(g) − logL(g + a) = +67.0) |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | D | 148 | 0.446 | 0.426 | +0.97 (MC) | 0.953 / 0.913 | 1.54 (p=0.072) | weight of a: 1.23 (should be 1; LR p = 0.22; logL(U) − logL(g∘h only) = +100.4) |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | O | 32 | 0.688 | 0.611 | +1.54 (MC) | 0.844 / 0.896 | 0.60 (p=0.09) | weight of a: -0.15 (should be 0; LR p = 0.18; logL(g) − logL(g + a) = +64.8) |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 | pbo_eubo | D | 180 | 0.500 | 0.503 | -0.12 (MC) | 0.789 / 0.807 | 0.92 (p=0.65) | weight of a: 1.05 (should be 1; LR p = 0.76; logL(U) − logL(g∘h only) = +102.0) |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 | pbo_v2_beta1 | D | 180 | 0.433 | 0.442 | -0.44 (MC) | 0.883 / 0.899 | 0.89 (p=0.48) | weight of a: 0.88 (should be 1; LR p = 0.34; logL(U) − logL(g∘h only) = +101.5) |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 180 | 0.478 | 0.441 | +2.09 (MC) | 0.906 / 0.924 | 0.83 (p=0.25) | weight of a: 0.92 (should be 1; LR p = 0.47; logL(U) − logL(g∘h only) = +119.7) |

**Query quality**

| task | method | type | n | foregone (|gap| > 3 s) | median |gap| / s | near-duplicate | repeated pair | comparison designs on a cube vertex |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 | bope | O | 180 | 86 % | 16.0 | 0.0 % | 0 % | – |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | D | 284 | 46 % | 2.8 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | O | 16 | 88 % | 6.5 | 0.0 % | 0 % | – |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 | pbo_eubo | D | 300 | 59 % | 4.5 | 0.0 % | 1 % | 5 % |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 | pbo_v2_beta1 | D | 300 | 47 % | 2.8 | 0.0 % | 1 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 300 | 52 % | 3.3 | 0.0 % | 1 % | 1 % |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | bope | O | 180 | 75 % | 10.4 | 0.0 % | 0 % | – |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | ours_v2 | D | 142 | 90 % | 10.9 | 0.0 % | 3 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | ours_v2 | O | 38 | 74 % | 5.7 | 0.0 % | 5 % | – |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | D | 265 | 57 % | 3.6 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | O | 35 | 66 % | 4.2 | 0.0 % | 0 % | – |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | pbo_eubo | D | 300 | 62 % | 4.9 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | pbo_v2_beta1 | D | 300 | 59 % | 3.7 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 300 | 57 % | 3.4 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 | bope | O | 180 | 66 % | 11.8 | 0.0 % | 0 % | – |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | D | 148 | 61 % | 4.8 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | O | 32 | 59 % | 3.3 | 0.0 % | 0 % | – |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 | pbo_eubo | D | 180 | 36 % | 1.6 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 | pbo_v2_beta1 | D | 180 | 59 % | 3.7 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 180 | 64 % | 4.3 | 0.0 % | 0 % | 0 % |

**Binned reliability, all O-comparisons in the directory**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 227 | 0.001 | 0.004 | +2.09 |
| [0.02, 0.10) | 26 | 0.046 | 0.077 | +0.75 |
| [0.10, 0.30) | 32 | 0.195 | 0.125 | -1.01 |
| [0.30, 0.50) | 25 | 0.410 | 0.360 | -0.51 |
| [0.50, 0.70) | 39 | 0.610 | 0.564 | -0.59 |
| [0.70, 0.90) | 39 | 0.811 | 0.718 | -1.51 |
| [0.90, 0.98) | 36 | 0.946 | 0.944 | -0.04 |
| [0.98, 1.00) | 237 | 0.999 | 1.000 | +0.54 |

**Binned reliability, all D-comparisons in the directory**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 850 | 0.003 | 0.004 | +0.59 |
| [0.02, 0.10) | 239 | 0.054 | 0.054 | +0.05 |
| [0.10, 0.30) | 304 | 0.191 | 0.211 | +0.89 |
| [0.30, 0.50) | 259 | 0.399 | 0.394 | -0.17 |
| [0.50, 0.70) | 272 | 0.604 | 0.603 | -0.04 |
| [0.70, 0.90) | 301 | 0.816 | 0.837 | +0.95 |
| [0.90, 0.98) | 252 | 0.950 | 0.948 | -0.08 |
| [0.98, 1.00) | 702 | 0.997 | 0.996 | -0.67 |

## C. Information access and budgets — WARN

- **WARN** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'bope': '52.0', 'ours_v2_beta1': '27.2', 'sim_design_composite_v2_beta1': '27.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'bope': '72.0', 'ours_v2': '42.0', 'ours_v2_beta1': '44.2', 'sim_design_composite_v2_beta1': '42.6'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'bope': '132.0', 'ours_v2_beta1': '102.0', 'sim_design_composite_v2_beta1': '102.3'}); a regret comparison at equal human budget is not at equal simulation budget
- **NA** λ-invariance of methods without design comparisons: no such method was run independently at two values of λ in this directory
- **PASS** per-run information access, counts and budgets: 0 violation(s) in 64 runs
- **PASS** initial designs identical across methods (and λ) for the same problem/dimension/seed: 13/13 (problem, seed) cells consistent

**Query counts per task and method (mean [min–max] over seeds)**

| task | method | runs | N_S | N_O | N_D |
| --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 | bope | 3 | 52.0 [52–52] | 60.0 [60–60] | 0.0 [0–0] |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | 5 | 27.2 [25–29] | 3.2 [2–5] | 56.8 [55–58] |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 | pbo_eubo | 5 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 | pbo_v2_beta1 | 5 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | 5 | 27.0 [24–32] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | bope | 3 | 72.0 [72–72] | 60.0 [60–60] | 0.0 [0–0] |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | ours_v2 | 3 | 42.0 [42–42] | 12.7 [8–19] | 47.3 [41–52] |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | 5 | 44.2 [42–48] | 7.0 [4–11] | 53.0 [49–56] |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | pbo_eubo | 5 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | pbo_v2_beta1 | 5 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | 5 | 42.6 [42–43] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 | bope | 3 | 132.0 [132–132] | 60.0 [60–60] | 0.0 [0–0] |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | 3 | 102.0 [102–102] | 10.7 [7–17] | 49.3 [43–53] |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 | pbo_eubo | 3 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 | pbo_v2_beta1 | 3 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1 | 3 | 102.3 [102–103] | 0.0 [0–0] | 60.0 [60–60] |

## D. Completeness, balance, mixtures — FAIL

- **FAIL** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60: seed sets differ across methods — 1/5 method(s) miss seeds (common seeds: 3 of 5); unpaired means are over different seeds (survivorship); paired analyses must use the intersection
  - bope: missing [3, 4]
- **FAIL** RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60: seed sets differ across methods — 2/6 method(s) miss seeds (common seeds: 3 of 5); unpaired means are over different seeds (survivorship); paired analyses must use the intersection
  - bope: missing [3, 4]; ours_v2: missing [3, 4]
- **FAIL** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60: method(s) run on other tasks of this directory but absent here: ['ours_v2']
- **FAIL** RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60: method(s) run on other tasks of this directory but absent here: ['ours_v2']
- **WARN** mixed engines in one directory: {'pilot': ['bope', 'pbo_eubo'], 'v2': ['ours_v2', 'ours_v2_beta1', 'pbo_v2_beta1', 'sim_design_composite_v2_beta1']}
- **NA** no task list given (--tasks): cells or whole methods/problems that never produced a log cannot be detected, only imbalance among what is present
- **NA** code version (commit/hash of pmpbo) is not in the logs: mixed code versions can only be inferred from schema/engine/config differences. Log files were written over 22 min
- **PASS** 64/64 logs have the full checkpoint sequence
- **PASS** RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60: 5 methods, identical seed set (3 seeds) for all
- **PASS** library versions: 1 distinct set(s)
- **PASS** one thread count (1) for all runs

**Seeds present per task and method**

| task | method | n | seeds | missing vs union |
| --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 | bope | 3 | 0,1,2 | 3,4 |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 | pbo_eubo | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 | pbo_v2_beta1 | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | bope | 3 | 0,1,2 | 3,4 |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | ours_v2 | 3 | 0,1,2 | 3,4 |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | pbo_eubo | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | pbo_v2_beta1 | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 | bope | 3 | 0,1,2 | – |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | 3 | 0,1,2 | – |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 | pbo_eubo | 3 | 0,1,2 | – |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 | pbo_v2_beta1 | 3 | 0,1,2 | – |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1 | 3 | 0,1,2 | – |

## E. Model health — WARN

- **WARN** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60: amplitude shrinkage at the final checkpoint for 4 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.37; ours_v2_beta1: slope_gh = 0.34; pbo_v2_beta1: slope_U = 0.31; sim_design_composite_v2_beta1: slope_gh = 0.28
- **WARN** RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60: amplitude shrinkage at the final checkpoint for 5 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.13; ours_v2: slope_U = 0.45, slope_gh = 0.35, slope_a = 0.46; ours_v2_beta1: slope_U = 0.43, slope_gh = 0.42, slope_a = 0.42; pbo_v2_beta1: slope_U = 0.39; sim_design_composite_v2_beta1: slope_U = 0.47, slope_gh = 0.20, slope_a = 0.50
- **WARN** RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60: amplitude shrinkage at the final checkpoint for 4 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.48; ours_v2_beta1: slope_U = 0.33, slope_a = 0.32; pbo_v2_beta1: slope_U = 0.32; sim_design_composite_v2_beta1: slope_U = 0.33, slope_gh = 0.23, slope_a = 0.34
- **NA** hyperparameter bounds/priors are not logged: pile-up at the directory-wide extreme is used as a proxy for 'at bound'
- **NA** identical-queries-across-λ: only one λ per method in this directory
- **NA** fields absent from the logs that would make model-health checks direct: `code_version` (commit / content hash of pmpbo); `outcome_ranges` (normalisation ranges lo/hi used by the run); `x_opt` (the cached optimiser, not only u_opt); `hyperparameters` (kernel hyperparameters after every fit, with their bounds/priors); `fit_log` (per-fit convergence flag, iterations, gradient norm); `env` (OMP/MKL thread env, hostname, device)
- **INFO** identical-trajectory test across methods done for every method pair with common seeds
- **PASS** non-finite values: 0 log(s) affected

**Fit status (as logged)**

| method | runs | non-converged fits / run | per human comparison | fit exceptions | other events |
| --- | --- | --- | --- | --- | --- |
| bope | 9 | 0.0 | 0.00 | 0 | – |
| ours_v2 | 3 | 0.0 | 0.00 | 0 | – |
| ours_v2_beta1 | 13 | 0.0 | 0.00 | 0 | – |
| pbo_eubo | 13 | 0.8 | 0.01 | 0 | – |
| pbo_v2_beta1 | 13 | 0.0 | 0.00 | 0 | – |
| sim_design_composite_v2_beta1 | 13 | 0.0 | 0.00 | 0 | – |

**Logged hyperparameters (checkpoint diagnostics); pile-up = share within 1 % of the directory-wide min / max**

| hyperparameter | method | n values | min | median | max | at min | at max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ls_a | ours_v2 | 720 | 0.311 | 1.716 | 2.738 | 0 % | 0 % |
| ls_a | ours_v2_beta1 | 3600 | 0.164 | 1.760 | 5.180 | 0 % | 0 % |
| ls_a | pbo_v2_beta1 | 3600 | 0.250 | 2.031 | 5.143 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_beta1 | 3600 | 0.176 | 2.064 | 5.118 | 0 % | 0 % |
| rho | ours_v2 | 36 | 0.755 | 1.931 | 2.398 | 0 % | 0 % |
| rho | ours_v2_beta1 | 156 | 0.433 | 1.648 | 5.144 | 0 % | 0 % |
| rho | sim_design_composite_v2_beta1 | 156 | 0.386 | 1.905 | 7.555 | 1 % | 1 % |
| s2 | ours_v2 | 36 | 3.811 | 8.341 | 15.424 | 0 % | 0 % |
| s2 | ours_v2_beta1 | 156 | 2.123 | 7.843 | 29.145 | 1 % | 0 % |
| s2 | pbo_v2_beta1 | 156 | 2.949 | 8.544 | 58.286 | 0 % | 1 % |
| s2 | sim_design_composite_v2_beta1 | 156 | 2.575 | 5.962 | 44.244 | 0 % | 0 % |

**Logged model diagnostics at the final checkpoint (mean over seeds; computed by pmpbo, not re-derived)**

| task | method | slope Û | slope ĝĥ | slope â | corr â | corr Û | corr ĝĥ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 | bope | – | 0.37 | – | – | 0.32 | 0.71 |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | 0.54 | 0.34 | 0.58 | 0.88 | 0.86 | 0.81 |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 | pbo_eubo | – | – | – | – | 0.54 | – |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 | pbo_v2_beta1 | 0.31 | – | – | – | 0.77 | – |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.52 | 0.28 | 0.55 | 0.86 | 0.83 | 0.54 |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | bope | – | 0.13 | – | – | 0.06 | 0.26 |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | ours_v2 | 0.45 | 0.35 | 0.46 | 0.92 | 0.92 | 0.83 |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | 0.43 | 0.42 | 0.42 | 0.89 | 0.89 | 0.88 |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | pbo_eubo | – | – | – | – | 0.22 | – |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | pbo_v2_beta1 | 0.39 | – | – | – | 0.89 | – |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.47 | 0.20 | 0.50 | 0.89 | 0.87 | 0.76 |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 | bope | – | 0.48 | – | – | 0.18 | 0.77 |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | 0.33 | 0.55 | 0.32 | 0.88 | 0.85 | 0.90 |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 | pbo_eubo | – | – | – | – | 0.15 | – |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 | pbo_v2_beta1 | 0.32 | – | – | – | 0.89 | – |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.33 | 0.23 | 0.34 | 0.88 | 0.87 | 0.68 |

**Recommendations: cube corners and frozen recommendations**

| task | method | runs | final rec on exact vertex | final-rec coords exactly 0/1 | x* coords on bound | compared designs on vertex | frozen over 2nd half | never changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 | bope | 3 | 0/3 | 70 % | 8/10 | – | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | 5 | 0/5 | 78 % | 8/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 | pbo_eubo | 5 | 1/5 | 78 % | 8/10 | 5 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 | pbo_v2_beta1 | 5 | 0/5 | 68 % | 8/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | 5 | 0/5 | 76 % | 8/10 | 1 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | bope | 3 | 0/3 | 53 % | 12/20 | – | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | ours_v2 | 3 | 0/3 | 7 % | 12/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | 5 | 0/5 | 46 % | 12/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | pbo_eubo | 5 | 0/5 | 58 % | 12/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | pbo_v2_beta1 | 5 | 0/5 | 52 % | 12/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | 5 | 0/5 | 61 % | 12/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 | bope | 3 | 0/3 | 61 % | 33/50 | – | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | 3 | 0/3 | 18 % | 33/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 | pbo_eubo | 3 | 0/3 | 44 % | 33/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 | pbo_v2_beta1 | 3 | 0/3 | 23 % | 33/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1 | 3 | 0/3 | 16 % | 33/50 | 0 % | 0 % | 0 % |

**Methods sharing a prefix of identical comparisons (same seed); expected when they share a code path and schedule**

| task | method 1 | method 2 | seeds | mean identical prefix (comparisons) | fully identical | identical recommendations |
| --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 5 | 1.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 | ours_v2 | ours_v2_beta1 | 3 | 7.7 | 0 | 0 |

## F. Determinism (reruns) — NA

- **NA** determinism not checked in this invocation (use --rerun K --code-dir DIR)

## G. Statistics (independent recomputation) — WARN

- **WARN** 3 different tasks in this directory share λ = 1 (RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60; RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60; RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60): a summary or figure keyed by (λ, method) would overwrite or pool runs of different tasks — check the project's summary with --diff-summary
- **INFO** statistics written to ../results_v2/lifted/AUDIT_REPORT_stats.csv (one row per task × method × checkpoint, and per method pair)
- **PASS** independent statistics computed per task for 3 task(s); nothing is pooled across tasks; paired differences use the seed intersection
- **PASS** diff against v2_lifted_summary.md: 16/16 rows reproduced (n, mean and SE of final regret)

**RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 3 | 0,1,2 | 0.2191 ± 0.0637 | 0.2190 ± 0.0538 | 0.1785 ± 0.0432 | 10.85 | 0.2058 |
| ours_v2_beta1 | 5 | 0,1,2,3,4 | 0.1891 ± 0.0209 | 0.0450 ± 0.0175 | 0.0177 ± 0.0073 | 1.08 | 0.0107 |
| pbo_eubo | 5 | 0,1,2,3,4 | 0.1336 ± 0.0559 | 0.0510 ± 0.0166 | 0.0426 ± 0.0194 | 2.59 | 0.0340 |
| pbo_v2_beta1 | 5 | 0,1,2,3,4 | 0.1628 ± 0.0163 | 0.0225 ± 0.0074 | 0.0084 ± 0.0023 | 0.51 | 0.0098 |
| sim_design_composite_v2_beta1 | 5 | 0,1,2,3,4 | 0.1859 ± 0.0155 | 0.0414 ± 0.0131 | 0.0201 ± 0.0029 | 1.22 | 0.0201 |

**RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 3 of 5 | +0.1557 ± 0.0393 | +9.47 | 0/3 |
| bope − pbo_eubo | 3 of 5 | +0.1375 ± 0.0777 | +8.36 | 1/3 |
| bope − pbo_v2_beta1 | 3 of 5 | +0.1666 ± 0.0436 | +10.13 | 0/3 |
| bope − sim_design_composite_v2_beta1 | 3 of 5 | +0.1565 ± 0.0449 | +9.52 | 0/3 |
| ours_v2_beta1 − pbo_eubo | 5 | -0.0249 ± 0.0224 | -1.51 | 3/5 |
| ours_v2_beta1 − pbo_v2_beta1 | 5 | +0.0093 ± 0.0063 | +0.57 | 1/5 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 5 | -0.0023 ± 0.0093 | -0.14 | 4/5 |
| pbo_eubo − pbo_v2_beta1 | 5 | +0.0342 ± 0.0192 | +2.08 | 2/5 |
| pbo_eubo − sim_design_composite_v2_beta1 | 5 | +0.0226 ± 0.0193 | +1.37 | 2/5 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 5 | -0.0116 ± 0.0031 | -0.71 | 5/5 |

**RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 3 | 0,1,2 | 0.3361 ± 0.0683 | 0.2756 ± 0.0648 | 0.2337 ± 0.0309 | 14.21 | 0.2256 |
| ours_v2 | 3 | 0,1,2 | 0.2628 ± 0.0112 | 0.2323 ± 0.0236 | 0.1897 ± 0.0124 | 11.54 | 0.1962 |
| ours_v2_beta1 | 5 | 0,1,2,3,4 | 0.3004 ± 0.0266 | 0.1082 ± 0.0395 | 0.0565 ± 0.0308 | 3.44 | 0.0307 |
| pbo_eubo | 5 | 0,1,2,3,4 | 0.1374 ± 0.0359 | 0.0616 ± 0.0132 | 0.0408 ± 0.0085 | 2.48 | 0.0355 |
| pbo_v2_beta1 | 5 | 0,1,2,3,4 | 0.2147 ± 0.0113 | 0.0632 ± 0.0149 | 0.0452 ± 0.0143 | 2.75 | 0.0250 |
| sim_design_composite_v2_beta1 | 5 | 0,1,2,3,4 | 0.2196 ± 0.0116 | 0.0822 ± 0.0177 | 0.0425 ± 0.0119 | 2.58 | 0.0303 |

**RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2 | 3 | +0.0440 ± 0.0433 | +2.67 | 1/3 |
| bope − ours_v2_beta1 | 3 of 5 | +0.2029 ± 0.0275 | +12.34 | 0/3 |
| bope − pbo_eubo | 3 of 5 | +0.1982 ± 0.0426 | +12.05 | 0/3 |
| bope − pbo_v2_beta1 | 3 of 5 | +0.1871 ± 0.0138 | +11.38 | 0/3 |
| bope − sim_design_composite_v2_beta1 | 3 of 5 | +0.2015 ± 0.0306 | +12.25 | 0/3 |
| ours_v2 − ours_v2_beta1 | 3 of 5 | +0.1589 ± 0.0158 | +9.67 | 0/3 |
| ours_v2 − pbo_eubo | 3 of 5 | +0.1542 ± 0.0051 | +9.38 | 0/3 |
| ours_v2 − pbo_v2_beta1 | 3 of 5 | +0.1432 ± 0.0358 | +8.71 | 0/3 |
| ours_v2 − sim_design_composite_v2_beta1 | 3 of 5 | +0.1576 ± 0.0131 | +9.58 | 0/3 |
| ours_v2_beta1 − pbo_eubo | 5 | +0.0157 ± 0.0342 | +0.95 | 3/5 |
| ours_v2_beta1 − pbo_v2_beta1 | 5 | +0.0113 ± 0.0380 | +0.69 | 2/5 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 5 | +0.0140 ± 0.0193 | +0.85 | 3/5 |
| pbo_eubo − pbo_v2_beta1 | 5 | -0.0044 ± 0.0190 | -0.27 | 1/5 |
| pbo_eubo − sim_design_composite_v2_beta1 | 5 | -0.0016 ± 0.0163 | -0.10 | 3/5 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 5 | +0.0027 ± 0.0220 | +0.17 | 3/5 |

**RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 3 | 0,1,2 | 0.3179 ± 0.0432 | 0.2341 ± 0.0346 | 0.2262 ± 0.0391 | 13.76 | 0.2591 |
| ours_v2_beta1 | 3 | 0,1,2 | 0.3261 ± 0.0168 | 0.2193 ± 0.0208 | 0.1201 ± 0.0298 | 7.30 | 0.1032 |
| pbo_eubo | 3 | 0,1,2 | 0.2225 ± 0.0591 | 0.1889 ± 0.0410 | 0.1257 ± 0.0247 | 7.64 | 0.1230 |
| pbo_v2_beta1 | 3 | 0,1,2 | 0.2944 ± 0.0185 | 0.1896 ± 0.0301 | 0.1169 ± 0.0366 | 7.11 | 0.1439 |
| sim_design_composite_v2_beta1 | 3 | 0,1,2 | 0.3343 ± 0.0050 | 0.2029 ± 0.0172 | 0.0961 ± 0.0043 | 5.84 | 0.0978 |

**RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 3 | +0.1062 ± 0.0258 | +6.46 | 0/3 |
| bope − pbo_eubo | 3 | +0.1005 ± 0.0469 | +6.11 | 0/3 |
| bope − pbo_v2_beta1 | 3 | +0.1093 ± 0.0033 | +6.65 | 0/3 |
| bope − sim_design_composite_v2_beta1 | 3 | +0.1301 ± 0.0405 | +7.91 | 0/3 |
| ours_v2_beta1 − pbo_eubo | 3 | -0.0057 ± 0.0500 | -0.34 | 2/3 |
| ours_v2_beta1 − pbo_v2_beta1 | 3 | +0.0031 ± 0.0226 | +0.19 | 1/3 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 3 | +0.0240 ± 0.0335 | +1.46 | 1/3 |
| pbo_eubo − pbo_v2_beta1 | 3 | +0.0088 ± 0.0459 | +0.53 | 1/3 |
| pbo_eubo − sim_design_composite_v2_beta1 | 3 | +0.0296 ± 0.0205 | +1.80 | 1/3 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 3 | +0.0208 ± 0.0382 | +1.27 | 1/3 |

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
