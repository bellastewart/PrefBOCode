# Audit report — ../results_v2/padded

Generated 2026-11-30 13:24 by `audit/audit.py` (audit seed 20261130). Logs: 44 runs, 2 task(s). Code dir: `../code_v2`. Wall time 8 s.

## Verdict: **FAIL**

| check | status | FAIL | WARN | not checkable |
| --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | WARN | 0 | 4 | 1 |
| B. Simulated human (calibration, orientation, dependence, query quality) | WARN | 0 | 2 | 0 |
| C. Information access and budgets | WARN | 0 | 2 | 1 |
| D. Completeness, balance, mixtures | FAIL | 3 | 1 | 2 |
| E. Model health | WARN | 0 | 2 | 3 |
| F. Determinism (reruns) | NA | 0 | 0 | 1 |
| G. Statistics (independent recomputation) | WARN | 0 | 1 | 0 |
| H. Metamorphic tests on the code | NA | 0 | 0 | 1 |

## All FAIL findings

- **D** RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60: seed sets differ across methods — 2/7 method(s) miss seeds (common seeds: 2 of 5); unpaired means are over different seeds (survivorship); paired analyses must use the intersection — bope: missing [2, 3, 4]; ours_v2: missing [3, 4]
- **D** RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60: seed sets differ across methods — 1/5 method(s) miss seeds (common seeds: 2 of 3); unpaired means are over different seeds (survivorship); paired analyses must use the intersection — bope: missing [2]
- **D** RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60: method(s) run on other tasks of this directory but absent here: ['ours_v2', 'ours_v2_hrel']

## A. Ground truth (U, regret, optimum, reference levels) — WARN

- **WARN** RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60: boundary optimum — 3/4 coordinates of x* on a bound; best cube corner has regret 1.5 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60: 4 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0249, centre 0.3264, BOPE floor 0.0948)
  - bope (0.1019, n = 2): best corner; ours_v2 (0.1773, n = 3): best corner, best of 129 random, BOPE floor; ours_v2_hrel (0.0280, n = 5): best corner; pbo_eubo (0.0398, n = 5): best corner
- **WARN** RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60: boundary optimum — 3/4 coordinates of x* on a bound; best cube corner has regret 1.5 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60: 2 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0249, centre 0.3264, BOPE floor 0.0948)
  - bope (0.1148, n = 2): best corner, best of 132 random; sim_design_composite_v2_beta1 (0.0549, n = 3): best corner
- **NA** normalisation ranges (lo, hi), the lift matrix and the cached x_opt are not in the logs; ranges were read from the config file given to the audit
- **INFO** recomputed: U at 528 recommendations (max |diff| 2.2e-16), 528 regrets (max 2.2e-16), 1789 simulation outputs (max 0.0e+00), 0 oracle values (max 0.0e+00)
- **PASS** RE37: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00)
- **PASS** RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60: logged c_a equals the audit's recomputation (0.3412275861)
- **PASS** RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60: cached u_opt is attained at the cached x_opt under the audit's U (diff 1.11e-16)
- **PASS** RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60: logged u_opt agrees with the audit's own optimum (audit − log = 1.67e-16 = 1.0e-14 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60: logged c_a equals the audit's recomputation (0.3412275861)
- **PASS** RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60: cached u_opt is attained at the cached x_opt under the audit's U (diff 1.11e-16)
- **PASS** RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60: logged u_opt agrees with the audit's own optimum (audit − log = 1.67e-16 = 1.0e-14 s; best by audit optimiser (lbfgs))

**Reference levels per task (regret in U units and in noise scales s; all from the audit's own optimum)**

| task | s | sd(U)/s | BT error, random pairs | x* coords on bound | BOPE floor | best corner | centre |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | 0.01644 | 6.4 | 6.0 % | 3/4 | 0.0948 (5.8 s) | 0.0249 (1.5 s) | 0.3264 (20 s) |
| RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 | 0.01644 | 6.4 | 6.0 % | 3/4 | 0.0948 (5.8 s) | 0.0249 (1.5 s) | 0.3264 (20 s) |

**Methods against the reference levels (design count N = N_S + 2 N_D; 'seeds below' = seeds whose final regret is below the level)**

| task | method | seeds | mean final regret | N | E[best of N random] | seeds below best corner | seeds below BOPE floor | levels NOT beaten in mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | bope | 2 | 0.1019 | 72 | 0.1077 | 0/2 | 0/2 | best corner |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | ours_v2 | 3 | 0.1773 | 129 | 0.0903 | 0/3 | 0/3 | best corner, best of 129 random, BOPE floor |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | ours_v2_beta1 | 5 | 0.0063 | 141 | 0.0879 | 5/5 | 5/5 | – |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | ours_v2_hrel | 5 | 0.0280 | 153 | 0.0858 | 2/5 | 5/5 | best corner |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | pbo_eubo | 5 | 0.0398 | 120 | 0.0923 | 3/5 | 4/5 | best corner |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | pbo_v2_beta1 | 5 | 0.0101 | 120 | 0.0923 | 4/5 | 5/5 | – |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | sim_design_composite_v2_beta1 | 5 | 0.0033 | 163 | 0.0841 | 5/5 | 5/5 | – |
| RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 | bope | 2 | 0.1148 | 132 | 0.0908 | 0/2 | 0/2 | best corner, best of 132 random |
| RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 | ours_v2_beta1 | 3 | 0.0036 | 190 | 0.0815 | 3/3 | 3/3 | – |
| RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 | pbo_eubo | 3 | 0.0190 | 120 | 0.0934 | 2/3 | 3/3 | – |
| RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 | pbo_v2_beta1 | 3 | 0.0100 | 120 | 0.0934 | 3/3 | 3/3 | – |
| RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 | sim_design_composite_v2_beta1 | 3 | 0.0549 | 222 | 0.0778 | 0/3 | 3/3 | best corner |

## B. Simulated human (calibration, orientation, dependence, query quality) — WARN

- **WARN** RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60: for 10 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 88 % (median |gap| 14.3 s); ours_v2 [D] 93 % (median |gap| 15.5 s); ours_v2 [O] 94 % (median |gap| 15.2 s); ours_v2_beta1 [D] 53 % (median |gap| 3.5 s); ours_v2_beta1 [O] 89 % (median |gap| 9.1 s); ours_v2_hrel [D] 92 % (median |gap| 20.1 s); ours_v2_hrel [O] 87 % (median |gap| 9.7 s); pbo_eubo [D] 59 % (median |gap| 5.4 s); pbo_v2_beta1 [D] 61 % (median |gap| 4.0 s); sim_design_composite_v2_beta1 [D] 51 % (median |gap| 3.1 s)
- **WARN** RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60: for 6 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 81 % (median |gap| 21.0 s); ours_v2_beta1 [D] 59 % (median |gap| 3.4 s); ours_v2_beta1 [O] 92 % (median |gap| 9.5 s); pbo_eubo [D] 52 % (median |gap| 3.5 s); pbo_v2_beta1 [D] 62 % (median |gap| 4.4 s); sim_design_composite_v2_beta1 [D] 54 % (median |gap| 3.4 s)
- PASS × 18 (e.g. RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60: bope [O] n = 120: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.65, agreement 0.967 vs expected 0.966, scale multiplier 1.15))
- **PASS** all O-comparisons pooled (n = 417): z = +0.69, p = 0.523
- **PASS** all D-comparisons pooled (n = 2223): z = +0.46, p = 0.646

**Simulated human: calibration, orientation, dependence (per task, method, query type)**

| task | method | type | n | observed P(first) | expected | z | agreement with true order (obs / exp) | fitted 1/s multiplier | dependence on a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | bope | O | 120 | 0.417 | 0.408 | +0.65 (MC) | 0.967 / 0.966 | 1.15 (p=0.77) | weight of a: 0.13 (should be 0; LR p = 0.34; logL(g) − logL(g + a) = +6.8) |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | ours_v2 | D | 130 | 0.500 | 0.491 | +0.97 (MC) | 1.000 / 0.984 | 20.00 (p=0.031) | weight of a: 0.81 (should be 1; LR p = 0.15; logL(U) − logL(g∘h only) = +14.3) |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | ours_v2 | O | 50 | 0.480 | 0.483 | -0.25 (MC) | 1.000 / 0.988 | 20.00 (p=0.26) | weight of a: 0.14 (should be 0; LR p = 0.46; logL(g) − logL(g + a) = +21.7) |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | ours_v2_beta1 | D | 244 | 0.496 | 0.499 | -0.20 (MC) | 0.889 / 0.901 | 0.89 (p=0.39) | weight of a: 0.94 (should be 1; LR p = 0.35; logL(U) − logL(g∘h only) = +269.4) |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | ours_v2_beta1 | O | 56 | 0.643 | 0.647 | -0.24 (MC) | 0.982 / 0.982 | 1.27 (p=0.68) | weight of a: -0.13 (should be 0; LR p = 0.45; logL(g) − logL(g + a) = +46.0) |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | ours_v2_hrel | D | 277 | 0.404 | 0.407 | -0.37 (MC) | 0.996 / 0.985 | 1.93 (p=0.083) | weight of a: 1.02 (should be 1; LR p = 0.74; logL(U) − logL(g∘h only) = +228.9) |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | ours_v2_hrel | O | 23 | 0.391 | 0.389 | +0.07 (MC) | 0.913 / 0.959 | 0.66 (p=0.57) | weight of a: -0.02 (should be 0; LR p = 0.84; logL(g) − logL(g + a) = +34.2) |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | pbo_eubo | D | 300 | 0.500 | 0.498 | +0.10 (MC) | 0.869 / 0.880 | 1.01 (p=0.98) | weight of a: 0.86 (should be 1; LR p = 0.1; logL(U) − logL(g∘h only) = +81.1) |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | pbo_v2_beta1 | D | 300 | 0.463 | 0.466 | -0.17 (MC) | 0.893 / 0.903 | 1.03 (p=0.83) | weight of a: 0.98 (should be 1; LR p = 0.61; logL(U) − logL(g∘h only) = +307.7) |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 300 | 0.440 | 0.436 | +0.21 (z) | 0.897 / 0.876 | 1.10 (p=0.51) | weight of a: 1.04 (should be 1; LR p = 0.44; logL(U) − logL(g∘h only) = +337.7) |
| RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 | bope | O | 120 | 0.525 | 0.521 | +0.22 (MC) | 0.925 / 0.951 | 0.58 (p=0.12) | weight of a: -0.20 (should be 0; LR p = 0.02; logL(g) − logL(g + a) = +36.1) |
| RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 | ours_v2_beta1 | D | 132 | 0.576 | 0.567 | +0.40 (MC) | 0.924 / 0.920 | 1.23 (p=0.32) | weight of a: 1.12 (should be 1; LR p = 0.22; logL(U) − logL(g∘h only) = +194.5) |
| RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 | ours_v2_beta1 | O | 48 | 0.604 | 0.585 | +1.10 (MC) | 0.958 / 0.979 | 0.59 (p=0.18) | weight of a: 0.20 (should be 0; LR p = 0.34; logL(g) − logL(g + a) = +22.2) |
| RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 | pbo_eubo | D | 180 | 0.483 | 0.473 | +0.46 (MC) | 0.856 / 0.862 | 0.86 (p=0.45) | weight of a: 1.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +76.6) |
| RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 | pbo_v2_beta1 | D | 180 | 0.394 | 0.408 | -0.74 (MC) | 0.911 / 0.909 | 1.21 (p=0.33) | weight of a: 1.02 (should be 1; LR p = 0.69; logL(U) − logL(g∘h only) = +190.6) |
| RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 180 | 0.494 | 0.469 | +1.20 (MC) | 0.860 / 0.887 | 0.94 (p=0.73) | weight of a: 1.01 (should be 1; LR p = 0.87; logL(U) − logL(g∘h only) = +158.0) |

**Query quality**

| task | method | type | n | foregone (|gap| > 3 s) | median |gap| / s | near-duplicate | repeated pair | comparison designs on a cube vertex |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | bope | O | 120 | 88 % | 14.3 | 0.0 % | 0 % | – |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | ours_v2 | D | 130 | 93 % | 15.5 | 0.0 % | 2 % | 0 % |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | ours_v2 | O | 50 | 94 % | 15.2 | 0.0 % | 2 % | – |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | ours_v2_beta1 | D | 244 | 53 % | 3.5 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | ours_v2_beta1 | O | 56 | 89 % | 9.1 | 0.0 % | 0 % | – |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | ours_v2_hrel | D | 277 | 92 % | 20.1 | 0.0 % | 16 % | 0 % |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | ours_v2_hrel | O | 23 | 87 % | 9.7 | 0.0 % | 0 % | – |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | pbo_eubo | D | 300 | 59 % | 5.4 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | pbo_v2_beta1 | D | 300 | 61 % | 4.0 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 300 | 51 % | 3.1 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 | bope | O | 120 | 81 % | 21.0 | 0.0 % | 0 % | – |
| RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 | ours_v2_beta1 | D | 132 | 59 % | 3.4 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 | ours_v2_beta1 | O | 48 | 92 % | 9.5 | 0.0 % | 0 % | – |
| RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 | pbo_eubo | D | 180 | 52 % | 3.5 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 | pbo_v2_beta1 | D | 180 | 62 % | 4.4 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 180 | 54 % | 3.4 | 0.0 % | 0 % | 0 % |

**Binned reliability, all O-comparisons in the directory**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 176 | 0.001 | 0.006 | +2.23 |
| [0.02, 0.10) | 9 | 0.042 | 0.000 | -0.63 |
| [0.10, 0.30) | 15 | 0.205 | 0.333 | +1.24 |
| [0.30, 0.50) | 8 | 0.392 | 0.500 | +0.63 |
| [0.50, 0.70) | 10 | 0.626 | 0.600 | -0.17 |
| [0.70, 0.90) | 10 | 0.766 | 0.700 | -0.50 |
| [0.90, 0.98) | 12 | 0.939 | 0.917 | -0.32 |
| [0.98, 1.00) | 177 | 0.999 | 1.000 | +0.30 |

**Binned reliability, all D-comparisons in the directory**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 681 | 0.002 | 0.001 | -0.12 |
| [0.02, 0.10) | 171 | 0.053 | 0.029 | -1.39 |
| [0.10, 0.30) | 195 | 0.185 | 0.205 | +0.73 |
| [0.30, 0.50) | 130 | 0.401 | 0.431 | +0.69 |
| [0.50, 0.70) | 151 | 0.589 | 0.589 | +0.02 |
| [0.70, 0.90) | 192 | 0.806 | 0.802 | -0.13 |
| [0.90, 0.98) | 145 | 0.949 | 0.966 | +0.91 |
| [0.98, 1.00) | 558 | 0.998 | 0.998 | +0.15 |

## C. Information access and budgets — WARN

- **WARN** RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'bope': '72.0', 'ours_v2': '42.0', 'ours_v2_beta1': '43.4', 'ours_v2_hrel': '42.2', 'sim_design_composite_v2_beta1': '43.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'bope': '132.0', 'ours_v2_beta1': '102.0', 'sim_design_composite_v2_beta1': '102.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **NA** λ-invariance of methods without design comparisons: no such method was run independently at two values of λ in this directory
- **PASS** per-run information access, counts and budgets: 0 violation(s) in 44 runs
- **PASS** initial designs identical across methods (and λ) for the same problem/dimension/seed: 8/8 (problem, seed) cells consistent

**Query counts per task and method (mean [min–max] over seeds)**

| task | method | runs | N_S | N_O | N_D |
| --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | bope | 2 | 72.0 [72–72] | 60.0 [60–60] | 0.0 [0–0] |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | ours_v2 | 3 | 42.0 [42–42] | 16.7 [11–24] | 43.3 [36–49] |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | ours_v2_beta1 | 5 | 43.4 [43–44] | 11.2 [6–19] | 48.8 [41–54] |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | ours_v2_hrel | 5 | 42.2 [42–43] | 4.6 [0–14] | 55.4 [46–60] |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | pbo_eubo | 5 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | pbo_v2_beta1 | 5 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | sim_design_composite_v2_beta1 | 5 | 43.0 [42–44] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 | bope | 2 | 132.0 [132–132] | 60.0 [60–60] | 0.0 [0–0] |
| RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 | ours_v2_beta1 | 3 | 102.0 [102–102] | 16.0 [13–20] | 44.0 [40–47] |
| RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 | pbo_eubo | 3 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 | pbo_v2_beta1 | 3 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 | sim_design_composite_v2_beta1 | 3 | 102.0 [102–102] | 0.0 [0–0] | 60.0 [60–60] |

## D. Completeness, balance, mixtures — FAIL

- **FAIL** RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60: seed sets differ across methods — 2/7 method(s) miss seeds (common seeds: 2 of 5); unpaired means are over different seeds (survivorship); paired analyses must use the intersection
  - bope: missing [2, 3, 4]; ours_v2: missing [3, 4]
- **FAIL** RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60: seed sets differ across methods — 1/5 method(s) miss seeds (common seeds: 2 of 3); unpaired means are over different seeds (survivorship); paired analyses must use the intersection
  - bope: missing [2]
- **FAIL** RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60: method(s) run on other tasks of this directory but absent here: ['ours_v2', 'ours_v2_hrel']
- **WARN** mixed engines in one directory: {'pilot': ['bope', 'pbo_eubo'], 'v2': ['ours_v2', 'ours_v2_beta1', 'ours_v2_hrel', 'pbo_v2_beta1', 'sim_design_composite_v2_beta1']}
- **NA** no task list given (--tasks): cells or whole methods/problems that never produced a log cannot be detected, only imbalance among what is present
- **NA** code version (commit/hash of pmpbo) is not in the logs: mixed code versions can only be inferred from schema/engine/config differences. Log files were written over 35 min
- **PASS** 44/44 logs have the full checkpoint sequence
- **PASS** library versions: 1 distinct set(s)
- **PASS** one thread count (1) for all runs

**Seeds present per task and method**

| task | method | n | seeds | missing vs union |
| --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | bope | 2 | 0,1 | 2,3,4 |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | ours_v2 | 3 | 0,1,2 | 3,4 |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | ours_v2_beta1 | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | ours_v2_hrel | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | pbo_eubo | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | pbo_v2_beta1 | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | sim_design_composite_v2_beta1 | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 | bope | 2 | 0,1 | 2 |
| RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 | ours_v2_beta1 | 3 | 0,1,2 | – |
| RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 | pbo_eubo | 3 | 0,1,2 | – |
| RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 | pbo_v2_beta1 | 3 | 0,1,2 | – |
| RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 | sim_design_composite_v2_beta1 | 3 | 0,1,2 | – |

## E. Model health — WARN

- **WARN** RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60: amplitude shrinkage at the final checkpoint for 6 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.17; ours_v2: slope_U = 0.19, slope_gh = 0.32, slope_a = 0.04; ours_v2_beta1: slope_U = 0.31, slope_gh = 0.32, slope_a = 0.31; ours_v2_hrel: slope_U = 0.31, slope_gh = 0.23, slope_a = 0.32; pbo_v2_beta1: slope_U = 0.20; sim_design_composite_v2_beta1: slope_U = 0.30, slope_gh = 0.26, slope_a = 0.27
- **WARN** RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60: amplitude shrinkage at the final checkpoint for 4 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.30; ours_v2_beta1: slope_U = 0.29, slope_gh = 0.27, slope_a = 0.31; pbo_v2_beta1: slope_U = 0.14; sim_design_composite_v2_beta1: slope_U = 0.25, slope_gh = 0.34, slope_a = 0.15
- **NA** hyperparameter bounds/priors are not logged: pile-up at the directory-wide extreme is used as a proxy for 'at bound'
- **NA** identical-queries-across-λ: only one λ per method in this directory
- **NA** fields absent from the logs that would make model-health checks direct: `code_version` (commit / content hash of pmpbo); `outcome_ranges` (normalisation ranges lo/hi used by the run); `x_opt` (the cached optimiser, not only u_opt); `hyperparameters` (kernel hyperparameters after every fit, with their bounds/priors); `fit_log` (per-fit convergence flag, iterations, gradient norm); `env` (OMP/MKL thread env, hostname, device)
- **INFO** identical-trajectory test across methods done for every method pair with common seeds
- **PASS** non-finite values: 0 log(s) affected

**Fit status (as logged)**

| method | runs | non-converged fits / run | per human comparison | fit exceptions | other events |
| --- | --- | --- | --- | --- | --- |
| bope | 4 | 0.0 | 0.00 | 0 | – |
| ours_v2 | 3 | 0.0 | 0.00 | 0 | – |
| ours_v2_beta1 | 8 | 0.0 | 0.00 | 0 | – |
| ours_v2_hrel | 5 | 0.0 | 0.00 | 0 | – |
| pbo_eubo | 8 | 1.8 | 0.03 | 0 | – |
| pbo_v2_beta1 | 8 | 0.0 | 0.00 | 0 | – |
| sim_design_composite_v2_beta1 | 8 | 0.0 | 0.00 | 0 | – |

**Logged hyperparameters (checkpoint diagnostics); pile-up = share within 1 % of the directory-wide min / max**

| hyperparameter | method | n values | min | median | max | at min | at max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ls_a | ours_v2 | 720 | 0.388 | 0.964 | 1.430 | 0 % | 0 % |
| ls_a | ours_v2_beta1 | 3000 | 0.142 | 1.590 | 3.560 | 0 % | 0 % |
| ls_a | ours_v2_hrel | 1200 | 0.364 | 5.368 | 7.450 | 0 % | 1 % |
| ls_a | pbo_v2_beta1 | 3000 | 0.209 | 1.996 | 3.942 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_beta1 | 3000 | 0.140 | 1.823 | 3.480 | 0 % | 0 % |
| rho | ours_v2 | 36 | 0.241 | 0.387 | 1.067 | 3 % | 0 % |
| rho | ours_v2_beta1 | 96 | 0.249 | 0.871 | 2.777 | 0 % | 1 % |
| rho | ours_v2_hrel | 60 | 0.461 | 1.278 | 2.259 | 0 % | 0 % |
| rho | sim_design_composite_v2_beta1 | 96 | 0.268 | 0.861 | 1.873 | 0 % | 0 % |
| s2 | ours_v2 | 36 | 2.973 | 10.755 | 14.781 | 0 % | 0 % |
| s2 | ours_v2_beta1 | 96 | 2.973 | 10.006 | 21.056 | 0 % | 0 % |
| s2 | ours_v2_hrel | 60 | 2.877 | 8.541 | 14.734 | 2 % | 0 % |
| s2 | pbo_v2_beta1 | 96 | 2.887 | 6.444 | 29.121 | 1 % | 0 % |
| s2 | sim_design_composite_v2_beta1 | 96 | 3.082 | 7.498 | 31.438 | 0 % | 1 % |

**Logged model diagnostics at the final checkpoint (mean over seeds; computed by pmpbo, not re-derived)**

| task | method | slope Û | slope ĝĥ | slope â | corr â | corr Û | corr ĝĥ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | bope | – | 0.17 | – | – | 0.40 | 0.50 |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | ours_v2 | 0.19 | 0.32 | 0.04 | 0.46 | 0.73 | 0.94 |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | ours_v2_beta1 | 0.31 | 0.32 | 0.31 | 0.83 | 0.87 | 0.94 |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | ours_v2_hrel | 0.31 | 0.23 | 0.32 | 0.91 | 0.93 | 0.89 |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | pbo_eubo | – | – | – | – | 0.30 | – |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | pbo_v2_beta1 | 0.20 | – | – | – | 0.76 | – |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.30 | 0.26 | 0.27 | 0.74 | 0.85 | 0.88 |
| RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 | bope | – | 0.30 | – | – | 0.51 | 0.74 |
| RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 | ours_v2_beta1 | 0.29 | 0.27 | 0.31 | 0.88 | 0.91 | 0.98 |
| RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 | pbo_eubo | – | – | – | – | 0.11 | – |
| RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 | pbo_v2_beta1 | 0.14 | – | – | – | 0.73 | – |
| RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.25 | 0.34 | 0.15 | 0.71 | 0.82 | 0.92 |

**Recommendations: cube corners and frozen recommendations**

| task | method | runs | final rec on exact vertex | final-rec coords exactly 0/1 | x* coords on bound | compared designs on vertex | frozen over 2nd half | never changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | bope | 2 | 0/2 | 50 % | 3/4 | – | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | ours_v2 | 3 | 0/3 | 25 % | 3/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | ours_v2_beta1 | 5 | 0/5 | 60 % | 3/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | ours_v2_hrel | 5 | 0/5 | 50 % | 3/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | pbo_eubo | 5 | 1/5 | 65 % | 3/4 | 8 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | pbo_v2_beta1 | 5 | 0/5 | 75 % | 3/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | sim_design_composite_v2_beta1 | 5 | 0/5 | 70 % | 3/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 | bope | 2 | 0/2 | 75 % | 3/4 | – | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 | ours_v2_beta1 | 3 | 0/3 | 75 % | 3/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 | pbo_eubo | 3 | 0/3 | 42 % | 3/4 | 1 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 | pbo_v2_beta1 | 3 | 0/3 | 58 % | 3/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 | sim_design_composite_v2_beta1 | 3 | 0/3 | 50 % | 3/4 | 0 % | 0 % | 0 % |

**Methods sharing a prefix of identical comparisons (same seed); expected when they share a code path and schedule**

| task | method 1 | method 2 | seeds | mean identical prefix (comparisons) | fully identical | identical recommendations |
| --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | ours_v2 | ours_v2_beta1 | 3 | 7.3 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 | ours_v2 | sim_design_composite_v2_beta1 | 3 | 1.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 3 | 1.0 | 0 | 0 |

## F. Determinism (reruns) — NA

- **NA** determinism not checked in this invocation (use --rerun K --code-dir DIR)

## G. Statistics (independent recomputation) — WARN

- **WARN** 2 different tasks in this directory share λ = 1 (RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60; RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60): a summary or figure keyed by (λ, method) would overwrite or pool runs of different tasks — check the project's summary with --diff-summary
- **INFO** statistics written to ../results_v2/padded/AUDIT_REPORT_stats.csv (one row per task × method × checkpoint, and per method pair)
- **PASS** independent statistics computed per task for 2 task(s); nothing is pooled across tasks; paired differences use the seed intersection
- **PASS** diff against v2_padded_summary.md: 12/12 rows reproduced (n, mean and SE of final regret)

**RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 2 | 0,1 | 0.1051 ± 0.0032 | 0.1042 ± 0.0050 | 0.1019 ± 0.0037 | 6.20 | 0.1019 |
| ours_v2 | 3 | 0,1,2 | 0.1845 ± 0.0220 | 0.1888 ± 0.0240 | 0.1773 ± 0.0171 | 10.78 | 0.1848 |
| ours_v2_beta1 | 5 | 0,1,2,3,4 | 0.1795 ± 0.0167 | 0.0335 ± 0.0099 | 0.0063 ± 0.0034 | 0.38 | 0.0025 |
| ours_v2_hrel | 5 | 0,1,2,3,4 | 0.1022 ± 0.0250 | 0.0544 ± 0.0189 | 0.0280 ± 0.0109 | 1.70 | 0.0365 |
| pbo_eubo | 5 | 0,1,2,3,4 | 0.0604 ± 0.0240 | 0.0404 ± 0.0258 | 0.0398 ± 0.0271 | 2.42 | 0.0085 |
| pbo_v2_beta1 | 5 | 0,1,2,3,4 | 0.1545 ± 0.0138 | 0.0285 ± 0.0161 | 0.0101 ± 0.0050 | 0.61 | 0.0068 |
| sim_design_composite_v2_beta1 | 5 | 0,1,2,3,4 | 0.1313 ± 0.0077 | 0.0235 ± 0.0147 | 0.0033 ± 0.0021 | 0.20 | 0.0009 |

**RE37/chebyshev/held_back/lam=1/pad20/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2 | 2 of 3 | -0.0628 ± 0.0237 | -3.82 | 2/2 |
| bope − ours_v2_beta1 | 2 of 5 | +0.0952 ± 0.0006 | +5.79 | 0/2 |
| bope − ours_v2_hrel | 2 of 5 | +0.0732 ± 0.0224 | +4.45 | 0/2 |
| bope − pbo_eubo | 2 of 5 | +0.0249 ± 0.0648 | +1.52 | 1/2 |
| bope − pbo_v2_beta1 | 2 of 5 | +0.0838 ± 0.0077 | +5.09 | 0/2 |
| bope − sim_design_composite_v2_beta1 | 2 of 5 | +0.0995 ± 0.0053 | +6.05 | 0/2 |
| ours_v2 − ours_v2_beta1 | 3 of 5 | +0.1670 ± 0.0167 | +10.16 | 0/3 |
| ours_v2 − ours_v2_hrel | 3 of 5 | +0.1460 ± 0.0285 | +8.88 | 0/3 |
| ours_v2 − pbo_eubo | 3 of 5 | +0.1252 ± 0.0634 | +7.61 | 1/3 |
| ours_v2 − pbo_v2_beta1 | 3 of 5 | +0.1641 ± 0.0252 | +9.98 | 0/3 |
| ours_v2 − sim_design_composite_v2_beta1 | 3 of 5 | +0.1757 ± 0.0171 | +10.68 | 0/3 |
| ours_v2_beta1 − ours_v2_hrel | 5 | -0.0217 ± 0.0096 | -1.32 | 5/5 |
| ours_v2_beta1 − pbo_eubo | 5 | -0.0335 ± 0.0265 | -2.04 | 4/5 |
| ours_v2_beta1 − pbo_v2_beta1 | 5 | -0.0038 ± 0.0053 | -0.23 | 4/5 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 5 | +0.0029 ± 0.0049 | +0.18 | 3/5 |
| ours_v2_hrel − pbo_eubo | 5 | -0.0119 ± 0.0238 | -0.72 | 3/5 |
| ours_v2_hrel − pbo_v2_beta1 | 5 | +0.0179 ± 0.0099 | +1.09 | 2/5 |
| ours_v2_hrel − sim_design_composite_v2_beta1 | 5 | +0.0246 ± 0.0107 | +1.50 | 1/5 |
| pbo_eubo − pbo_v2_beta1 | 5 | +0.0298 ± 0.0221 | +1.81 | 1/5 |
| pbo_eubo − sim_design_composite_v2_beta1 | 5 | +0.0365 ± 0.0279 | +2.22 | 1/5 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 5 | +0.0067 ± 0.0062 | +0.41 | 1/5 |

**RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 2 | 0,1 | 0.1099 ± 0.0071 | 0.1127 ± 0.0083 | 0.1148 ± 0.0090 | 6.98 | 0.1148 |
| ours_v2_beta1 | 3 | 0,1,2 | 0.1616 ± 0.0233 | 0.0594 ± 0.0233 | 0.0036 ± 0.0033 | 0.22 | 0.0005 |
| pbo_eubo | 3 | 0,1,2 | 0.1414 ± 0.0962 | 0.0481 ± 0.0356 | 0.0190 ± 0.0134 | 1.16 | 0.0107 |
| pbo_v2_beta1 | 3 | 0,1,2 | 0.2054 ± 0.0228 | 0.0613 ± 0.0249 | 0.0100 ± 0.0071 | 0.61 | 0.0054 |
| sim_design_composite_v2_beta1 | 3 | 0,1,2 | 0.1499 ± 0.0045 | 0.1002 ± 0.0026 | 0.0549 ± 0.0185 | 3.34 | 0.0462 |

**RE37/chebyshev/held_back/lam=1/pad50/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 2 of 3 | +0.1146 ± 0.0092 | +6.97 | 0/2 |
| bope − pbo_eubo | 2 of 3 | +0.0917 ± 0.0130 | +5.57 | 0/2 |
| bope − pbo_v2_beta1 | 2 of 3 | +0.1025 ± 0.0205 | +6.23 | 0/2 |
| bope − sim_design_composite_v2_beta1 | 2 of 3 | +0.0777 ± 0.0180 | +4.72 | 0/2 |
| ours_v2_beta1 − pbo_eubo | 3 | -0.0155 ± 0.0149 | -0.94 | 3/3 |
| ours_v2_beta1 − pbo_v2_beta1 | 3 | -0.0065 ± 0.0086 | -0.39 | 2/3 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 3 | -0.0514 ± 0.0154 | -3.12 | 3/3 |
| pbo_eubo − pbo_v2_beta1 | 3 | +0.0090 ± 0.0195 | +0.55 | 1/3 |
| pbo_eubo − sim_design_composite_v2_beta1 | 3 | -0.0359 ± 0.0284 | -2.18 | 2/3 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 3 | -0.0449 ± 0.0202 | -2.73 | 3/3 |

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
