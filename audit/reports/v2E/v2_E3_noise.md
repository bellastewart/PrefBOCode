# Audit report — /pscratch/sd/i/istewart/prefbo_runs/v2_E3_noise

Generated 2026-11-30 15:25 by `audit/audit.py` (audit seed 20261130). Logs: 600 runs, 6 task(s). Code dir: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521` (snapshot bdad7f6e3f9c). Wall time 25 s.

## Verdict: **WARN**

| check | status | FAIL | CANNOT AUDIT | WARN | not checkable |
| --- | --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | WARN | 0 | 0 | 11 | 0 |
| B. Simulated human (calibration, orientation, dependence, query quality) | WARN | 0 | 0 | 12 | 0 |
| C. Information access and budgets | WARN | 0 | 0 | 6 | 1 |
| D. Completeness, balance, mixtures | WARN | 0 | 0 | 4 | 0 |
| E. Model health | WARN | 0 | 0 | 18 | 3 |
| F. Determinism (reruns) | NA | 0 | 0 | 0 | 1 |
| G. Statistics (independent recomputation) | WARN | 0 | 0 | 1 | 1 |
| H. Metamorphic tests on the code | NA | 0 | 0 | 0 | 1 |

## A. Ground truth (U, regret, optimum, reference levels) — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.3201, centre 0.0180, BOPE floor 0.3201)
  - bope (0.3157, n = 20): centre, best of 70 random
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120: trivial design nearly optimal — the cube centre has regret 0.67 s (< 1 s): a method can score well on this task without learning anything
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120: 2 method(s) do not beat a trivial reference level in mean final regret (best corner 0.3201, centre 0.0180, BOPE floor 0.3201)
  - bope (0.3157, n = 20): centre, best of 70 random; pbo_eubo (0.0244, n = 20): centre, best of 240 random
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120: trivial design nearly optimal — the cube centre has regret 0.29 s (< 1 s): a method can score well on this task without learning anything
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120: 5 method(s) do not beat a trivial reference level in mean final regret (best corner 0.3201, centre 0.0180, BOPE floor 0.3201)
  - bope (0.3197, n = 20): centre, best of 70 random; ours_v2_beta1 (0.0229, n = 20): centre, best of 263 random; pbo_eubo (0.0432, n = 20): centre, best of 240 random; pbo_v2_beta1 (0.0429, n = 20): centre, best of 240 random; sim_design_composite_v2_beta1 (0.0204, n = 20): centre, best of 262 random
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120: near-deterministic human — sd(U)/s = 16.1, range(U)/s = 101, random pairs answered against the true order 2.4 % of the time; latent variance 259 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1406, centre 0.1084, BOPE floor 0.1486)
  - bope (0.1499, n = 20): centre, best of 70 random, best corner
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120: near-deterministic human — sd(U)/s = 8.2, range(U)/s = 52, random pairs answered against the true order 4.7 % of the time; latent variance 68 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1406, centre 0.1084, BOPE floor 0.1486)
  - bope (0.1481, n = 20): centre, best of 70 random, best corner
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120: boundary optimum — 1/4 coordinates of x* on a bound; best cube corner has regret 3.8 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120: 2 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1406, centre 0.1084, BOPE floor 0.1486)
  - bope (0.1491, n = 20): centre, best of 70 random, best corner; pbo_eubo (0.0277, n = 20): best of 240 random
- **INFO** recomputed: U at 14400 recommendations (max |diff| 1.1e-16), 14400 regrets (max 1.4e-16), 15261 simulation outputs (max 0.0e+00), 0 oracle values (max 0.0e+00)
- PASS × 68 (e.g. RE33: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00))

**Reference levels per task (regret in U units and in noise scales s; all from the audit's own optimum)**

| task | s | sd(U)/s | BT error, random pairs | x* coords on bound | BOPE floor | best corner | centre |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | 0.01349 | 7.6 | 5.6 % | 0/4 | 0.3201 (23.7 s) | 0.3201 (23.7 s) | 0.0180 (1 s) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | 0.02696 | 3.8 | 10.7 % | 0/4 | 0.3201 (11.9 s) | 0.3201 (11.9 s) | 0.0180 (1 s) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | 0.06243 | 1.6 | 21.0 % | 0/4 | 0.3201 (5.1 s) | 0.3201 (5.1 s) | 0.0180 (0 s) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | 0.00843 | 16.1 | 2.4 % | 1/4 | 0.1486 (17.6 s) | 0.1406 (16.7 s) | 0.1084 (13 s) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | 0.01644 | 8.2 | 4.7 % | 1/4 | 0.1486 (9.0 s) | 0.1406 (8.5 s) | 0.1084 (7 s) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | 0.03744 | 3.6 | 10.3 % | 1/4 | 0.1486 (4.0 s) | 0.1406 (3.8 s) | 0.1084 (3 s) |

**Methods against the reference levels (design count N = N_S + 2 N_D; 'seeds below' = seeds whose final regret is below the level)**

| task | method | seeds | mean final regret | N | E[best of N random] | seeds below best corner | seeds below BOPE floor | levels NOT beaten in mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | bope | 20 | 0.3157 | 70 | 0.0223 | 1/20 | 1/20 | centre, best of 70 random |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | ours_v2_beta1 | 20 | 0.0031 | 258 | 0.0115 | 20/20 | 20/20 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | pbo_eubo | 20 | 0.0060 | 240 | 0.0119 | 20/20 | 20/20 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | pbo_v2_beta1 | 20 | 0.0040 | 240 | 0.0119 | 20/20 | 20/20 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | sim_design_composite_v2_beta1 | 20 | 0.0035 | 267 | 0.0113 | 20/20 | 20/20 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | bope | 20 | 0.3157 | 70 | 0.0223 | 1/20 | 1/20 | centre, best of 70 random |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | ours_v2_beta1 | 20 | 0.0065 | 260 | 0.0114 | 20/20 | 20/20 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | pbo_eubo | 20 | 0.0244 | 240 | 0.0119 | 20/20 | 20/20 | centre, best of 240 random |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | pbo_v2_beta1 | 20 | 0.0072 | 240 | 0.0119 | 20/20 | 20/20 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | sim_design_composite_v2_beta1 | 20 | 0.0052 | 266 | 0.0113 | 20/20 | 20/20 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | bope | 20 | 0.3197 | 70 | 0.0223 | 1/20 | 1/20 | centre, best of 70 random |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | ours_v2_beta1 | 20 | 0.0229 | 263 | 0.0113 | 20/20 | 20/20 | centre, best of 263 random |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | pbo_eubo | 20 | 0.0432 | 240 | 0.0119 | 20/20 | 20/20 | centre, best of 240 random |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | pbo_v2_beta1 | 20 | 0.0429 | 240 | 0.0119 | 20/20 | 20/20 | centre, best of 240 random |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | sim_design_composite_v2_beta1 | 20 | 0.0204 | 262 | 0.0114 | 20/20 | 20/20 | centre, best of 262 random |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | bope | 20 | 0.1499 | 70 | 0.0278 | 1/20 | 7/20 | centre, best of 70 random, best corner |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | ours_v2_beta1 | 20 | 0.0016 | 263 | 0.0146 | 20/20 | 20/20 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | pbo_eubo | 20 | 0.0096 | 240 | 0.0152 | 20/20 | 20/20 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | pbo_v2_beta1 | 20 | 0.0009 | 240 | 0.0152 | 20/20 | 20/20 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | sim_design_composite_v2_beta1 | 20 | 0.0008 | 271 | 0.0144 | 20/20 | 20/20 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | bope | 20 | 0.1481 | 70 | 0.0278 | 4/20 | 10/20 | centre, best of 70 random, best corner |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | ours_v2_beta1 | 20 | 0.0022 | 260 | 0.0146 | 20/20 | 20/20 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | pbo_eubo | 20 | 0.0119 | 240 | 0.0152 | 20/20 | 20/20 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | pbo_v2_beta1 | 20 | 0.0018 | 240 | 0.0152 | 20/20 | 20/20 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | sim_design_composite_v2_beta1 | 20 | 0.0033 | 272 | 0.0143 | 20/20 | 20/20 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | bope | 20 | 0.1491 | 70 | 0.0278 | 2/20 | 7/20 | centre, best of 70 random, best corner |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | ours_v2_beta1 | 20 | 0.0127 | 268 | 0.0144 | 20/20 | 20/20 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | pbo_eubo | 20 | 0.0277 | 240 | 0.0152 | 20/20 | 20/20 | best of 240 random |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | pbo_v2_beta1 | 20 | 0.0093 | 240 | 0.0152 | 20/20 | 20/20 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | sim_design_composite_v2_beta1 | 20 | 0.0100 | 271 | 0.0144 | 20/20 | 20/20 | – |

## B. Simulated human (calibration, orientation, dependence, query quality) — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120: ours_v2_beta1 [D] 20 % of pairs repeat an earlier pair of the same run
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120: ours_v2_beta1 [O] 37 % of pairs repeat an earlier pair of the same run
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120: sim_design_composite_v2_beta1 [D] 22 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120: sim_design_composite_v2_beta1 [D] 23 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120: sim_design_composite_v2_beta1 [D] 21 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120: ours_v2_beta1 [D] 20 % of pairs repeat an earlier pair of the same run
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 97 % (median |gap| 34.3 s); ours_v2_beta1 [O] 90 % (median |gap| 10.5 s); pbo_eubo [D] 62 % (median |gap| 11.9 s)
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120: for 2 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 89 % (median |gap| 17.0 s); ours_v2_beta1 [O] 52 % (median |gap| 3.6 s)
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 68 % (median |gap| 6.4 s)
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 90 % (median |gap| 28.6 s); ours_v2_beta1 [O] 89 % (median |gap| 19.6 s); pbo_eubo [D] 83 % (median |gap| 55.5 s)
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 83 % (median |gap| 14.4 s); ours_v2_beta1 [O] 90 % (median |gap| 10.1 s); pbo_eubo [D] 69 % (median |gap| 21.0 s)
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120: for 2 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 59 % (median |gap| 4.6 s); pbo_eubo [D] 61 % (median |gap| 7.3 s)
- PASS × 38 (e.g. RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120: bope [O] n = 2400: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.25, agreement 0.994 vs expected 0.995, scale multiplier 0.96))
- **PASS** all O-comparisons pooled (n = 14819, 2400 independent human draws (seed × comparison index) shared across runs): cluster-robust z = +0.91, p = 0.364 (naive z assuming independent runs: +1.20)
- **PASS** all D-comparisons pooled (n = 57181, 2400 independent human draws (seed × comparison index) shared across runs): cluster-robust z = +1.89, p = 0.0582 (naive z assuming independent runs: +7.10)

**Simulated human: calibration, orientation, dependence (per task, method, query type)**

| task | method | type | n | observed P(first) | expected | z | agreement with true order (obs / exp) | fitted 1/s multiplier | dependence on a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | bope | O | 2400 | 0.507 | 0.506 | +0.25 (MC) | 0.994 / 0.995 | 0.96 (p=0.75) | weight of a: 0.05 (should be 0; LR p = 0.19; logL(g) − logL(g + a) = +3050.4) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | ours_v2_beta1 | D | 2290 | 0.520 | 0.494 | +2.94 (z) | 0.720 / 0.708 | 1.06 (p=0.43) | weight of a: 1.00 (should be 1; LR p = 0.98; logL(U) − logL(g∘h only) = +2858.0) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | ours_v2_beta1 | O | 110 | 0.418 | 0.421 | -0.25 (MC) | 0.964 / 0.977 | 0.73 (p=0.44) | weight of a: 0.10 (should be 0; LR p = 0.17; logL(g) − logL(g + a) = +108.0) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | pbo_eubo | D | 2400 | 0.504 | 0.498 | +1.04 (z) | 0.877 / 0.865 | 1.21 (p=0.027) | weight of a: 1.04 (should be 1; LR p = 0.066; logL(U) − logL(g∘h only) = +2872.0) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | pbo_v2_beta1 | D | 2400 | 0.515 | 0.506 | +0.98 (z) | 0.727 / 0.730 | 0.99 (p=0.9) | weight of a: 1.00 (should be 1; LR p = 0.95; logL(U) − logL(g∘h only) = +3905.7) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | sim_design_composite_v2_beta1 | D | 2400 | 0.507 | 0.498 | +1.06 (z) | 0.736 / 0.728 | 0.96 (p=0.53) | weight of a: 0.99 (should be 1; LR p = 0.61; logL(U) − logL(g∘h only) = +3967.6) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | bope | O | 2400 | 0.502 | 0.499 | +0.95 (z) | 0.980 / 0.977 | 1.17 (p=0.12) | weight of a: -0.02 (should be 0; LR p = 0.53; logL(g) − logL(g + a) = +1411.4) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | ours_v2_beta1 | D | 2337 | 0.519 | 0.497 | +2.49 (z) | 0.684 / 0.681 | 1.05 (p=0.43) | weight of a: 0.98 (should be 1; LR p = 0.28; logL(U) − logL(g∘h only) = +1376.1) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | ours_v2_beta1 | O | 63 | 0.476 | 0.448 | +0.69 (MC) | 0.794 / 0.826 | 0.82 (p=0.61) | weight of a: 0.04 (should be 0; LR p = 0.48; logL(g) − logL(g + a) = +89.5) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | pbo_eubo | D | 2400 | 0.507 | 0.512 | -0.63 (z) | 0.824 / 0.819 | 1.01 (p=0.88) | weight of a: 0.97 (should be 1; LR p = 0.41; logL(U) − logL(g∘h only) = +1073.0) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | pbo_v2_beta1 | D | 2400 | 0.505 | 0.492 | +1.49 (z) | 0.700 / 0.707 | 0.92 (p=0.12) | weight of a: 0.99 (should be 1; LR p = 0.44; logL(U) − logL(g∘h only) = +1924.2) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | sim_design_composite_v2_beta1 | D | 2400 | 0.506 | 0.498 | +0.90 (z) | 0.686 / 0.687 | 1.02 (p=0.75) | weight of a: 0.97 (should be 1; LR p = 0.17; logL(U) − logL(g∘h only) = +1784.5) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | bope | O | 2400 | 0.504 | 0.506 | -0.35 (z) | 0.913 / 0.898 | 1.09 (p=0.23) | weight of a: -0.11 (should be 0; LR p = 0.0079; logL(g) − logL(g + a) = +916.4) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | ours_v2_beta1 | D | 2349 | 0.514 | 0.501 | +1.32 (z) | 0.636 / 0.644 | 1.02 (p=0.74) | weight of a: 0.98 (should be 1; LR p = 0.55; logL(U) − logL(g∘h only) = +471.4) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | ours_v2_beta1 | O | 51 | 0.431 | 0.420 | +0.24 (MC) | 0.843 / 0.823 | 0.85 (p=0.58) | weight of a: 0.28 (should be 0; LR p = 0.11; logL(g) − logL(g + a) = +14.0) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | pbo_eubo | D | 2400 | 0.522 | 0.509 | +1.59 (z) | 0.704 / 0.710 | 1.01 (p=0.92) | weight of a: 1.00 (should be 1; LR p = 0.95; logL(U) − logL(g∘h only) = +470.2) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | pbo_v2_beta1 | D | 2400 | 0.520 | 0.496 | +2.62 (z) | 0.638 / 0.650 | 0.98 (p=0.74) | weight of a: 1.05 (should be 1; LR p = 0.1; logL(U) − logL(g∘h only) = +679.9) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | sim_design_composite_v2_beta1 | D | 2400 | 0.509 | 0.497 | +1.23 (z) | 0.640 / 0.642 | 1.06 (p=0.37) | weight of a: 0.99 (should be 1; LR p = 0.86; logL(U) − logL(g∘h only) = +507.9) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | bope | O | 2400 | 0.501 | 0.502 | -0.28 (z) | 0.967 / 0.969 | 1.03 (p=0.83) | weight of a: 0.03 (should be 0; LR p = 0.13; logL(g) − logL(g + a) = +924.0) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | ours_v2_beta1 | D | 2338 | 0.530 | 0.513 | +1.97 (z) | 0.708 / 0.704 | 1.02 (p=0.82) | weight of a: 1.03 (should be 1; LR p = 0.31; logL(U) − logL(g∘h only) = +852.2) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | ours_v2_beta1 | O | 62 | 0.516 | 0.511 | +0.35 (MC) | 0.984 / 0.980 | 1.68 (p=0.43) | weight of a: 0.02 (should be 0; LR p = 0.82; logL(g) − logL(g + a) = +66.8) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | pbo_eubo | D | 2400 | 0.514 | 0.515 | -0.30 (z) | 0.954 / 0.952 | 1.03 (p=0.78) | weight of a: 0.95 (should be 1; LR p = 0.45; logL(U) − logL(g∘h only) = +228.7) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | pbo_v2_beta1 | D | 2400 | 0.517 | 0.513 | +0.47 (z) | 0.712 / 0.721 | 1.02 (p=0.78) | weight of a: 0.99 (should be 1; LR p = 0.66; logL(U) − logL(g∘h only) = +841.6) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | sim_design_composite_v2_beta1 | D | 2400 | 0.524 | 0.508 | +1.95 (z) | 0.715 / 0.710 | 1.08 (p=0.3) | weight of a: 1.01 (should be 1; LR p = 0.82; logL(U) − logL(g∘h only) = +801.9) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | bope | O | 2400 | 0.498 | 0.496 | +0.58 (z) | 0.945 / 0.943 | 1.06 (p=0.59) | weight of a: -0.02 (should be 0; LR p = 0.54; logL(g) − logL(g + a) = +598.3) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | ours_v2_beta1 | D | 2328 | 0.527 | 0.508 | +2.22 (z) | 0.671 / 0.682 | 1.02 (p=0.81) | weight of a: 0.99 (should be 1; LR p = 0.73; logL(U) − logL(g∘h only) = +410.6) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | ours_v2_beta1 | O | 72 | 0.542 | 0.537 | +0.29 (MC) | 1.000 / 0.968 | 20.00 (p=0.026) | weight of a: -0.09 (should be 0; LR p = 0.56; logL(g) − logL(g + a) = +17.8) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | pbo_eubo | D | 2400 | 0.519 | 0.510 | +1.81 (z) | 0.902 / 0.901 | 1.05 (p=0.55) | weight of a: 0.98 (should be 1; LR p = 0.79; logL(U) − logL(g∘h only) = +155.2) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | pbo_v2_beta1 | D | 2400 | 0.532 | 0.515 | +1.99 (z) | 0.701 / 0.703 | 1.00 (p=0.95) | weight of a: 0.94 (should be 1; LR p = 0.16; logL(U) − logL(g∘h only) = +404.1) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | sim_design_composite_v2_beta1 | D | 2400 | 0.514 | 0.500 | +1.72 (z) | 0.727 / 0.710 | 1.08 (p=0.3) | weight of a: 1.03 (should be 1; LR p = 0.5; logL(U) − logL(g∘h only) = +550.4) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | bope | O | 2400 | 0.512 | 0.506 | +1.06 (z) | 0.860 / 0.854 | 1.00 (p=0.98) | weight of a: 0.03 (should be 0; LR p = 0.46; logL(g) − logL(g + a) = +345.4) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | ours_v2_beta1 | D | 2339 | 0.516 | 0.506 | +1.12 (z) | 0.639 / 0.639 | 1.14 (p=0.071) | weight of a: 0.99 (should be 1; LR p = 0.84; logL(U) − logL(g∘h only) = +160.9) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | ours_v2_beta1 | O | 61 | 0.590 | 0.508 | +1.88 (MC) | 0.754 / 0.801 | 0.88 (p=0.67) | weight of a: -0.01 (should be 0; LR p = 0.97; logL(g) − logL(g + a) = +8.9) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | pbo_eubo | D | 2400 | 0.500 | 0.501 | -0.09 (z) | 0.865 / 0.861 | 1.23 (p=0.012) | weight of a: 1.13 (should be 1; LR p = 0.18; logL(U) − logL(g∘h only) = +140.9) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | pbo_v2_beta1 | D | 2400 | 0.528 | 0.516 | +1.36 (z) | 0.678 / 0.658 | 1.15 (p=0.042) | weight of a: 1.07 (should be 1; LR p = 0.24; logL(U) − logL(g∘h only) = +208.9) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | sim_design_composite_v2_beta1 | D | 2400 | 0.517 | 0.498 | +2.10 (z) | 0.677 / 0.675 | 0.98 (p=0.79) | weight of a: 0.92 (should be 1; LR p = 0.16; logL(U) − logL(g∘h only) = +194.9) |

**Query quality**

| task | method | type | n | foregone (|gap| > 3 s) | median |gap| / s | near-duplicate | repeated pair | comparison designs on a cube vertex |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | bope | O | 2400 | 97 % | 34.3 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | ours_v2_beta1 | D | 2290 | 25 % | 0.5 | 0.0 % | 20 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | ours_v2_beta1 | O | 110 | 90 % | 10.5 | 0.0 % | 37 % | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | pbo_eubo | D | 2400 | 62 % | 11.9 | 0.0 % | 0 % | 10 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | pbo_v2_beta1 | D | 2400 | 25 % | 0.7 | 0.0 % | 13 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | sim_design_composite_v2_beta1 | D | 2400 | 28 % | 0.6 | 0.0 % | 22 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | bope | O | 2400 | 89 % | 17.0 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | ours_v2_beta1 | D | 2337 | 15 % | 0.4 | 0.0 % | 17 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | ours_v2_beta1 | O | 63 | 52 % | 3.6 | 0.0 % | 11 % | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | pbo_eubo | D | 2400 | 50 % | 2.8 | 0.0 % | 0 % | 5 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | pbo_v2_beta1 | D | 2400 | 18 % | 0.6 | 0.0 % | 10 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | sim_design_composite_v2_beta1 | D | 2400 | 17 % | 0.4 | 0.0 % | 18 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | bope | O | 2400 | 68 % | 6.4 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | ours_v2_beta1 | D | 2349 | 5 % | 0.4 | 0.0 % | 15 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | ours_v2_beta1 | O | 51 | 45 % | 2.4 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | pbo_eubo | D | 2400 | 22 % | 0.6 | 0.0 % | 0 % | 4 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | pbo_v2_beta1 | D | 2400 | 5 % | 0.4 | 0.0 % | 13 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | sim_design_composite_v2_beta1 | D | 2400 | 6 % | 0.3 | 0.0 % | 14 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | bope | O | 2400 | 90 % | 28.6 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | ours_v2_beta1 | D | 2338 | 23 % | 0.5 | 0.0 % | 20 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | ours_v2_beta1 | O | 62 | 89 % | 19.6 | 0.0 % | 13 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | pbo_eubo | D | 2400 | 83 % | 55.5 | 0.0 % | 0 % | 15 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | pbo_v2_beta1 | D | 2400 | 24 % | 0.6 | 0.0 % | 14 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | sim_design_composite_v2_beta1 | D | 2400 | 26 % | 0.5 | 0.0 % | 23 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | bope | O | 2400 | 83 % | 14.4 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | ours_v2_beta1 | D | 2328 | 16 % | 0.4 | 0.0 % | 16 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | ours_v2_beta1 | O | 72 | 90 % | 10.1 | 0.0 % | 6 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | pbo_eubo | D | 2400 | 69 % | 21.0 | 0.0 % | 0 % | 15 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | pbo_v2_beta1 | D | 2400 | 18 % | 0.5 | 0.0 % | 16 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | sim_design_composite_v2_beta1 | D | 2400 | 25 % | 0.5 | 0.0 % | 21 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | bope | O | 2400 | 59 % | 4.6 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | ours_v2_beta1 | D | 2339 | 9 % | 0.3 | 0.0 % | 20 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | ours_v2_beta1 | O | 61 | 44 % | 2.2 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | pbo_eubo | D | 2400 | 61 % | 7.3 | 0.0 % | 0 % | 14 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | pbo_v2_beta1 | D | 2400 | 11 % | 0.4 | 0.0 % | 14 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | sim_design_composite_v2_beta1 | D | 2400 | 14 % | 0.4 | 0.0 % | 19 % | 0 % |

**Binned reliability, all O-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 5792 | 0.001 | 0.001 | +0.79 |
| [0.02, 0.10) | 306 | 0.052 | 0.036 | -1.24 |
| [0.10, 0.30) | 454 | 0.211 | 0.214 | +0.15 |
| [0.30, 0.50) | 841 | 0.407 | 0.396 | -0.67 |
| [0.50, 0.70) | 840 | 0.592 | 0.627 | +2.12 |
| [0.70, 0.90) | 433 | 0.792 | 0.824 | +1.67 |
| [0.90, 0.98) | 287 | 0.948 | 0.937 | -0.83 |
| [0.98, 1.00) | 5866 | 0.999 | 0.999 | -0.17 |

**Binned reliability, all D-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 6820 | 0.002 | 0.001 | -0.61 |
| [0.02, 0.10) | 1838 | 0.056 | 0.051 | -1.01 |
| [0.10, 0.30) | 3831 | 0.210 | 0.207 | -0.40 |
| [0.30, 0.50) | 15841 | 0.430 | 0.451 | +5.21 |
| [0.50, 0.70) | 15944 | 0.570 | 0.592 | +5.71 |
| [0.70, 0.90) | 3776 | 0.792 | 0.795 | +0.57 |
| [0.90, 0.98) | 1844 | 0.945 | 0.947 | +0.31 |
| [0.98, 1.00) | 7287 | 0.998 | 0.999 | +1.86 |

## C. Information access and budgets — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120: simulation counts differ across simulator-based methods (mean N_S: {'bope': '70.0', 'ours_v2_beta1': '28.9', 'sim_design_composite_v2_beta1': '26.9'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120: simulation counts differ across simulator-based methods (mean N_S: {'bope': '70.0', 'ours_v2_beta1': '26.6', 'sim_design_composite_v2_beta1': '26.4'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120: simulation counts differ across simulator-based methods (mean N_S: {'bope': '70.0', 'ours_v2_beta1': '27.9', 'sim_design_composite_v2_beta1': '21.9'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120: simulation counts differ across simulator-based methods (mean N_S: {'bope': '70.0', 'ours_v2_beta1': '29.4', 'sim_design_composite_v2_beta1': '30.7'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120: simulation counts differ across simulator-based methods (mean N_S: {'bope': '70.0', 'ours_v2_beta1': '27.5', 'sim_design_composite_v2_beta1': '31.7'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120: simulation counts differ across simulator-based methods (mean N_S: {'bope': '70.0', 'ours_v2_beta1': '33.6', 'sim_design_composite_v2_beta1': '31.4'}); a regret comparison at equal human budget is not at equal simulation budget
- **NA** λ-invariance of methods without design comparisons: no such method was run independently at two values of λ in this directory
- **PASS** per-run information access, counts and budgets: 0 violation(s) in 600 runs
- **PASS** initial designs identical across methods (and λ) for the same problem/dimension/seed: 40/40 (problem, seed) cells consistent

**Query counts per task and method (mean [min–max] over seeds)**

| task | method | runs | N_S | N_O | N_D |
| --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | bope | 20 | 70.0 [70–70] | 120.0 [120–120] | 0.0 [0–0] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | ours_v2_beta1 | 20 | 28.9 [17–70] | 5.5 [0–74] | 114.5 [46–120] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 120.0 [120–120] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 120.0 [120–120] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | sim_design_composite_v2_beta1 | 20 | 26.9 [15–70] | 0.0 [0–0] | 120.0 [120–120] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | bope | 20 | 70.0 [70–70] | 120.0 [120–120] | 0.0 [0–0] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | ours_v2_beta1 | 20 | 26.6 [15–39] | 3.1 [0–16] | 116.8 [104–120] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 120.0 [120–120] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 120.0 [120–120] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | sim_design_composite_v2_beta1 | 20 | 26.4 [13–70] | 0.0 [0–0] | 120.0 [120–120] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | bope | 20 | 70.0 [70–70] | 120.0 [120–120] | 0.0 [0–0] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | ours_v2_beta1 | 20 | 27.9 [16–70] | 2.5 [0–9] | 117.5 [111–120] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 120.0 [120–120] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 120.0 [120–120] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | sim_design_composite_v2_beta1 | 20 | 21.9 [13–29] | 0.0 [0–0] | 120.0 [120–120] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | bope | 20 | 70.0 [70–70] | 120.0 [120–120] | 0.0 [0–0] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | ours_v2_beta1 | 20 | 29.4 [18–70] | 3.1 [0–16] | 116.9 [104–120] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 120.0 [120–120] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 120.0 [120–120] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | sim_design_composite_v2_beta1 | 20 | 30.7 [17–70] | 0.0 [0–0] | 120.0 [120–120] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | bope | 20 | 70.0 [70–70] | 120.0 [120–120] | 0.0 [0–0] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | ours_v2_beta1 | 20 | 27.5 [17–70] | 3.6 [0–26] | 116.4 [94–120] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 120.0 [120–120] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 120.0 [120–120] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | sim_design_composite_v2_beta1 | 20 | 31.7 [20–70] | 0.0 [0–0] | 120.0 [120–120] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | bope | 20 | 70.0 [70–70] | 120.0 [120–120] | 0.0 [0–0] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | ours_v2_beta1 | 20 | 33.6 [18–70] | 3.0 [0–12] | 117.0 [108–120] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 120.0 [120–120] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 120.0 [120–120] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | sim_design_composite_v2_beta1 | 20 | 31.4 [17–70] | 0.0 [0–0] | 120.0 [120–120] |

## D. Completeness, balance, mixtures — WARN

- **WARN** mixed engines in one directory: {'pilot': ['bope', 'pbo_eubo'], 'v2': ['ours_v2_beta1', 'pbo_v2_beta1', 'sim_design_composite_v2_beta1']}
- **WARN** run options vary within the directory: {'target_err': ['0.2', '0.3', '0.4']}
- **WARN** RE33/chebyshev/bump: 3 different noise scales s in one directory ([0.013489798294254464, 0.02696442768630616, 0.062425475908011736]): regret/s is not comparable across them
- **WARN** RE37/chebyshev/bump: 3 different noise scales s in one directory ([0.008429630845142462, 0.016444728277104706, 0.037439179984751304]): regret/s is not comparable across them
- **PASS** 600/600 logs have the full checkpoint sequence
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120: 5 methods, identical seed set (20 seeds) for all
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120: 5 methods, identical seed set (20 seeds) for all
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120: 5 methods, identical seed set (20 seeds) for all
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120: 5 methods, identical seed set (20 seeds) for all
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120: 5 methods, identical seed set (20 seeds) for all
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120: 5 methods, identical seed set (20 seeds) for all
- **PASS** all 600 runs of the task list (lines for this directory) have a log
- **PASS** library versions: 1 distinct set(s)
- **PASS** one thread count (1) for all runs
- **PASS** one code version for all logs: 584c521550c7dbea (written over 26 min)

**Seeds present per task and method**

| task | method | n | seeds | missing vs union |
| --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |

## E. Model health — WARN

- **WARN** pbo_eubo: fit exceptions 1, other fit events {'map_failed': 1}
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120: amplitude shrinkage at the final checkpoint for 4 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.18; ours_v2_beta1: slope_gh = 0.24; pbo_v2_beta1: slope_U = 0.39; sim_design_composite_v2_beta1: slope_gh = 0.19, slope_a = 0.45
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120: amplitude shrinkage at the final checkpoint for 2 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.35; sim_design_composite_v2_beta1: slope_gh = 0.44
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120: amplitude shrinkage at the final checkpoint for 1 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - sim_design_composite_v2_beta1: slope_gh = 0.50
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120: amplitude shrinkage at the final checkpoint for 4 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.16; ours_v2_beta1: slope_U = 0.27, slope_gh = 0.18, slope_a = 0.32; pbo_v2_beta1: slope_U = 0.18; sim_design_composite_v2_beta1: slope_U = 0.31, slope_gh = 0.22, slope_a = 0.38
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120: amplitude shrinkage at the final checkpoint for 4 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.31; ours_v2_beta1: slope_U = 0.43, slope_gh = 0.33; pbo_v2_beta1: slope_U = 0.32; sim_design_composite_v2_beta1: slope_gh = 0.32
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120: bope — final recommendation is an exact cube vertex in 19/20 runs (true optimum is not a vertex: 0/4 coordinates on a bound); its regret is then the regret of a corner (best corner: 0.3201), not evidence of learning
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120: bope — recommendation frozen (bit-identical) over the second half of the run in 95 % of runs
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120: bope — final recommendation is an exact cube vertex in 19/20 runs (true optimum is not a vertex: 0/4 coordinates on a bound); its regret is then the regret of a corner (best corner: 0.3201), not evidence of learning
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120: bope — recommendation frozen (bit-identical) over the second half of the run in 90 % of runs
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120: bope — final recommendation is an exact cube vertex in 19/20 runs (true optimum is not a vertex: 0/4 coordinates on a bound); its regret is then the regret of a corner (best corner: 0.3201), not evidence of learning
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120: bope — recommendation frozen (bit-identical) over the second half of the run in 80 % of runs
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 4/20 seeds and identical recommendations at every checkpoint in 4/20 — the two settings do not differ in effect
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 2/20 seeds and identical recommendations at every checkpoint in 2/20 — the two settings do not differ in effect
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 2/20 seeds and identical recommendations at every checkpoint in 2/20 — the two settings do not differ in effect
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 3/20 seeds and identical recommendations at every checkpoint in 3/20 — the two settings do not differ in effect
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 4/20 seeds and identical recommendations at every checkpoint in 4/20 — the two settings do not differ in effect
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 3/20 seeds and identical recommendations at every checkpoint in 3/20 — the two settings do not differ in effect
- **NA** hyperparameter bounds/priors are not logged: pile-up at the directory-wide extreme is used as a proxy for 'at bound'
- **NA** identical-queries-across-λ: only one λ per method in this directory
- **NA** fields absent from the logs that would make model-health checks direct: `hyperparameters` (kernel hyperparameters after every fit, with their bounds/priors); `fit_log` (per-fit convergence flag, iterations, gradient norm); `env` (OMP/MKL thread env, hostname, device)
- **INFO** identical-trajectory test across methods done for every method pair with common seeds
- **PASS** non-finite values: 0 log(s) affected

**Fit status (as logged)**

| method | runs | non-converged fits / run | per human comparison | fit exceptions | other events |
| --- | --- | --- | --- | --- | --- |
| bope | 120 | 0.0 | 0.00 | 0 | – |
| ours_v2_beta1 | 120 | 0.0 | 0.00 | 0 | – |
| pbo_eubo | 120 | 0.0 | 0.00 | 1 | {'map_failed': 1} |
| pbo_v2_beta1 | 120 | 0.0 | 0.00 | 0 | – |
| sim_design_composite_v2_beta1 | 120 | 0.1 | 0.00 | 0 | – |

**Logged hyperparameters (checkpoint diagnostics); pile-up = share within 1 % of the directory-wide min / max**

| hyperparameter | method | n values | min | median | max | at min | at max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ls_a | ours_v2_beta1 | 11520 | 0.051 | 0.591 | 3.624 | 0 % | 0 % |
| ls_a | pbo_v2_beta1 | 11520 | 0.073 | 0.577 | 7.571 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_beta1 | 11520 | 0.060 | 0.589 | 5.731 | 0 % | 0 % |
| rho | ours_v2_beta1 | 2880 | 0.200 | 1.400 | 37.267 | 0 % | 0 % |
| rho | sim_design_composite_v2_beta1 | 2880 | 0.200 | 1.429 | 58.281 | 0 % | 0 % |
| s2 | ours_v2_beta1 | 2880 | 1.398 | 15.965 | 995.519 | 0 % | 0 % |
| s2 | pbo_v2_beta1 | 2880 | 1.875 | 15.355 | 1000.000 | 0 % | 0 % |
| s2 | sim_design_composite_v2_beta1 | 2880 | 1.266 | 13.607 | 903.800 | 0 % | 0 % |

**Logged model diagnostics at the final checkpoint (mean over seeds; computed by pmpbo, not re-derived)**

| task | method | slope Û | slope ĝĥ | slope â | corr â | corr Û | corr ĝĥ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | bope | – | 0.18 | – | – | 0.14 | 0.75 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | ours_v2_beta1 | 1.00 | 0.24 | 0.56 | 0.51 | 0.81 | 0.65 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | pbo_eubo | – | – | – | – | 0.62 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | pbo_v2_beta1 | 0.39 | – | – | – | 0.79 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | sim_design_composite_v2_beta1 | 0.78 | 0.19 | 0.45 | 0.49 | 0.79 | 0.59 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | bope | – | 0.35 | – | – | 0.16 | 0.75 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | ours_v2_beta1 | 1.37 | 0.54 | 0.74 | 0.49 | 0.73 | 0.71 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | pbo_eubo | – | – | – | – | 0.55 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | pbo_v2_beta1 | 0.55 | – | – | – | 0.75 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | sim_design_composite_v2_beta1 | 1.47 | 0.44 | 0.70 | 0.47 | 0.79 | 0.58 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | bope | – | 0.68 | – | – | 0.18 | 0.78 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | ours_v2_beta1 | 1.63 | 0.77 | 1.04 | 0.43 | 0.62 | 0.60 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | pbo_eubo | – | – | – | – | 0.49 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | pbo_v2_beta1 | 1.03 | – | – | – | 0.62 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | sim_design_composite_v2_beta1 | 1.58 | 0.50 | 0.75 | 0.40 | 0.68 | 0.51 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | bope | – | 0.16 | – | – | 0.63 | 0.73 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | ours_v2_beta1 | 0.27 | 0.18 | 0.32 | 0.75 | 0.84 | 0.79 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | pbo_eubo | – | – | – | – | 0.66 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | pbo_v2_beta1 | 0.18 | – | – | – | 0.85 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | sim_design_composite_v2_beta1 | 0.31 | 0.22 | 0.38 | 0.80 | 0.86 | 0.81 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | bope | – | 0.31 | – | – | 0.62 | 0.73 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | ours_v2_beta1 | 0.43 | 0.33 | 0.53 | 0.73 | 0.82 | 0.82 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | pbo_eubo | – | – | – | – | 0.63 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | pbo_v2_beta1 | 0.32 | – | – | – | 0.82 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | sim_design_composite_v2_beta1 | 0.53 | 0.32 | 0.68 | 0.75 | 0.84 | 0.82 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | bope | – | 0.62 | – | – | 0.67 | 0.78 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | ours_v2_beta1 | 0.99 | 0.92 | 1.03 | 0.67 | 0.79 | 0.76 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | pbo_eubo | – | – | – | – | 0.61 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | pbo_v2_beta1 | 0.61 | – | – | – | 0.81 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | sim_design_composite_v2_beta1 | 0.73 | 0.55 | 0.83 | 0.73 | 0.81 | 0.72 |

**Recommendations: cube corners and frozen recommendations**

| task | method | runs | final rec on exact vertex | final-rec coords exactly 0/1 | x* coords on bound | compared designs on vertex | frozen over 2nd half | never changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | bope | 20 | 19/20 | 99 % | 0/4 | – | 95 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | ours_v2_beta1 | 20 | 0/20 | 0 % | 0/4 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | pbo_eubo | 20 | 0/20 | 0 % | 0/4 | 10 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | pbo_v2_beta1 | 20 | 0/20 | 0 % | 0/4 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | sim_design_composite_v2_beta1 | 20 | 0/20 | 0 % | 0/4 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | bope | 20 | 19/20 | 99 % | 0/4 | – | 90 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | ours_v2_beta1 | 20 | 0/20 | 0 % | 0/4 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | pbo_eubo | 20 | 0/20 | 5 % | 0/4 | 5 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | pbo_v2_beta1 | 20 | 0/20 | 0 % | 0/4 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | sim_design_composite_v2_beta1 | 20 | 0/20 | 0 % | 0/4 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | bope | 20 | 19/20 | 99 % | 0/4 | – | 80 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | ours_v2_beta1 | 20 | 0/20 | 2 % | 0/4 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | pbo_eubo | 20 | 0/20 | 5 % | 0/4 | 4 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | pbo_v2_beta1 | 20 | 0/20 | 9 % | 0/4 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | sim_design_composite_v2_beta1 | 20 | 0/20 | 1 % | 0/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | bope | 20 | 0/20 | 59 % | 1/4 | – | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | ours_v2_beta1 | 20 | 0/20 | 20 % | 1/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | pbo_eubo | 20 | 0/20 | 29 % | 1/4 | 15 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | pbo_v2_beta1 | 20 | 0/20 | 22 % | 1/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | sim_design_composite_v2_beta1 | 20 | 0/20 | 16 % | 1/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | bope | 20 | 0/20 | 57 % | 1/4 | – | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | ours_v2_beta1 | 20 | 0/20 | 20 % | 1/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | pbo_eubo | 20 | 0/20 | 25 % | 1/4 | 15 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | pbo_v2_beta1 | 20 | 0/20 | 21 % | 1/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | sim_design_composite_v2_beta1 | 20 | 0/20 | 21 % | 1/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | bope | 20 | 0/20 | 52 % | 1/4 | – | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | ours_v2_beta1 | 20 | 0/20 | 24 % | 1/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | pbo_eubo | 20 | 0/20 | 22 % | 1/4 | 14 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | pbo_v2_beta1 | 20 | 0/20 | 22 % | 1/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | sim_design_composite_v2_beta1 | 20 | 0/20 | 24 % | 1/4 | 0 % | 0 % | 0 % |

**Methods sharing a prefix of identical comparisons (same seed); expected when they share a code path and schedule**

| task | method 1 | method 2 | seeds | mean identical prefix (comparisons) | fully identical | identical recommendations |
| --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 30.7 | 4 | 4 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 21.6 | 2 | 2 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 20.3 | 2 | 2 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 24.4 | 3 | 3 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 25.4 | 4 | 4 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 21.8 | 3 | 3 |

## F. Determinism (reruns) — NA

- **NA** determinism not checked in this invocation (use --rerun K --code-dir DIR)

## G. Statistics (independent recomputation) — WARN

- **WARN** 6 different tasks in this directory share λ = 1 (RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120; RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120; RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120; RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120; RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120; RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120): a summary or figure keyed by (λ, method) would overwrite or pool runs of different tasks — check the project's summary with --diff-summary
- **NA** no project summary given (--diff-summary FILE): the audit's tables were not diffed against the project's
- **INFO** statistics written to reports/v2E/v2_E3_noise_stats.csv (one row per task × method × checkpoint, and per method pair)
- **PASS** independent statistics computed per task for 6 task(s); nothing is pooled across tasks; paired differences use the seed intersection

**RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 — regret (mean ± SE over seeds), s = 0.01349**

| method | n | seeds | @40 | @80 | final @120 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.3158 ± 0.0043 | 0.3157 ± 0.0043 | 0.3157 ± 0.0044 | 23.40 | 0.3201 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0128 ± 0.0048 | 0.0025 ± 0.0006 | 0.0031 ± 0.0007 | 0.23 | 0.0020 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0117 ± 0.0043 | 0.0068 ± 0.0012 | 0.0060 ± 0.0009 | 0.45 | 0.0055 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0303 ± 0.0081 | 0.0050 ± 0.0009 | 0.0040 ± 0.0009 | 0.30 | 0.0023 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0162 ± 0.0064 | 0.0084 ± 0.0044 | 0.0035 ± 0.0010 | 0.26 | 0.0024 |

**RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 20 | +0.3126 ± 0.0044 | +23.17 | 0/20 |
| bope − pbo_eubo | 20 | +0.3097 ± 0.0045 | +22.96 | 0/20 |
| bope − pbo_v2_beta1 | 20 | +0.3117 ± 0.0045 | +23.11 | 0/20 |
| bope − sim_design_composite_v2_beta1 | 20 | +0.3122 ± 0.0044 | +23.14 | 0/20 |
| ours_v2_beta1 − pbo_eubo | 20 | -0.0029 ± 0.0009 | -0.22 | 16/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | -0.0009 ± 0.0012 | -0.07 | 12/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0004 ± 0.0013 | -0.03 | 10/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | +0.0020 ± 0.0012 | +0.15 | 6/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | +0.0025 ± 0.0011 | +0.18 | 5/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0004 ± 0.0014 | +0.03 | 10/20 |

**RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 — regret (mean ± SE over seeds), s = 0.02696**

| method | n | seeds | @40 | @80 | final @120 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.3158 ± 0.0043 | 0.3157 ± 0.0043 | 0.3157 ± 0.0044 | 11.71 | 0.3201 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0299 ± 0.0062 | 0.0067 ± 0.0019 | 0.0065 ± 0.0015 | 0.24 | 0.0047 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0339 ± 0.0061 | 0.0310 ± 0.0057 | 0.0244 ± 0.0048 | 0.91 | 0.0173 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0478 ± 0.0134 | 0.0079 ± 0.0013 | 0.0072 ± 0.0012 | 0.27 | 0.0061 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0221 ± 0.0050 | 0.0061 ± 0.0007 | 0.0052 ± 0.0007 | 0.19 | 0.0047 |

**RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 20 | +0.3092 ± 0.0044 | +11.47 | 0/20 |
| bope − pbo_eubo | 20 | +0.2913 ± 0.0064 | +10.80 | 0/20 |
| bope − pbo_v2_beta1 | 20 | +0.3085 ± 0.0052 | +11.44 | 0/20 |
| bope − sim_design_composite_v2_beta1 | 20 | +0.3105 ± 0.0044 | +11.52 | 0/20 |
| ours_v2_beta1 − pbo_eubo | 20 | -0.0179 ± 0.0054 | -0.66 | 16/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | -0.0007 ± 0.0019 | -0.03 | 11/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0013 ± 0.0018 | +0.05 | 10/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | +0.0172 ± 0.0052 | +0.64 | 5/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | +0.0192 ± 0.0050 | +0.71 | 5/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0020 ± 0.0014 | +0.08 | 6/20 |

**RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 — regret (mean ± SE over seeds), s = 0.06243**

| method | n | seeds | @40 | @80 | final @120 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.3122 ± 0.0058 | 0.3121 ± 0.0059 | 0.3197 ± 0.0003 | 5.12 | 0.3201 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0723 ± 0.0130 | 0.0339 ± 0.0084 | 0.0229 ± 0.0037 | 0.37 | 0.0203 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0601 ± 0.0132 | 0.0527 ± 0.0100 | 0.0432 ± 0.0098 | 0.69 | 0.0257 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0837 ± 0.0139 | 0.0519 ± 0.0133 | 0.0429 ± 0.0098 | 0.69 | 0.0232 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0438 ± 0.0061 | 0.0183 ± 0.0025 | 0.0204 ± 0.0063 | 0.33 | 0.0132 |

**RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 20 | +0.2969 ± 0.0037 | +4.76 | 0/20 |
| bope − pbo_eubo | 20 | +0.2765 ± 0.0098 | +4.43 | 0/20 |
| bope − pbo_v2_beta1 | 20 | +0.2769 ± 0.0097 | +4.44 | 0/20 |
| bope − sim_design_composite_v2_beta1 | 20 | +0.2994 ± 0.0063 | +4.80 | 0/20 |
| ours_v2_beta1 − pbo_eubo | 20 | -0.0203 ± 0.0099 | -0.33 | 14/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | -0.0200 ± 0.0105 | -0.32 | 11/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0025 ± 0.0063 | +0.04 | 7/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | +0.0003 ± 0.0139 | +0.01 | 10/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | +0.0228 ± 0.0112 | +0.37 | 7/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0225 ± 0.0093 | +0.36 | 7/20 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 — regret (mean ± SE over seeds), s = 0.00843**

| method | n | seeds | @40 | @80 | final @120 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.1478 ± 0.0015 | 0.1499 ± 0.0014 | 0.1499 ± 0.0012 | 17.79 | 0.1528 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0049 ± 0.0017 | 0.0014 ± 0.0003 | 0.0016 ± 0.0006 | 0.19 | 0.0006 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0117 ± 0.0031 | 0.0113 ± 0.0029 | 0.0096 ± 0.0025 | 1.14 | 0.0049 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0040 ± 0.0009 | 0.0010 ± 0.0002 | 0.0009 ± 0.0001 | 0.10 | 0.0007 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0038 ± 0.0017 | 0.0011 ± 0.0002 | 0.0008 ± 0.0002 | 0.10 | 0.0005 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.2/b120 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 20 | +0.1483 ± 0.0016 | +17.59 | 0/20 |
| bope − pbo_eubo | 20 | +0.1404 ± 0.0029 | +16.65 | 0/20 |
| bope − pbo_v2_beta1 | 20 | +0.1491 ± 0.0013 | +17.68 | 0/20 |
| bope − sim_design_composite_v2_beta1 | 20 | +0.1491 ± 0.0013 | +17.69 | 0/20 |
| ours_v2_beta1 − pbo_eubo | 20 | -0.0080 ± 0.0027 | -0.95 | 17/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | +0.0007 ± 0.0007 | +0.09 | 10/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0008 ± 0.0007 | +0.09 | 7/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | +0.0087 ± 0.0025 | +1.03 | 2/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | +0.0087 ± 0.0026 | +1.04 | 2/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0000 ± 0.0003 | +0.00 | 10/20 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @40 | @80 | final @120 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.1492 ± 0.0014 | 0.1480 ± 0.0015 | 0.1481 ± 0.0015 | 9.01 | 0.1479 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0082 ± 0.0022 | 0.0024 ± 0.0004 | 0.0022 ± 0.0004 | 0.14 | 0.0018 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0194 ± 0.0046 | 0.0145 ± 0.0041 | 0.0119 ± 0.0040 | 0.72 | 0.0046 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0140 ± 0.0029 | 0.0044 ± 0.0014 | 0.0018 ± 0.0003 | 0.11 | 0.0015 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0108 ± 0.0028 | 0.0030 ± 0.0009 | 0.0033 ± 0.0009 | 0.20 | 0.0016 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b120 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 20 | +0.1459 ± 0.0015 | +8.87 | 0/20 |
| bope − pbo_eubo | 20 | +0.1363 ± 0.0043 | +8.29 | 0/20 |
| bope − pbo_v2_beta1 | 20 | +0.1464 ± 0.0016 | +8.90 | 0/20 |
| bope − sim_design_composite_v2_beta1 | 20 | +0.1449 ± 0.0016 | +8.81 | 0/20 |
| ours_v2_beta1 − pbo_eubo | 20 | -0.0096 ± 0.0041 | -0.59 | 17/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | +0.0005 ± 0.0004 | +0.03 | 8/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0010 ± 0.0009 | -0.06 | 7/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | +0.0101 ± 0.0041 | +0.61 | 2/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | +0.0086 ± 0.0043 | +0.52 | 6/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0015 ± 0.0009 | -0.09 | 11/20 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 — regret (mean ± SE over seeds), s = 0.03744**

| method | n | seeds | @40 | @80 | final @120 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.1385 ± 0.0111 | 0.1338 ± 0.0102 | 0.1491 ± 0.0042 | 3.98 | 0.1544 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0248 ± 0.0038 | 0.0138 ± 0.0030 | 0.0127 ± 0.0030 | 0.34 | 0.0069 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0339 ± 0.0057 | 0.0277 ± 0.0054 | 0.0277 ± 0.0059 | 0.74 | 0.0125 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0250 ± 0.0043 | 0.0134 ± 0.0029 | 0.0093 ± 0.0025 | 0.25 | 0.0051 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0195 ± 0.0047 | 0.0144 ± 0.0032 | 0.0100 ± 0.0025 | 0.27 | 0.0067 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.4/b120 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 20 | +0.1364 ± 0.0049 | +3.64 | 0/20 |
| bope − pbo_eubo | 20 | +0.1214 ± 0.0066 | +3.24 | 0/20 |
| bope − pbo_v2_beta1 | 20 | +0.1398 ± 0.0046 | +3.74 | 0/20 |
| bope − sim_design_composite_v2_beta1 | 20 | +0.1391 ± 0.0049 | +3.71 | 0/20 |
| ours_v2_beta1 − pbo_eubo | 20 | -0.0150 ± 0.0069 | -0.40 | 16/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | +0.0034 ± 0.0028 | +0.09 | 8/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0027 ± 0.0033 | +0.07 | 8/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | +0.0185 ± 0.0062 | +0.49 | 3/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | +0.0177 ± 0.0060 | +0.47 | 3/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0008 ± 0.0034 | -0.02 | 10/20 |

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
