# Audit report — ../results_v2/native

Generated 2026-11-30 13:23 by `audit/audit.py` (audit seed 20261130). Logs: 130 runs, 2 task(s). Code dir: `../code_v2`. Wall time 12 s.

## Verdict: **FAIL**

| check | status | FAIL | WARN | not checkable |
| --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | WARN | 0 | 3 | 1 |
| B. Simulated human (calibration, orientation, dependence, query quality) | WARN | 0 | 5 | 0 |
| C. Information access and budgets | WARN | 0 | 2 | 1 |
| D. Completeness, balance, mixtures | FAIL | 4 | 2 | 2 |
| E. Model health | WARN | 0 | 9 | 2 |
| F. Determinism (reruns) | NA | 0 | 0 | 1 |
| G. Statistics (independent recomputation) | PASS | 0 | 0 | 0 |
| H. Metamorphic tests on the code | NA | 0 | 0 | 1 |

## All FAIL findings

- **D** RE37/chebyshev/held_back/lam=0/native/err=0.3/b60: method(s) run on other tasks of this directory but absent here: ['ours_v2', 'ours_v2_beta05', 'ours_v2_eubo', 'ours_v2_hyp', 'ours_v2_interleaved', 'ours_v2_maxsd', 'ours_v2_offset', 'ours_v2_opt', 'ours_v2_twophase', 'pbo_v2', 'pbo_v2_beta05', 'pbo_v2_eubo', 'pbo_v2_opt', 'sim_design_composite_v2', 'sim_design_composite_v2_beta05', 'sim_design_composite_v2_opt']
- **D** method ours_v2_beta1: logs with 2 different schemas/engines in one directory (mixed code versions)
- **D** method pbo_v2_beta1: logs with 2 different schemas/engines in one directory (mixed code versions)
- **D** method sim_design_composite_v2_beta1: logs with 2 different schemas/engines in one directory (mixed code versions)

## A. Ground truth (U, regret, optimum, reference levels) — WARN

- **WARN** RE37/chebyshev/held_back/lam=0/native/err=0.3/b60: boundary optimum — 2/4 coordinates of x* on a bound; best cube corner has regret 1.8 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.3/b60: boundary optimum — 3/4 coordinates of x* on a bound; best cube corner has regret 1.5 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.3/b60: 8 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0249, centre 0.3264, BOPE floor 0.0948)
  - bope (0.0960, n = 5): best corner; ours_v2 (0.0545, n = 5): best corner; ours_v2_hyp (0.0402, n = 5): best corner; ours_v2_interleaved (0.1010, n = 5): best corner, best of 100 random, BOPE floor; ours_v2_offset (0.0485, n = 5): best corner; ours_v2_twophase (0.1029, n = 5): best corner, best of 100 random, BOPE floor; pbo_v2_opt (0.0263, n = 5): best corner; sim_design_composite_v2 (0.0302, n = 5): best corner
- **NA** normalisation ranges (lo, hi), the lift matrix and the cached x_opt are not in the logs; ranges were read from the config file given to the audit
- **INFO** recomputed: U at 1560 recommendations (max |diff| 2.2e-16), 1560 regrets (max 2.2e-16), 2045 simulation outputs (max 0.0e+00), 0 oracle values (max 0.0e+00)
- **PASS** RE37: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00)
- **PASS** RE37/chebyshev/held_back/lam=0/native/err=0.3/b60: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/held_back/lam=0/native/err=0.3/b60: logged c_a equals the audit's recomputation (0.3412275861)
- **PASS** RE37/chebyshev/held_back/lam=0/native/err=0.3/b60: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/held_back/lam=0/native/err=0.3/b60: cached u_opt is attained at the cached x_opt under the audit's U (diff 0.00e+00)
- **PASS** RE37/chebyshev/held_back/lam=0/native/err=0.3/b60: logged u_opt agrees with the audit's own optimum (audit − log = 0.00e+00 = 0.0e+00 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/held_back/lam=1/native/err=0.3/b60: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/held_back/lam=1/native/err=0.3/b60: logged c_a equals the audit's recomputation (0.3412275861)
- **PASS** RE37/chebyshev/held_back/lam=1/native/err=0.3/b60: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/held_back/lam=1/native/err=0.3/b60: cached u_opt is attained at the cached x_opt under the audit's U (diff 1.11e-16)
- **PASS** RE37/chebyshev/held_back/lam=1/native/err=0.3/b60: logged u_opt agrees with the audit's own optimum (audit − log = 1.67e-16 = 1.0e-14 s; best by audit optimiser (lbfgs))

**Reference levels per task (regret in U units and in noise scales s; all from the audit's own optimum)**

| task | s | sd(U)/s | BT error, random pairs | x* coords on bound | BOPE floor | best corner | centre |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 | 0.01644 | 4.7 | 8.1 % | 2/4 | 0.0000 (0.0 s) | 0.0295 (1.8 s) | 0.0985 (6 s) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | 0.01644 | 6.4 | 6.0 % | 3/4 | 0.0948 (5.8 s) | 0.0249 (1.5 s) | 0.3264 (20 s) |

**Methods against the reference levels (design count N = N_S + 2 N_D; 'seeds below' = seeds whose final regret is below the level)**

| task | method | seeds | mean final regret | N | E[best of N random] | seeds below best corner | seeds below BOPE floor | levels NOT beaten in mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 | bope | 5 | 0.0013 | 40 | 0.0267 | 5/5 | – | – |
| RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 | ours_v2_beta1 | 5 | 0.0031 | 140 | 0.0155 | 5/5 | – | – |
| RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 | pbo_eubo | 5 | 0.0112 | 120 | 0.0165 | 4/5 | – | – |
| RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 | pbo_v2_beta1 | 5 | 0.0118 | 120 | 0.0165 | 5/5 | – | – |
| RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 5 | 0.0049 | 140 | 0.0155 | 5/5 | – | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | bope | 5 | 0.0960 | 40 | 0.1278 | 0/5 | 2/5 | best corner |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2 | 5 | 0.0545 | 123 | 0.0910 | 1/5 | 4/5 | best corner |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_beta05 | 5 | 0.0004 | 137 | 0.0881 | 5/5 | 5/5 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 5 | 0.0010 | 135 | 0.0885 | 5/5 | 5/5 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_eubo | 5 | 0.0110 | 107 | 0.0949 | 4/5 | 5/5 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_hyp | 5 | 0.0402 | 126 | 0.0903 | 2/5 | 5/5 | best corner |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_interleaved | 5 | 0.1010 | 100 | 0.0969 | 1/5 | 2/5 | best corner, best of 100 random, BOPE floor |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_maxsd | 5 | 0.0248 | 128 | 0.0899 | 2/5 | 5/5 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_offset | 5 | 0.0485 | 100 | 0.0969 | 3/5 | 4/5 | best corner |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_opt | 5 | 0.0144 | 117 | 0.0924 | 3/5 | 5/5 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_twophase | 5 | 0.1029 | 100 | 0.0969 | 2/5 | 2/5 | best corner, best of 100 random, BOPE floor |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_eubo | 5 | 0.0154 | 120 | 0.0917 | 2/5 | 5/5 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2 | 5 | 0.0237 | 120 | 0.0917 | 2/5 | 5/5 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2_beta05 | 5 | 0.0218 | 120 | 0.0917 | 3/5 | 5/5 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2_beta1 | 5 | 0.0065 | 120 | 0.0917 | 5/5 | 5/5 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2_eubo | 5 | 0.0138 | 120 | 0.0917 | 4/5 | 5/5 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2_opt | 5 | 0.0263 | 120 | 0.0917 | 1/5 | 5/5 | best corner |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | sim_design_composite_v2 | 5 | 0.0302 | 132 | 0.0891 | 2/5 | 5/5 | best corner |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta05 | 5 | 0.0008 | 140 | 0.0875 | 5/5 | 5/5 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 5 | 0.0004 | 141 | 0.0873 | 5/5 | 5/5 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | sim_design_composite_v2_opt | 5 | 0.0150 | 132 | 0.0891 | 3/5 | 5/5 | – |

## B. Simulated human (calibration, orientation, dependence, query quality) — WARN

- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.3/b60: pbo_eubo [D] 34 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.3/b60: pbo_v2_beta05 [D] 15.0 % near-duplicate pairs (max-norm distance < 0.001); PairwiseGP merges points closer than 1e-4
- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.3/b60: pbo_v2_beta05 [D] 26 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/held_back/lam=0/native/err=0.3/b60: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 82 % (median |gap| 11.9 s); ours_v2_beta1 [O] 80 % (median |gap| 13.6 s); pbo_eubo [D] 68 % (median |gap| 10.1 s)
- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.3/b60: for 25 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 82 % (median |gap| 11.9 s); ours_v2 [D] 90 % (median |gap| 15.7 s); ours_v2 [O] 91 % (median |gap| 8.7 s); ours_v2_beta05 [O] 86 % (median |gap| 8.8 s); ours_v2_beta1 [O] 91 % (median |gap| 8.7 s); ours_v2_eubo [D] 87 % (median |gap| 16.6 s); ours_v2_eubo [O] 77 % (median |gap| 10.6 s); ours_v2_hyp [D] 91 % (median |gap| 15.0 s); ours_v2_hyp [O] 79 % (median |gap| 10.0 s); ours_v2_interleaved [D] 92 % (median |gap| 19.0 s); ours_v2_interleaved [O] 93 % (median |gap| 14.9 s); ours_v2_maxsd [D] 89 % (median |gap| 16.8 s); ours_v2_maxsd [O] 67 % (median |gap| 5.7 s); ours_v2_offset [D] 87 % (median |gap| 13.1 s); ours_v2_offset [O] 84 % (median |gap| 9.7 s); ours_v2_opt [D] 93 % (median |gap| 16.6 s); ours_v2_opt [O] 79 % (median |gap| 9.2 s); ours_v2_twophase [D] 89 % (median |gap| 18.7 s); ours_v2_twophase [O] 89 % (median |gap| 15.2 s); pbo_eubo [D] 78 % (median |gap| 19.1 s); pbo_v2 [D] 92 % (median |gap| 14.7 s); pbo_v2_eubo [D] 84 % (median |gap| 19.8 s); pbo_v2_opt [D] 83 % (median |gap| 18.8 s); sim_design_composite_v2 [D] 89 % (median |gap| 15.7 s); sim_design_composite_v2_opt [D] 91 % (median |gap| 18.2 s)
- PASS × 39 (e.g. RE37/chebyshev/held_back/lam=0/native/err=0.3/b60: bope [O] n = 300: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -0.95, agreement 0.950 vs expected 0.942, scale multiplier 0.96))
- **PASS** all O-comparisons pooled (n = 1227): z = -1.54, p = 0.123
- **PASS** all D-comparisons pooled (n = 6573): z = +1.63, p = 0.103

**Simulated human: calibration, orientation, dependence (per task, method, query type)**

| task | method | type | n | observed P(first) | expected | z | agreement with true order (obs / exp) | fitted 1/s multiplier | dependence on a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 | bope | O | 300 | 0.450 | 0.461 | -0.95 (MC) | 0.950 / 0.942 | 0.96 (p=0.88) | λ = 0: a ≡ 0, not testable |
| RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 | ours_v2_beta1 | D | 295 | 0.488 | 0.507 | -0.81 (z) | 0.742 / 0.758 | 0.82 (p=0.17) | λ = 0: a ≡ 0, not testable |
| RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 | ours_v2_beta1 | O | 5 | 0.400 | 0.364 | +0.46 (MC) | 1.000 / 0.964 | 20.00 (p=0.53) | λ = 0: a ≡ 0, not testable |
| RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 | pbo_eubo | D | 300 | 0.450 | 0.474 | -1.71 (MC) | 0.903 / 0.906 | 0.83 (p=0.33) | λ = 0: a ≡ 0, not testable |
| RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 | pbo_v2_beta1 | D | 300 | 0.507 | 0.505 | +0.10 (z) | 0.793 / 0.799 | 1.03 (p=0.83) | λ = 0: a ≡ 0, not testable |
| RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 300 | 0.510 | 0.516 | -0.28 (z) | 0.730 / 0.761 | 0.75 (p=0.044) | λ = 0: a ≡ 0, not testable |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | bope | O | 300 | 0.450 | 0.461 | -0.95 (MC) | 0.950 / 0.942 | 0.96 (p=0.88) | weight of a: 0.09 (should be 0; LR p = 0.16; logL(g) − logL(g + a) = +41.3) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2 | D | 278 | 0.468 | 0.463 | +0.58 (MC) | 0.975 / 0.978 | 1.24 (p=0.47) | weight of a: 0.94 (should be 1; LR p = 0.25; logL(U) − logL(g∘h only) = +198.1) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2 | O | 22 | 0.409 | 0.401 | +0.41 (MC) | 1.000 / 0.990 | 18.06 (p=0.5) | weight of a: -0.32 (should be 0; LR p = 0.59; logL(g) − logL(g + a) = +34.8) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_beta05 | D | 293 | 0.512 | 0.490 | +0.84 (z) | 0.676 / 0.654 | 1.32 (p=0.24) | weight of a: 1.01 (should be 1; LR p = 0.79; logL(U) − logL(g∘h only) = +194.9) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_beta05 | O | 7 | 0.143 | 0.175 | -0.52 (MC) | 1.000 / 0.968 | 20.00 (p=0.48) | weight of a: -0.52 (should be 0; LR p = 0.63; logL(g) − logL(g + a) = +1.1) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 289 | 0.457 | 0.471 | -0.65 (z) | 0.813 / 0.784 | 0.99 (p=0.94) | weight of a: 0.99 (should be 1; LR p = 0.83; logL(U) − logL(g∘h only) = +295.8) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 11 | 0.455 | 0.504 | -1.02 (MC) | 0.909 / 0.959 | 0.94 (p=0.96) | weight of a: -0.07 (should be 0; LR p = 0.34; logL(g) − logL(g + a) = +22.1) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_eubo | D | 230 | 0.539 | 0.538 | +0.16 (MC) | 0.965 / 0.972 | 0.94 (p=0.81) | weight of a: 1.09 (should be 1; LR p = 0.56; logL(U) − logL(g∘h only) = +202.4) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_eubo | O | 70 | 0.571 | 0.603 | -1.45 (MC) | 0.929 / 0.956 | 0.88 (p=0.71) | weight of a: -0.06 (should be 0; LR p = 0.41; logL(g) − logL(g + a) = +56.0) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_hyp | D | 286 | 0.490 | 0.486 | +0.53 (MC) | 0.976 / 0.978 | 1.19 (p=0.57) | weight of a: 0.96 (should be 1; LR p = 0.42; logL(U) − logL(g∘h only) = +302.7) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_hyp | O | 14 | 0.286 | 0.372 | -1.99 (MC) | 0.929 / 0.970 | 0.63 (p=0.45) | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_interleaved | D | 150 | 0.540 | 0.530 | +1.00 (MC) | 0.980 / 0.975 | 2.73 (p=0.13) | weight of a: 0.97 (should be 1; LR p = 0.54; logL(U) − logL(g∘h only) = +97.3) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_interleaved | O | 150 | 0.540 | 0.551 | -1.33 (MC) | 0.973 / 0.985 | 0.84 (p=0.65) | weight of a: -0.06 (should be 0; LR p = 0.42; logL(g) − logL(g + a) = +100.8) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_maxsd | D | 294 | 0.398 | 0.390 | +1.07 (MC) | 0.980 / 0.974 | 1.39 (p=0.29) | weight of a: 0.99 (should be 1; LR p = 0.79; logL(U) − logL(g∘h only) = +271.3) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_maxsd | O | 6 | 0.667 | 0.710 | -0.41 (MC) | 0.667 / 0.893 | 0.41 (p=0.3) | weight of a: -0.08 (should be 0; LR p = 0.53; logL(g) − logL(g + a) = +14.8) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_offset | D | 150 | 0.480 | 0.488 | -0.72 (MC) | 0.953 / 0.977 | 0.71 (p=0.18) | weight of a: 0.97 (should be 1; LR p = 0.67; logL(U) − logL(g∘h only) = +134.3) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_offset | O | 150 | 0.553 | 0.548 | +0.36 (MC) | 0.960 / 0.959 | 1.05 (p=0.88) | weight of a: -0.07 (should be 0; LR p = 0.17; logL(g) − logL(g + a) = +158.7) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_opt | D | 258 | 0.074 | 0.068 | +0.72 (MC) | 0.973 / 0.980 | 0.89 (p=0.68) | weight of a: 1.15 (should be 1; LR p = 0.18; logL(U) − logL(g∘h only) = +382.5) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_opt | O | 42 | 0.238 | 0.224 | +0.47 (MC) | 1.000 / 0.951 | 20.00 (p=0.031) | weight of a: -0.02 (should be 0; LR p = 0.64; logL(g) − logL(g + a) = +168.0) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_twophase | D | 150 | 0.453 | 0.451 | +0.17 (MC) | 0.980 / 0.975 | 1.35 (p=0.48) | weight of a: 1.01 (should be 1; LR p = 0.75; logL(U) − logL(g∘h only) = +112.8) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_twophase | O | 150 | 0.527 | 0.517 | +0.85 (MC) | 0.953 / 0.972 | 0.78 (p=0.48) | weight of a: -0.12 (should be 0; LR p = 0.04; logL(g) − logL(g + a) = +142.9) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_eubo | D | 300 | 0.557 | 0.536 | +1.77 (MC) | 0.943 / 0.943 | 1.02 (p=0.95) | weight of a: 0.99 (should be 1; LR p = 0.74; logL(U) − logL(g∘h only) = +360.8) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2 | D | 300 | 0.510 | 0.500 | +1.42 (MC) | 0.973 / 0.978 | 1.02 (p=0.96) | weight of a: 1.04 (should be 1; LR p = 0.46; logL(U) − logL(g∘h only) = +434.6) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2_beta05 | D | 300 | 0.493 | 0.493 | +0.00 (z) | 0.682 / 0.706 | 0.88 (p=0.56) | weight of a: 1.08 (should be 1; LR p = 0.13; logL(U) − logL(g∘h only) = +202.5) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2_beta1 | D | 300 | 0.527 | 0.502 | +1.16 (z) | 0.800 / 0.788 | 1.13 (p=0.44) | weight of a: 1.03 (should be 1; LR p = 0.34; logL(U) − logL(g∘h only) = +498.1) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2_eubo | D | 300 | 0.563 | 0.546 | +1.90 (MC) | 0.947 / 0.967 | 0.72 (p=0.12) | weight of a: 0.75 (should be 1; LR p = 0.016; logL(U) − logL(g∘h only) = +115.6) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2_opt | D | 300 | 0.117 | 0.092 | +2.47 (MC) | 0.930 / 0.958 | 0.75 (p=0.19) | weight of a: 0.88 (should be 1; LR p = 0.15; logL(U) − logL(g∘h only) = +238.1) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | sim_design_composite_v2 | D | 300 | 0.480 | 0.467 | +1.56 (MC) | 0.973 / 0.972 | 1.05 (p=0.85) | weight of a: 0.95 (should be 1; LR p = 0.25; logL(U) − logL(g∘h only) = +295.8) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta05 | D | 300 | 0.473 | 0.476 | -0.11 (z) | 0.680 / 0.668 | 1.33 (p=0.19) | weight of a: 1.06 (should be 1; LR p = 0.32; logL(U) − logL(g∘h only) = +167.3) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 300 | 0.510 | 0.492 | +0.82 (z) | 0.750 / 0.746 | 1.09 (p=0.66) | weight of a: 0.98 (should be 1; LR p = 0.63; logL(U) − logL(g∘h only) = +361.9) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | sim_design_composite_v2_opt | D | 300 | 0.083 | 0.070 | +1.74 (MC) | 0.960 / 0.973 | 0.69 (p=0.082) | weight of a: 1.03 (should be 1; LR p = 0.71; logL(U) − logL(g∘h only) = +237.5) |

**Query quality**

| task | method | type | n | foregone (|gap| > 3 s) | median |gap| / s | near-duplicate | repeated pair | comparison designs on a cube vertex |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 | bope | O | 300 | 82 % | 11.9 | 0.0 % | 0 % | – |
| RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 | ours_v2_beta1 | D | 295 | 22 % | 1.0 | 0.0 % | 6 % | 0 % |
| RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 | ours_v2_beta1 | O | 5 | 80 % | 13.6 | 0.0 % | 0 % | – |
| RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 | pbo_eubo | D | 300 | 68 % | 10.1 | 0.0 % | 0 % | 14 % |
| RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 | pbo_v2_beta1 | D | 300 | 26 % | 1.4 | 0.0 % | 12 % | 7 % |
| RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 300 | 22 % | 1.1 | 0.0 % | 7 % | 1 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | bope | O | 300 | 82 % | 11.9 | 0.0 % | 0 % | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2 | D | 278 | 90 % | 15.7 | 0.0 % | 15 % | 3 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2 | O | 22 | 91 % | 8.7 | 0.0 % | 0 % | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_beta05 | D | 293 | 17 % | 0.2 | 0.0 % | 16 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_beta05 | O | 7 | 86 % | 8.8 | 0.0 % | 0 % | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 289 | 35 % | 1.2 | 0.0 % | 9 % | 1 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 11 | 91 % | 8.7 | 0.0 % | 0 % | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_eubo | D | 230 | 87 % | 16.6 | 0.0 % | 18 % | 10 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_eubo | O | 70 | 77 % | 10.6 | 0.0 % | 1 % | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_hyp | D | 286 | 91 % | 15.0 | 0.0 % | 8 % | 7 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_hyp | O | 14 | 79 % | 10.0 | 0.0 % | 0 % | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_interleaved | D | 150 | 92 % | 19.0 | 0.0 % | 15 % | 1 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_interleaved | O | 150 | 93 % | 14.9 | 0.0 % | 0 % | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_maxsd | D | 294 | 89 % | 16.8 | 0.0 % | 11 % | 7 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_maxsd | O | 6 | 67 % | 5.7 | 0.0 % | 0 % | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_offset | D | 150 | 87 % | 13.1 | 0.0 % | 10 % | 3 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_offset | O | 150 | 84 % | 9.7 | 0.0 % | 0 % | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_opt | D | 258 | 93 % | 16.6 | 0.0 % | 0 % | 1 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_opt | O | 42 | 79 % | 9.2 | 0.0 % | 0 % | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_twophase | D | 150 | 89 % | 18.7 | 0.0 % | 19 % | 3 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_twophase | O | 150 | 89 % | 15.2 | 0.0 % | 0 % | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_eubo | D | 300 | 78 % | 19.1 | 0.0 % | 34 % | 63 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2 | D | 300 | 92 % | 14.7 | 0.0 % | 10 % | 13 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2_beta05 | D | 300 | 19 % | 0.3 | 15.0 % | 26 % | 16 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2_beta1 | D | 300 | 34 % | 1.4 | 0.0 % | 12 % | 7 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2_eubo | D | 300 | 84 % | 19.8 | 0.0 % | 10 % | 16 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2_opt | D | 300 | 83 % | 18.8 | 0.0 % | 6 % | 8 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | sim_design_composite_v2 | D | 300 | 89 % | 15.7 | 0.0 % | 13 % | 1 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta05 | D | 300 | 18 % | 0.2 | 0.0 % | 14 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 300 | 33 % | 0.8 | 0.0 % | 14 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | sim_design_composite_v2_opt | D | 300 | 91 % | 18.2 | 0.0 % | 19 % | 15 % |

**Binned reliability, all O-comparisons in the directory**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 513 | 0.001 | 0.000 | -0.59 |
| [0.02, 0.10) | 30 | 0.049 | 0.000 | -1.25 |
| [0.10, 0.30) | 43 | 0.189 | 0.140 | -0.83 |
| [0.30, 0.50) | 45 | 0.407 | 0.400 | -0.09 |
| [0.50, 0.70) | 45 | 0.600 | 0.644 | +0.61 |
| [0.70, 0.90) | 37 | 0.809 | 0.649 | -2.49 |
| [0.90, 0.98) | 31 | 0.953 | 0.968 | +0.39 |
| [0.98, 1.00) | 483 | 0.999 | 0.996 | -2.97 |

**Binned reliability, all D-comparisons in the directory**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 2295 | 0.001 | 0.001 | +0.10 |
| [0.02, 0.10) | 247 | 0.053 | 0.045 | -0.62 |
| [0.10, 0.30) | 400 | 0.197 | 0.250 | +2.69 |
| [0.30, 0.50) | 746 | 0.428 | 0.442 | +0.81 |
| [0.50, 0.70) | 813 | 0.573 | 0.585 | +0.73 |
| [0.70, 0.90) | 325 | 0.804 | 0.806 | +0.09 |
| [0.90, 0.98) | 213 | 0.945 | 0.925 | -1.29 |
| [0.98, 1.00) | 1534 | 0.999 | 0.999 | +0.34 |

## C. Information access and budgets — WARN

- **WARN** RE37/chebyshev/held_back/lam=0/native/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'bope': '40.0', 'ours_v2_beta1': '22.2', 'sim_design_composite_v2_beta1': '19.6'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'bope': '40.0', 'ours_v2': '12.0', 'ours_v2_beta05': '20.2', 'ours_v2_beta1': '19.0', 'ours_v2_eubo': '14.8', 'ours_v2_hyp': '12.0', 'ours_v2_interleaved': '40.0', 'ours_v2_maxsd': '10.6', 'ours_v2_offset': '40.0', 'ours_v2_opt': '13.6', 'ours_v2_twophase': '40.0', 'sim_design_composite_v2': '11.6', 'sim_design_composite_v2_beta05': '20.0', 'sim_design_composite_v2_beta1': '21.2', 'sim_design_composite_v2_opt': '12.2'}); a regret comparison at equal human budget is not at equal simulation budget
- **NA** λ-invariance of methods without design comparisons: no such method was run independently at two values of λ in this directory (5 pair(s) exist but one side is a rescored copy of the other, `derived_from`)
- **PASS** per-run information access, counts and budgets: 0 violation(s) in 130 runs
- **PASS** initial designs identical across methods (and λ) for the same problem/dimension/seed: 5/5 (problem, seed) cells consistent

**Query counts per task and method (mean [min–max] over seeds)**

| task | method | runs | N_S | N_O | N_D |
| --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 | bope | 5 | 40.0 [40–40] | 60.0 [60–60] | 0.0 [0–0] |
| RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 | ours_v2_beta1 | 5 | 22.2 [18–30] | 1.0 [0–2] | 59.0 [58–60] |
| RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 | pbo_eubo | 5 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 | pbo_v2_beta1 | 5 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 5 | 19.6 [18–21] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | bope | 5 | 40.0 [40–40] | 60.0 [60–60] | 0.0 [0–0] |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2 | 5 | 12.0 [10–14] | 4.4 [1–11] | 55.6 [49–59] |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_beta05 | 5 | 20.2 [19–21] | 1.4 [0–2] | 58.6 [58–60] |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 5 | 19.0 [17–23] | 2.2 [0–8] | 57.8 [52–60] |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_eubo | 5 | 14.8 [13–17] | 14.0 [8–25] | 46.0 [35–52] |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_hyp | 5 | 12.0 [10–15] | 2.8 [1–5] | 57.2 [55–59] |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_interleaved | 5 | 40.0 [40–40] | 30.0 [30–30] | 30.0 [30–30] |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_maxsd | 5 | 10.6 [10–12] | 1.2 [0–3] | 58.8 [57–60] |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_offset | 5 | 40.0 [40–40] | 30.0 [30–30] | 30.0 [30–30] |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_opt | 5 | 13.6 [12–15] | 8.4 [4–13] | 51.6 [47–56] |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_twophase | 5 | 40.0 [40–40] | 30.0 [30–30] | 30.0 [30–30] |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_eubo | 5 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2 | 5 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2_beta05 | 5 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2_beta1 | 5 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2_eubo | 5 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2_opt | 5 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | sim_design_composite_v2 | 5 | 11.6 [11–13] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta05 | 5 | 20.0 [16–23] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 5 | 21.2 [18–27] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | sim_design_composite_v2_opt | 5 | 12.2 [11–14] | 0.0 [0–0] | 60.0 [60–60] |

## D. Completeness, balance, mixtures — FAIL

- **FAIL** RE37/chebyshev/held_back/lam=0/native/err=0.3/b60: method(s) run on other tasks of this directory but absent here: ['ours_v2', 'ours_v2_beta05', 'ours_v2_eubo', 'ours_v2_hyp', 'ours_v2_interleaved', 'ours_v2_maxsd', 'ours_v2_offset', 'ours_v2_opt', 'ours_v2_twophase', 'pbo_v2', 'pbo_v2_beta05', 'pbo_v2_eubo', 'pbo_v2_opt', 'sim_design_composite_v2', 'sim_design_composite_v2_beta05', 'sim_design_composite_v2_opt']
- **FAIL** method ours_v2_beta1: logs with 2 different schemas/engines in one directory (mixed code versions)
- **FAIL** method pbo_v2_beta1: logs with 2 different schemas/engines in one directory (mixed code versions)
- **FAIL** method sim_design_composite_v2_beta1: logs with 2 different schemas/engines in one directory (mixed code versions)
- **WARN** 5 log(s) carry `derived_from`: they are rescored copies of other logs, not independent runs (bope on RE37/chebyshev/held_back/lam=0/native/err=0.3/b60: 5); they must not be counted as additional evidence, and checks that compare them with their source are vacuous
- **WARN** mixed engines in one directory: {'pilot': ['bope', 'pbo_eubo'], 'v2': ['ours_v2', 'ours_v2_beta05', 'ours_v2_beta1', 'ours_v2_eubo', 'ours_v2_hyp', 'ours_v2_interleaved', 'ours_v2_maxsd', 'ours_v2_offset', 'ours_v2_opt', 'ours_v2_twophase', 'pbo_v2', 'pbo_v2_beta05', 'pbo_v2_beta1', 'pbo_v2_eubo', 'pbo_v2_opt', 'sim_design_composite_v2', 'sim_design_composite_v2_beta05', 'sim_design_composite_v2_beta1', 'sim_design_composite_v2_opt']}
- **NA** no task list given (--tasks): cells or whole methods/problems that never produced a log cannot be detected, only imbalance among what is present
- **NA** code version (commit/hash of pmpbo) is not in the logs: mixed code versions can only be inferred from schema/engine/config differences. Log files were written over 49 min
- **PASS** 130/130 logs have the full checkpoint sequence
- **PASS** RE37/chebyshev/held_back/lam=0/native/err=0.3/b60: 5 methods, identical seed set (5 seeds) for all
- **PASS** RE37/chebyshev/held_back/lam=1/native/err=0.3/b60: 21 methods, identical seed set (5 seeds) for all
- **PASS** library versions: 1 distinct set(s)
- **PASS** one thread count (1) for all runs

**Seeds present per task and method**

| task | method | n | seeds | missing vs union |
| --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 | bope | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 | ours_v2_beta1 | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 | pbo_eubo | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 | pbo_v2_beta1 | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | bope | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2 | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_beta05 | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_eubo | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_hyp | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_interleaved | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_maxsd | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_offset | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_opt | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_twophase | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_eubo | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2 | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2_beta05 | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2_beta1 | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2_eubo | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2_opt | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | sim_design_composite_v2 | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta05 | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | sim_design_composite_v2_opt | 5 | 0,1,2,3,4 | – |

## E. Model health — WARN

- **WARN** RE37/chebyshev/held_back/lam=0/native/err=0.3/b60: amplitude shrinkage at the final checkpoint for 3 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.32, slope_gh = 0.23; pbo_v2_beta1: slope_U = 0.16; sim_design_composite_v2_beta1: slope_U = 0.36, slope_gh = 0.27
- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.3/b60: amplitude shrinkage at the final checkpoint for 20 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.30; ours_v2: slope_U = 0.33, slope_gh = 0.32, slope_a = 0.30; ours_v2_beta05: slope_U = 0.22, slope_gh = 0.17, slope_a = 0.22; ours_v2_beta1: slope_U = 0.41, slope_gh = 0.36, slope_a = 0.39; ours_v2_eubo: slope_U = 0.30, slope_gh = 0.31, slope_a = 0.25; ours_v2_hyp: slope_U = 0.36, slope_gh = 0.27, slope_a = 0.34; ours_v2_interleaved: slope_U = 0.30, slope_gh = 0.32, slope_a = 0.23; ours_v2_maxsd: slope_U = 0.33, slope_gh = 0.23, slope_a = 0.33; ours_v2_offset: slope_U = 0.34, slope_gh = 0.35, slope_a = 0.33; ours_v2_opt: slope_U = 0.28, slope_gh = 0.25, slope_a = 0.27; ours_v2_twophase: slope_U = 0.32, slope_gh = 0.31, slope_a = 0.29; pbo_v2: slope_U = 0.26; pbo_v2_beta05: slope_U = 0.12; pbo_v2_beta1: slope_U = 0.15; pbo_v2_eubo: slope_U = 0.05; pbo_v2_opt: slope_U = 0.08; sim_design_composite_v2: slope_U = 0.38, slope_gh = 0.29, slope_a = 0.36; sim_design_composite_v2_beta05: slope_U = 0.29, slope_gh = 0.15, slope_a = 0.31; sim_design_composite_v2_beta1: slope_U = 0.44, slope_gh = 0.27, slope_a = 0.47; sim_design_composite_v2_opt: slope_U = 0.21, slope_gh = 0.15, slope_a = 0.22
- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.3/b60: pbo_eubo — final recommendation is an exact cube vertex in 2/5 runs (true optimum is not a vertex: 3/4 coordinates on a bound); its regret is then the regret of a corner (best corner: 0.0249), not evidence of learning
- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.3/b60: pbo_v2 — final recommendation is an exact cube vertex in 2/5 runs (true optimum is not a vertex: 3/4 coordinates on a bound); its regret is then the regret of a corner (best corner: 0.0249), not evidence of learning
- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.3/b60: pbo_v2_opt — final recommendation is an exact cube vertex in 2/5 runs (true optimum is not a vertex: 3/4 coordinates on a bound); its regret is then the regret of a corner (best corner: 0.0249), not evidence of learning
- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.3/b60: sim_design_composite_v2_opt — final recommendation is an exact cube vertex in 2/5 runs (true optimum is not a vertex: 3/4 coordinates on a bound); its regret is then the regret of a corner (best corner: 0.0249), not evidence of learning
- **WARN** RE37/chebyshev/held_back/lam=0/native/err=0.3/b60: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 1/5 seeds and identical recommendations at every checkpoint in 1/5 — the two settings do not differ in effect
- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.3/b60: ours_v2_beta05 and sim_design_composite_v2_beta05 have identical comparison sequences in 1/5 seeds and identical recommendations at every checkpoint in 1/5 — the two settings do not differ in effect
- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.3/b60: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 1/5 seeds and identical recommendations at every checkpoint in 1/5 — the two settings do not differ in effect
- **NA** hyperparameter bounds/priors are not logged: pile-up at the directory-wide extreme is used as a proxy for 'at bound'
- **NA** fields absent from the logs that would make model-health checks direct: `code_version` (commit / content hash of pmpbo); `outcome_ranges` (normalisation ranges lo/hi used by the run); `x_opt` (the cached optimiser, not only u_opt); `hyperparameters` (kernel hyperparameters after every fit, with their bounds/priors); `fit_log` (per-fit convergence flag, iterations, gradient norm); `env` (OMP/MKL thread env, hostname, device)
- **INFO** identical-trajectory test across methods done for every method pair with common seeds
- **PASS** non-finite values: 0 log(s) affected
- **PASS** ours_v2_beta1 (budget 60): query sequences differ across λ in all 5 seed pairs
- **PASS** pbo_eubo (budget 60): query sequences differ across λ in all 5 seed pairs
- **PASS** pbo_v2_beta1 (budget 60): query sequences differ across λ in all 5 seed pairs
- **PASS** sim_design_composite_v2_beta1 (budget 60): query sequences differ across λ in all 5 seed pairs

**Fit status (as logged)**

| method | runs | non-converged fits / run | per human comparison | fit exceptions | other events |
| --- | --- | --- | --- | --- | --- |
| bope | 10 | 0.0 | 0.00 | 0 | – |
| ours_v2 | 5 | 0.0 | 0.00 | 0 | – |
| ours_v2_beta05 | 5 | 0.0 | 0.00 | 0 | – |
| ours_v2_beta1 | 10 | 0.0 | 0.00 | 0 | – |
| ours_v2_eubo | 5 | 0.0 | 0.00 | 0 | – |
| ours_v2_hyp | 5 | 0.0 | 0.00 | 0 | – |
| ours_v2_interleaved | 5 | 0.0 | 0.00 | 0 | – |
| ours_v2_maxsd | 5 | 0.0 | 0.00 | 0 | – |
| ours_v2_offset | 5 | 0.0 | 0.00 | 0 | – |
| ours_v2_opt | 5 | 0.0 | 0.00 | 0 | – |
| ours_v2_twophase | 5 | 0.0 | 0.00 | 0 | – |
| pbo_eubo | 10 | 0.0 | 0.00 | 0 | – |
| pbo_v2 | 5 | 0.0 | 0.00 | 0 | – |
| pbo_v2_beta05 | 5 | 0.0 | 0.00 | 0 | – |
| pbo_v2_beta1 | 10 | 0.0 | 0.00 | 0 | – |
| pbo_v2_eubo | 5 | 0.0 | 0.00 | 0 | – |
| pbo_v2_opt | 5 | 0.0 | 0.00 | 0 | – |
| sim_design_composite_v2 | 5 | 0.0 | 0.00 | 0 | – |
| sim_design_composite_v2_beta05 | 5 | 0.0 | 0.00 | 0 | – |
| sim_design_composite_v2_beta1 | 10 | 0.0 | 0.00 | 0 | – |
| sim_design_composite_v2_opt | 5 | 0.0 | 0.00 | 0 | – |

**Logged hyperparameters (checkpoint diagnostics); pile-up = share within 1 % of the directory-wide min / max**

| hyperparameter | method | n values | min | median | max | at min | at max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ls_a | ours_v2 | 240 | 0.297 | 0.780 | 1.870 | 0 % | 0 % |
| ls_a | ours_v2_beta05 | 240 | 0.297 | 0.829 | 2.425 | 0 % | 0 % |
| ls_a | ours_v2_beta1 | 480 | 0.112 | 0.817 | 3.037 | 0 % | 0 % |
| ls_a | ours_v2_eubo | 240 | 0.099 | 0.704 | 2.300 | 0 % | 0 % |
| ls_a | ours_v2_hyp | 240 | 0.159 | 0.769 | 2.652 | 0 % | 0 % |
| ls_a | ours_v2_interleaved | 240 | 0.166 | 0.643 | 1.491 | 0 % | 0 % |
| ls_a | ours_v2_maxsd | 240 | 0.291 | 0.862 | 2.606 | 0 % | 0 % |
| ls_a | ours_v2_offset | 240 | 0.202 | 0.410 | 1.899 | 0 % | 0 % |
| ls_a | ours_v2_opt | 240 | 0.203 | 0.649 | 2.072 | 0 % | 0 % |
| ls_a | ours_v2_twophase | 240 | 0.163 | 0.410 | 1.721 | 0 % | 0 % |
| ls_a | pbo_v2 | 240 | 0.263 | 0.905 | 2.944 | 0 % | 0 % |
| ls_a | pbo_v2_beta05 | 240 | 0.065 | 0.784 | 2.212 | 0 % | 0 % |
| ls_a | pbo_v2_beta1 | 480 | 0.057 | 0.755 | 3.711 | 0 % | 0 % |
| ls_a | pbo_v2_eubo | 240 | 0.081 | 0.393 | 1.527 | 0 % | 0 % |
| ls_a | pbo_v2_opt | 240 | 0.081 | 0.493 | 2.093 | 0 % | 0 % |
| ls_a | sim_design_composite_v2 | 240 | 0.277 | 0.858 | 2.786 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_beta05 | 240 | 0.152 | 0.794 | 1.831 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_beta1 | 480 | 0.135 | 0.807 | 2.920 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_opt | 240 | 0.221 | 0.626 | 1.915 | 0 % | 0 % |
| rho | ours_v2 | 60 | 0.550 | 0.944 | 1.762 | 0 % | 0 % |
| rho | ours_v2_beta05 | 60 | 0.741 | 1.572 | 3.187 | 0 % | 0 % |
| rho | ours_v2_beta1 | 120 | 0.284 | 1.197 | 3.605 | 0 % | 0 % |
| rho | ours_v2_eubo | 60 | 0.646 | 1.452 | 3.326 | 0 % | 0 % |
| rho | ours_v2_hyp | 60 | 0.505 | 1.123 | 1.921 | 0 % | 0 % |
| rho | ours_v2_interleaved | 60 | 0.301 | 0.741 | 1.446 | 0 % | 0 % |
| rho | ours_v2_maxsd | 60 | 0.569 | 1.429 | 2.833 | 0 % | 0 % |
| rho | ours_v2_opt | 60 | 0.569 | 1.609 | 3.418 | 0 % | 0 % |
| rho | ours_v2_twophase | 60 | 0.419 | 1.000 | 2.540 | 0 % | 0 % |
| rho | sim_design_composite_v2 | 60 | 0.604 | 1.266 | 2.382 | 0 % | 0 % |
| rho | sim_design_composite_v2_beta05 | 60 | 0.986 | 2.053 | 9.350 | 0 % | 2 % |
| rho | sim_design_composite_v2_beta1 | 120 | 0.232 | 1.112 | 6.617 | 1 % | 0 % |
| rho | sim_design_composite_v2_opt | 60 | 0.569 | 1.671 | 3.952 | 0 % | 0 % |
| s2 | ours_v2 | 60 | 3.260 | 8.844 | 16.639 | 0 % | 0 % |
| s2 | ours_v2_beta05 | 60 | 3.308 | 6.611 | 14.819 | 0 % | 0 % |
| s2 | ours_v2_beta1 | 120 | 3.260 | 7.871 | 137.034 | 0 % | 0 % |
| s2 | ours_v2_eubo | 60 | 2.856 | 14.435 | 24.334 | 0 % | 0 % |
| s2 | ours_v2_hyp | 60 | 3.272 | 8.499 | 19.354 | 0 % | 0 % |
| s2 | ours_v2_interleaved | 60 | 2.718 | 10.776 | 17.663 | 0 % | 0 % |
| s2 | ours_v2_maxsd | 60 | 3.371 | 7.230 | 15.330 | 0 % | 0 % |
| s2 | ours_v2_offset | 60 | 4.000 | 4.217 | 10.814 | 0 % | 0 % |
| s2 | ours_v2_opt | 60 | 1.943 | 9.670 | 21.680 | 2 % | 0 % |
| s2 | ours_v2_twophase | 60 | 2.126 | 11.003 | 19.959 | 0 % | 0 % |
| s2 | pbo_v2 | 60 | 3.426 | 10.739 | 21.597 | 0 % | 0 % |
| s2 | pbo_v2_beta05 | 60 | 3.993 | 9.765 | 18.550 | 0 % | 0 % |
| s2 | pbo_v2_beta1 | 120 | 3.009 | 6.595 | 45.504 | 0 % | 0 % |
| s2 | pbo_v2_eubo | 60 | 3.207 | 13.254 | 23.272 | 0 % | 0 % |
| s2 | pbo_v2_opt | 60 | 4.601 | 13.522 | 19.532 | 0 % | 0 % |
| s2 | sim_design_composite_v2 | 60 | 3.371 | 7.612 | 24.122 | 0 % | 0 % |
| s2 | sim_design_composite_v2_beta05 | 60 | 3.523 | 7.107 | 37.879 | 0 % | 0 % |
| s2 | sim_design_composite_v2_beta1 | 120 | 3.368 | 8.270 | 146.390 | 0 % | 1 % |
| s2 | sim_design_composite_v2_opt | 60 | 1.943 | 7.962 | 11.101 | 2 % | 0 % |

**Logged model diagnostics at the final checkpoint (mean over seeds; computed by pmpbo, not re-derived)**

| task | method | slope Û | slope ĝĥ | slope â | corr â | corr Û | corr ĝĥ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 | ours_v2_beta1 | 0.32 | 0.23 | – | – | 0.81 | 0.82 |
| RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 | pbo_eubo | – | – | – | – | 0.51 | – |
| RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 | pbo_v2_beta1 | 0.16 | – | – | – | 0.67 | – |
| RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.36 | 0.27 | – | – | 0.85 | 0.87 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | bope | – | 0.30 | – | – | 0.53 | 0.76 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2 | 0.33 | 0.32 | 0.30 | 0.91 | 0.93 | 0.89 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_beta05 | 0.22 | 0.17 | 0.22 | 0.81 | 0.83 | 0.78 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 0.41 | 0.36 | 0.39 | 0.83 | 0.88 | 0.85 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_eubo | 0.30 | 0.31 | 0.25 | 0.76 | 0.83 | 0.87 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_hyp | 0.36 | 0.27 | 0.34 | 0.91 | 0.94 | 0.84 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_interleaved | 0.30 | 0.32 | 0.23 | 0.77 | 0.89 | 0.96 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_maxsd | 0.33 | 0.23 | 0.33 | 0.86 | 0.94 | 0.90 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_offset | 0.34 | 0.35 | 0.33 | 0.90 | 0.93 | 0.94 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_opt | 0.28 | 0.25 | 0.27 | 0.75 | 0.80 | 0.85 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_twophase | 0.32 | 0.31 | 0.29 | 0.75 | 0.84 | 0.92 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_eubo | – | – | – | – | 0.68 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2 | 0.26 | – | – | – | 0.84 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2_beta05 | 0.12 | – | – | – | 0.61 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2_beta1 | 0.15 | – | – | – | 0.64 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2_eubo | 0.05 | – | – | – | 0.40 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2_opt | 0.08 | – | – | – | 0.55 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | sim_design_composite_v2 | 0.38 | 0.29 | 0.36 | 0.87 | 0.92 | 0.86 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta05 | 0.29 | 0.15 | 0.31 | 0.69 | 0.80 | 0.77 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.44 | 0.27 | 0.47 | 0.76 | 0.83 | 0.75 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | sim_design_composite_v2_opt | 0.21 | 0.15 | 0.22 | 0.74 | 0.75 | 0.70 |

**Recommendations: cube corners and frozen recommendations**

| task | method | runs | final rec on exact vertex | final-rec coords exactly 0/1 | x* coords on bound | compared designs on vertex | frozen over 2nd half | never changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 | bope | 5 | 0/5 | 50 % | 2/4 | – | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 | ours_v2_beta1 | 5 | 0/5 | 50 % | 2/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 | pbo_eubo | 5 | 0/5 | 70 % | 2/4 | 14 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 | pbo_v2_beta1 | 5 | 0/5 | 55 % | 2/4 | 7 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 5 | 0/5 | 50 % | 2/4 | 1 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | bope | 5 | 0/5 | 50 % | 3/4 | – | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2 | 5 | 1/5 | 65 % | 3/4 | 3 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_beta05 | 5 | 0/5 | 75 % | 3/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 5 | 0/5 | 75 % | 3/4 | 1 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_eubo | 5 | 0/5 | 65 % | 3/4 | 10 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_hyp | 5 | 0/5 | 65 % | 3/4 | 7 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_interleaved | 5 | 0/5 | 25 % | 3/4 | 1 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_maxsd | 5 | 0/5 | 60 % | 3/4 | 7 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_offset | 5 | 0/5 | 65 % | 3/4 | 3 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_opt | 5 | 0/5 | 60 % | 3/4 | 1 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_twophase | 5 | 0/5 | 35 % | 3/4 | 3 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_eubo | 5 | 2/5 | 85 % | 3/4 | 63 % | 40 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2 | 5 | 2/5 | 75 % | 3/4 | 13 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2_beta05 | 5 | 1/5 | 75 % | 3/4 | 16 % | 20 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2_beta1 | 5 | 0/5 | 70 % | 3/4 | 7 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2_eubo | 5 | 1/5 | 75 % | 3/4 | 16 % | 20 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2_opt | 5 | 2/5 | 85 % | 3/4 | 8 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | sim_design_composite_v2 | 5 | 0/5 | 60 % | 3/4 | 1 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta05 | 5 | 0/5 | 75 % | 3/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 5 | 0/5 | 75 % | 3/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | sim_design_composite_v2_opt | 5 | 2/5 | 75 % | 3/4 | 15 % | 40 % | 0 % |

**Methods sharing a prefix of identical comparisons (same seed); expected when they share a code path and schedule**

| task | method 1 | method 2 | seeds | mean identical prefix (comparisons) | fully identical | identical recommendations |
| --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 5 | 14.0 | 1 | 1 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2 | ours_v2_beta05 | 5 | 3.6 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2 | ours_v2_beta1 | 5 | 7.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2 | ours_v2_eubo | 5 | 1.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2 | ours_v2_hyp | 5 | 4.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2 | sim_design_composite_v2 | 5 | 4.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2 | sim_design_composite_v2_beta05 | 5 | 2.2 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2 | sim_design_composite_v2_beta1 | 5 | 2.6 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_beta05 | ours_v2_beta1 | 5 | 3.6 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_beta05 | ours_v2_eubo | 5 | 1.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_beta05 | ours_v2_hyp | 5 | 2.2 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_beta05 | sim_design_composite_v2 | 5 | 2.2 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_beta05 | sim_design_composite_v2_beta05 | 5 | 13.4 | 1 | 1 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_beta05 | sim_design_composite_v2_beta1 | 5 | 2.2 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_beta1 | ours_v2_eubo | 5 | 1.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_beta1 | ours_v2_hyp | 5 | 2.6 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_beta1 | sim_design_composite_v2 | 5 | 2.6 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_beta1 | sim_design_composite_v2_beta05 | 5 | 2.2 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 5 | 13.4 | 1 | 1 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_eubo | ours_v2_hyp | 5 | 1.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_eubo | sim_design_composite_v2 | 5 | 1.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_eubo | sim_design_composite_v2_beta05 | 5 | 1.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_eubo | sim_design_composite_v2_beta1 | 5 | 1.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_hyp | sim_design_composite_v2 | 5 | 4.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_hyp | sim_design_composite_v2_beta05 | 5 | 2.2 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_hyp | sim_design_composite_v2_beta1 | 5 | 2.6 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_interleaved | ours_v2_offset | 5 | 1.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_interleaved | ours_v2_twophase | 5 | 1.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_maxsd | sim_design_composite_v2 | 5 | 11.6 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_maxsd | sim_design_composite_v2_beta05 | 5 | 1.8 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_maxsd | sim_design_composite_v2_beta1 | 5 | 4.6 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_offset | ours_v2_twophase | 5 | 8.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | ours_v2_opt | sim_design_composite_v2_opt | 5 | 12.6 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2 | pbo_v2_beta05 | 5 | 3.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2 | pbo_v2_beta1 | 5 | 7.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2 | pbo_v2_eubo | 5 | 1.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2_beta05 | pbo_v2_beta1 | 5 | 3.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2_beta05 | pbo_v2_eubo | 5 | 1.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | pbo_v2_beta1 | pbo_v2_eubo | 5 | 1.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | sim_design_composite_v2 | sim_design_composite_v2_beta05 | 5 | 3.4 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | sim_design_composite_v2 | sim_design_composite_v2_beta1 | 5 | 7.4 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta05 | sim_design_composite_v2_beta1 | 5 | 3.4 | 0 | 0 |

## F. Determinism (reruns) — NA

- **NA** determinism not checked in this invocation (use --rerun K --code-dir DIR)

## G. Statistics (independent recomputation) — PASS

- **INFO** RE37/chebyshev/held_back/lam=1/native/err=0.3/b60: 210 method pairs — paired differences written to the CSV only
- **INFO** statistics written to ../results_v2/native/AUDIT_REPORT_stats.csv (one row per task × method × checkpoint, and per method pair)
- **PASS** independent statistics computed per task for 2 task(s); nothing is pooled across tasks; paired differences use the seed intersection
- **PASS** diff against v2_native_summary.md: 26/26 rows reproduced (n, mean and SE of final regret)

**RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 5 | 0,1,2,3,4 | 0.0028 ± 0.0015 | 0.0016 ± 0.0009 | 0.0013 ± 0.0006 | 0.08 | 0.0006 |
| ours_v2_beta1 | 5 | 0,1,2,3,4 | 0.0099 ± 0.0045 | 0.0075 ± 0.0037 | 0.0031 ± 0.0016 | 0.19 | 0.0015 |
| pbo_eubo | 5 | 0,1,2,3,4 | 0.0093 ± 0.0034 | 0.0131 ± 0.0074 | 0.0112 ± 0.0052 | 0.68 | 0.0083 |
| pbo_v2_beta1 | 5 | 0,1,2,3,4 | 0.0227 ± 0.0058 | 0.0184 ± 0.0041 | 0.0118 ± 0.0049 | 0.72 | 0.0094 |
| sim_design_composite_v2_beta1 | 5 | 0,1,2,3,4 | 0.0166 ± 0.0066 | 0.0049 ± 0.0019 | 0.0049 ± 0.0015 | 0.30 | 0.0047 |

**RE37/chebyshev/held_back/lam=0/native/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 5 | -0.0018 ± 0.0018 | -0.11 | 2/5 |
| bope − pbo_eubo | 5 | -0.0099 ± 0.0056 | -0.60 | 4/5 |
| bope − pbo_v2_beta1 | 5 | -0.0105 ± 0.0051 | -0.64 | 4/5 |
| bope − sim_design_composite_v2_beta1 | 5 | -0.0036 ± 0.0012 | -0.22 | 5/5 |
| ours_v2_beta1 − pbo_eubo | 5 | -0.0081 ± 0.0060 | -0.49 | 3/5 |
| ours_v2_beta1 − pbo_v2_beta1 | 5 | -0.0087 ± 0.0052 | -0.53 | 5/5 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 5 | -0.0018 ± 0.0017 | -0.11 | 3/5 |
| pbo_eubo − pbo_v2_beta1 | 5 | -0.0006 ± 0.0032 | -0.03 | 3/5 |
| pbo_eubo − sim_design_composite_v2_beta1 | 5 | +0.0063 ± 0.0064 | +0.38 | 1/5 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 5 | +0.0069 ± 0.0058 | +0.42 | 1/5 |

**RE37/chebyshev/held_back/lam=1/native/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 5 | 0,1,2,3,4 | 0.0898 ± 0.0030 | 0.0923 ± 0.0032 | 0.0960 ± 0.0022 | 5.84 | 0.0949 |
| ours_v2 | 5 | 0,1,2,3,4 | 0.1125 ± 0.0080 | 0.0815 ± 0.0101 | 0.0545 ± 0.0198 | 3.31 | 0.0411 |
| ours_v2_beta05 | 5 | 0,1,2,3,4 | 0.0019 ± 0.0008 | 0.0001 ± 0.0000 | 0.0004 ± 0.0002 | 0.03 | 0.0002 |
| ours_v2_beta1 | 5 | 0,1,2,3,4 | 0.0338 ± 0.0108 | 0.0016 ± 0.0007 | 0.0010 ± 0.0006 | 0.06 | 0.0008 |
| ours_v2_eubo | 5 | 0,1,2,3,4 | 0.0169 ± 0.0071 | 0.0146 ± 0.0070 | 0.0110 ± 0.0058 | 0.67 | 0.0084 |
| ours_v2_hyp | 5 | 0,1,2,3,4 | 0.1264 ± 0.0215 | 0.0726 ± 0.0101 | 0.0402 ± 0.0177 | 2.45 | 0.0374 |
| ours_v2_interleaved | 5 | 0,1,2,3,4 | 0.2362 ± 0.0356 | 0.1119 ± 0.0335 | 0.1010 ± 0.0311 | 6.14 | 0.1244 |
| ours_v2_maxsd | 5 | 0,1,2,3,4 | 0.0923 ± 0.0158 | 0.0399 ± 0.0204 | 0.0248 ± 0.0094 | 1.51 | 0.0253 |
| ours_v2_offset | 5 | 0,1,2,3,4 | 0.1776 ± 0.0321 | 0.1067 ± 0.0212 | 0.0485 ± 0.0254 | 2.95 | 0.0146 |
| ours_v2_opt | 5 | 0,1,2,3,4 | 0.0369 ± 0.0096 | 0.0140 ± 0.0060 | 0.0144 ± 0.0056 | 0.87 | 0.0101 |
| ours_v2_twophase | 5 | 0,1,2,3,4 | 0.1445 ± 0.0248 | 0.1337 ± 0.0095 | 0.1029 ± 0.0380 | 6.26 | 0.1284 |
| pbo_eubo | 5 | 0,1,2,3,4 | 0.0235 ± 0.0058 | 0.0224 ± 0.0058 | 0.0154 ± 0.0061 | 0.93 | 0.0249 |
| pbo_v2 | 5 | 0,1,2,3,4 | 0.0609 ± 0.0249 | 0.0494 ± 0.0235 | 0.0237 ± 0.0043 | 1.44 | 0.0249 |
| pbo_v2_beta05 | 5 | 0,1,2,3,4 | 0.0244 ± 0.0117 | 0.0216 ± 0.0124 | 0.0218 ± 0.0129 | 1.32 | 0.0055 |
| pbo_v2_beta1 | 5 | 0,1,2,3,4 | 0.0340 ± 0.0100 | 0.0100 ± 0.0053 | 0.0065 ± 0.0040 | 0.40 | 0.0031 |
| pbo_v2_eubo | 5 | 0,1,2,3,4 | 0.0187 ± 0.0075 | 0.0138 ± 0.0062 | 0.0138 ± 0.0062 | 0.84 | 0.0129 |
| pbo_v2_opt | 5 | 0,1,2,3,4 | 0.0268 ± 0.0064 | 0.0261 ± 0.0066 | 0.0263 ± 0.0072 | 1.60 | 0.0264 |
| sim_design_composite_v2 | 5 | 0,1,2,3,4 | 0.0779 ± 0.0163 | 0.0466 ± 0.0182 | 0.0302 ± 0.0124 | 1.84 | 0.0429 |
| sim_design_composite_v2_beta05 | 5 | 0,1,2,3,4 | 0.0027 ± 0.0018 | 0.0011 ± 0.0006 | 0.0008 ± 0.0002 | 0.05 | 0.0008 |
| sim_design_composite_v2_beta1 | 5 | 0,1,2,3,4 | 0.0253 ± 0.0120 | 0.0004 ± 0.0002 | 0.0004 ± 0.0002 | 0.02 | 0.0002 |
| sim_design_composite_v2_opt | 5 | 0,1,2,3,4 | 0.0357 ± 0.0092 | 0.0246 ± 0.0056 | 0.0150 ± 0.0067 | 0.91 | 0.0080 |

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
