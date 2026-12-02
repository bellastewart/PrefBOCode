# Audit report — /pscratch/sd/i/istewart/prefbo_runs/suite_lift_NS10d

Generated 2026-11-30 16:18 by `audit/audit.py` (audit seed 20261130). Logs: 120 runs, 6 task(s). Code dir: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521_suite` (snapshot bdad7f6e3f9c). Wall time 148 s.

## Verdict: **WARN**

| check | status | FAIL | CANNOT AUDIT | WARN | not checkable |
| --- | --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | WARN | 0 | 0 | 10 | 5 |
| B. Simulated human (calibration, orientation, dependence, query quality) | WARN | 0 | 0 | 5 | 0 |
| C. Information access and budgets | WARN | 0 | 0 | 6 | 1 |
| D. Completeness, balance, mixtures | WARN | 0 | 0 | 3 | 1 |
| E. Model health | WARN | 0 | 0 | 8 | 3 |
| F. Determinism (reruns) | PASS | 0 | 0 | 0 | 0 |
| G. Statistics (independent recomputation) | PASS | 0 | 0 | 0 | 1 |
| H. Metamorphic tests on the code | NA | 0 | 0 | 0 | 1 |

## A. Ground truth (U, regret, optimum, reference levels) — WARN

- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100: boundary optimum — 13/20 coordinates of x* on a bound; best cube corner has regret 16.1 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100: near-deterministic human — sd(U)/s = 15.3, range(U)/s = 97, random pairs answered against the true order 2.7 % of the time; latent variance 234 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100: boundary optimum — 5/10 coordinates of x* on a bound; best cube corner has regret 16.9 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100: near-deterministic human — sd(U)/s = 17.2, range(U)/s = 104, random pairs answered against the true order 2.3 % of the time; latent variance 296 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100: near-deterministic human — sd(U)/s = 21.6, range(U)/s = 128, random pairs answered against the true order 1.9 % of the time; latent variance 467 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100: boundary optimum — 15/20 coordinates of x* on a bound; best cube corner has regret 13.1 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100: near-deterministic human — sd(U)/s = 12.3, range(U)/s = 76, random pairs answered against the true order 3.3 % of the time; latent variance 151 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100: boundary optimum — 7/10 coordinates of x* on a bound; best cube corner has regret 13.1 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100: near-deterministic human — sd(U)/s = 12.6, range(U)/s = 82, random pairs answered against the true order 3.2 % of the time; latent variance 158 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100: near-deterministic human — sd(U)/s = 15.5, range(U)/s = 96, random pairs answered against the true order 2.6 % of the time; latent variance 241 must be representable by every preference model (check output-scale priors/bounds)
- **NA** the lift matrix is not in the logs (field to add: `lift_matrix`)
- **NA** RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **INFO** recomputed: U at 1200 recommendations (max |diff| 2.2e-16), 1200 regrets (max 2.2e-16), 14557 simulation outputs (max 1.1e-16), 0 oracle values (max 0.0e+00)
- PASS × 72 (e.g. RE37: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00))

**Reference levels per task (regret in U units and in noise scales s; all from the audit's own optimum)**

| task | s | sd(U)/s | BT error, random pairs | x* coords on bound | BOPE floor | best corner | centre |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | 0.01644 | 15.3 | 2.7 % | 13/20 | 0.1605 (9.8 s) (set-valued argmax; group-constant representative) | 0.2642 (16.1 s) (upper bound) | 0.2110 (13 s) |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | 0.01644 | 17.2 | 2.3 % | 5/10 | 0.1641 (10.0 s) (set-valued argmax; group-constant representative) | 0.2780 (16.9 s) | 0.2097 (13 s) |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | 0.01644 | 21.6 | 1.9 % | 1/4 | 0.1644 (10.0 s) | 0.3306 (20.1 s) | 0.2027 (12 s) |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | 0.01254 | 12.3 | 3.3 % | 15/20 | 0.1256 (10.0 s) (set-valued argmax; group-constant representative) | 0.1647 (13.1 s) (upper bound) | 0.1644 (13 s) |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | 0.01254 | 12.6 | 3.2 % | 7/10 | 0.1252 (10.0 s) (set-valued argmax; group-constant representative) | 0.1649 (13.1 s) | 0.1632 (13 s) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | 0.01254 | 15.5 | 2.6 % | 2/7 | 0.1253 (10.0 s) | 0.1916 (15.3 s) | 0.1517 (12 s) |

**Methods against the reference levels (design count N = N_S + 2 N_D; 'seeds below' = seeds whose final regret is below the level)**

| task | method | seeds | mean final regret | N | E[best of N random] | seeds below best corner | seeds below BOPE floor | levels NOT beaten in mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0241 | 380 | 0.0747 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0.0246 | 401 | 0.0741 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0144 | 290 | 0.0525 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0.0126 | 302 | 0.0520 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0040 | 248 | 0.0202 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0.0027 | 246 | 0.0203 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0552 | 387 | 0.0816 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0.0495 | 400 | 0.0813 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0140 | 293 | 0.0769 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0.0218 | 310 | 0.0763 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0077 | 269 | 0.0474 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0.0092 | 272 | 0.0473 | 10/10 | 10/10 | – |

## B. Simulated human (calibration, orientation, dependence, query quality) — WARN

- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1 [O] 86 % (median |gap| 6.6 s)
- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1 [O] 92 % (median |gap| 8.9 s)
- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1 [O] 100 % (median |gap| 14.8 s)
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1 [O] 62 % (median |gap| 3.5 s)
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1 [O] 61 % (median |gap| 5.1 s)
- PASS × 20 (e.g. RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100: ours_v2_beta1 [D] n = 899: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +1.62, agreement 0.804 vs expected 0.814, scale multiplier 1.03))
- **PASS** all O-comparisons pooled (n = 293, 186 independent human draws (seed × comparison index) shared across runs): cluster-robust z = +0.20, p = 0.843 (naive z assuming independent runs: +0.19)
- **PASS** all D-comparisons pooled (n = 11707, 1000 independent human draws (seed × comparison index) shared across runs): cluster-robust z = +0.71, p = 0.479 (naive z assuming independent runs: +1.90)

**Simulated human: calibration, orientation, dependence (per task, method, query type)**

| task | method | type | n | observed P(first) | expected | z | agreement with true order (obs / exp) | fitted 1/s multiplier | dependence on a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | ours_v2_beta1 | D | 899 | 0.528 | 0.510 | +1.62 (z) | 0.804 / 0.814 | 1.03 (p=0.74) | weight of a: 1.01 (should be 1; LR p = 0.88; logL(U) − logL(g∘h only) = +438.3) |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | ours_v2_beta1 | O | 101 | 0.525 | 0.523 | +0.13 (MC) | 0.970 / 0.963 | 0.99 (p=0.97) | weight of a: -0.04 (should be 0; LR p = 0.11; logL(g) − logL(g + a) = +242.4) |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 0.540 | 0.526 | +1.22 (z) | 0.800 / 0.801 | 1.11 (p=0.24) | weight of a: 1.12 (should be 1; LR p = 0.061; logL(U) − logL(g∘h only) = +483.3) |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | ours_v2_beta1 | D | 948 | 0.519 | 0.517 | +0.17 (z) | 0.793 / 0.792 | 1.16 (p=0.11) | weight of a: 1.03 (should be 1; LR p = 0.6; logL(U) − logL(g∘h only) = +496.5) |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | ours_v2_beta1 | O | 52 | 0.481 | 0.477 | +0.21 (MC) | 1.000 / 0.984 | 20.00 (p=0.18) | weight of a: 0.09 (should be 0; LR p = 0.48; logL(g) − logL(g + a) = +25.0) |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 0.488 | 0.490 | -0.13 (z) | 0.779 / 0.780 | 1.02 (p=0.83) | weight of a: 0.99 (should be 1; LR p = 0.83; logL(U) − logL(g∘h only) = +504.3) |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1 | D | 985 | 0.522 | 0.514 | +0.62 (z) | 0.717 / 0.725 | 0.93 (p=0.51) | weight of a: 0.93 (should be 1; LR p = 0.2; logL(U) − logL(g∘h only) = +380.9) |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1 | O | 15 | 0.333 | 0.335 | -0.15 (MC) | 1.000 / 0.999 | 17.65 (p=0.83) | weight of a: 10.00 (should be 0; LR p = 0.83; logL(g) − logL(g + a) = -0.0) |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 0.526 | 0.522 | +0.36 (z) | 0.755 / 0.759 | 0.95 (p=0.63) | weight of a: 1.07 (should be 1; LR p = 0.21; logL(U) − logL(g∘h only) = +461.1) |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v2_beta1 | D | 935 | 0.536 | 0.521 | +1.28 (z) | 0.816 / 0.798 | 1.10 (p=0.26) | weight of a: 1.03 (should be 1; LR p = 0.74; logL(U) − logL(g∘h only) = +376.7) |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v2_beta1 | O | 65 | 0.446 | 0.454 | -0.21 (MC) | 0.908 / 0.872 | 1.07 (p=0.79) | weight of a: 0.00 (should be 0; LR p = 0.98; logL(g) − logL(g + a) = +255.8) |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 0.535 | 0.524 | +1.02 (z) | 0.795 / 0.807 | 0.96 (p=0.64) | weight of a: 1.03 (should be 1; LR p = 0.68; logL(U) − logL(g∘h only) = +408.9) |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v2_beta1 | D | 958 | 0.547 | 0.541 | +0.51 (z) | 0.795 / 0.810 | 0.90 (p=0.21) | weight of a: 0.96 (should be 1; LR p = 0.45; logL(U) − logL(g∘h only) = +467.0) |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v2_beta1 | O | 42 | 0.548 | 0.497 | +1.24 (MC) | 0.952 / 0.907 | 1.90 (p=0.12) | weight of a: 0.02 (should be 0; LR p = 0.64; logL(g) − logL(g + a) = +101.8) |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 0.529 | 0.528 | +0.09 (z) | 0.796 / 0.805 | 1.04 (p=0.66) | weight of a: 1.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +527.0) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | D | 982 | 0.533 | 0.526 | +0.57 (z) | 0.782 / 0.780 | 1.01 (p=0.89) | weight of a: 1.00 (should be 1; LR p = 0.99; logL(U) − logL(g∘h only) = +519.7) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | O | 18 | 0.333 | 0.406 | -1.16 (MC) | 0.944 / 0.888 | 1.80 (p=0.53) | weight of a: -0.01 (should be 0; LR p = 0.8; logL(g) − logL(g + a) = +42.8) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 0.508 | 0.514 | -0.55 (z) | 0.768 / 0.779 | 0.93 (p=0.4) | weight of a: 1.08 (should be 1; LR p = 0.19; logL(U) − logL(g∘h only) = +486.3) |

**Query quality**

| task | method | type | n | foregone (|gap| > 3 s) | median |gap| / s | near-duplicate | repeated pair | comparison designs on a cube vertex |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | ours_v2_beta1 | D | 899 | 38 % | 1.8 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | ours_v2_beta1 | O | 101 | 86 % | 6.6 | 0.0 % | 1 % | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 37 % | 1.5 | 0.0 % | 1 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | ours_v2_beta1 | D | 948 | 35 % | 1.3 | 0.0 % | 4 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | ours_v2_beta1 | O | 52 | 92 % | 8.9 | 0.0 % | 4 % | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 34 % | 1.3 | 0.0 % | 6 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1 | D | 985 | 26 % | 0.6 | 0.0 % | 18 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1 | O | 15 | 100 % | 14.8 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 33 % | 0.9 | 0.0 % | 20 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v2_beta1 | D | 935 | 35 % | 1.5 | 0.0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v2_beta1 | O | 65 | 42 % | 2.7 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 34 % | 1.5 | 0.0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v2_beta1 | D | 958 | 36 % | 1.6 | 0.0 % | 5 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v2_beta1 | O | 42 | 62 % | 3.5 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 37 % | 1.5 | 0.0 % | 6 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | D | 982 | 33 % | 1.2 | 0.0 % | 8 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | O | 18 | 61 % | 5.1 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 35 % | 1.2 | 0.0 % | 9 % | 0 % |

**Binned reliability, all O-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 101 | 0.003 | 0.000 | -0.57 |
| [0.02, 0.10) | 26 | 0.057 | 0.038 | -0.41 |
| [0.10, 0.30) | 13 | 0.174 | 0.077 | -0.94 |
| [0.30, 0.50) | 10 | 0.396 | 0.300 | -0.63 |
| [0.50, 0.70) | 17 | 0.603 | 0.765 | +1.37 |
| [0.70, 0.90) | 14 | 0.805 | 0.857 | +0.49 |
| [0.90, 0.98) | 19 | 0.947 | 0.947 | +0.01 |
| [0.98, 1.00) | 93 | 0.997 | 1.000 | +0.49 |

**Binned reliability, all D-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 1509 | 0.002 | 0.003 | +0.34 |
| [0.02, 0.10) | 579 | 0.052 | 0.041 | -1.19 |
| [0.10, 0.30) | 1201 | 0.206 | 0.206 | +0.06 |
| [0.30, 0.50) | 2351 | 0.413 | 0.442 | +2.80 |
| [0.50, 0.70) | 2324 | 0.588 | 0.592 | +0.40 |
| [0.70, 0.90) | 1190 | 0.792 | 0.794 | +0.15 |
| [0.90, 0.98) | 540 | 0.944 | 0.950 | +0.66 |
| [0.98, 1.00) | 2013 | 0.998 | 0.998 | -0.76 |

## C. Information access and budgets — WARN

- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'ours_v2_beta1': '200.5', 'sim_design_composite_v2_beta1': '200.7'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'ours_v2_beta1': '100.6', 'sim_design_composite_v2_beta1': '101.5'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'ours_v2_beta1': '50.6', 'sim_design_composite_v2_beta1': '46.4'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'ours_v2_beta1': '200.1', 'sim_design_composite_v2_beta1': '200.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'ours_v2_beta1': '101.0', 'sim_design_composite_v2_beta1': '109.8'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'ours_v2_beta1': '72.4', 'sim_design_composite_v2_beta1': '72.1'}); a regret comparison at equal human budget is not at equal simulation budget
- **NA** λ-invariance of methods without design comparisons: no such method was run independently at two values of λ in this directory
- **PASS** per-run information access, counts and budgets: 0 violation(s) in 120 runs
- **PASS** initial designs identical across methods (and λ) for the same problem/dimension/seed: 60/60 (problem, seed) cells consistent

**Query counts per task and method (mean [min–max] over seeds)**

| task | method | runs | N_S | N_O | N_D |
| --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 200.5 [200–202] | 10.1 [3–17] | 89.9 [83–97] |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 200.7 [200–203] | 0.0 [0–0] | 100.0 [100–100] |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 100.6 [100–101] | 5.2 [1–15] | 94.8 [85–99] |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 101.5 [100–104] | 0.0 [0–0] | 100.0 [100–100] |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1 | 10 | 50.6 [40–90] | 1.5 [0–3] | 98.5 [97–100] |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 46.4 [40–90] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 200.1 [200–201] | 6.5 [2–12] | 93.5 [88–98] |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 200.0 [200–200] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 101.0 [100–102] | 4.2 [1–14] | 95.8 [86–99] |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 109.8 [100–135] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | 10 | 72.4 [70–77] | 1.8 [0–5] | 98.2 [95–100] |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 72.1 [70–77] | 0.0 [0–0] | 100.0 [100–100] |

## D. Completeness, balance, mixtures — WARN

- **WARN** method ours_v2_beta1: its configuration differs between the tasks of this directory (fields ['n_init_sim']; one configuration per task) — rows of different tasks are not the same method setting
- **WARN** method sim_design_composite_v2_beta1: its configuration differs between the tasks of this directory (fields ['n_init_sim']; one configuration per task) — rows of different tasks are not the same method setting
- **WARN** run options vary within the directory: {'n_init_sim': ['100', '200', '40', '70']}
- **NA** no task list given (--tasks): cells or whole methods/problems that never produced a log cannot be detected, only imbalance among what is present
- **PASS** 120/120 logs have the full checkpoint sequence
- **PASS** RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100: 2 methods, identical seed set (10 seeds) for all
- **PASS** RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100: 2 methods, identical seed set (10 seeds) for all
- **PASS** RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100: 2 methods, identical seed set (10 seeds) for all
- **PASS** RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100: 2 methods, identical seed set (10 seeds) for all
- **PASS** RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100: 2 methods, identical seed set (10 seeds) for all
- **PASS** RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100: 2 methods, identical seed set (10 seeds) for all
- **PASS** library versions: 1 distinct set(s)
- **PASS** one thread count (1) for all runs
- **PASS** one code version for all logs: 584c521550c7dbea (written over 2 min)

**Seeds present per task and method**

| task | method | n | seeds | missing vs union |
| --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |

## E. Model health — WARN

- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100: amplitude shrinkage at the final checkpoint for 2 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.26, slope_gh = 0.42, slope_a = 0.25; sim_design_composite_v2_beta1: slope_U = 0.36, slope_gh = 0.35, slope_a = 0.35
- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100: amplitude shrinkage at the final checkpoint for 2 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.44, slope_gh = 0.45, slope_a = 0.43; sim_design_composite_v2_beta1: slope_U = 0.48, slope_gh = 0.35, slope_a = 0.49
- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 2 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.31, slope_gh = 0.45, slope_a = 0.29; sim_design_composite_v2_beta1: slope_U = 0.35, slope_gh = 0.21, slope_a = 0.37
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100: amplitude shrinkage at the final checkpoint for 2 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.37, slope_a = 0.36; sim_design_composite_v2_beta1: slope_U = 0.43, slope_gh = 0.39, slope_a = 0.43
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100: amplitude shrinkage at the final checkpoint for 2 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.45, slope_a = 0.44; sim_design_composite_v2_beta1: slope_gh = 0.27
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 1 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - sim_design_composite_v2_beta1: slope_U = 0.44, slope_gh = 0.35, slope_a = 0.44
- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 1/10 seeds and identical recommendations at every checkpoint in 1/10 — the two settings do not differ in effect
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 2/10 seeds and identical recommendations at every checkpoint in 2/10 — the two settings do not differ in effect
- **NA** hyperparameter bounds/priors are not logged: pile-up at the directory-wide extreme is used as a proxy for 'at bound'
- **NA** identical-queries-across-λ: only one λ per method in this directory
- **NA** fields absent from the logs that would make model-health checks direct: `hyperparameters` (kernel hyperparameters after every fit, with their bounds/priors); `fit_log` (per-fit convergence flag, iterations, gradient norm); `env` (OMP/MKL thread env, hostname, device)
- **INFO** identical-trajectory test across methods done for every method pair with common seeds
- **PASS** non-finite values: 0 log(s) affected

**Fit status (as logged)**

| method | runs | non-converged fits / run | per human comparison | fit exceptions | other events |
| --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 60 | 0.7 | 0.01 | 0 | – |
| sim_design_composite_v2_beta1 | 60 | 1.4 | 0.01 | 0 | – |

**Logged hyperparameters (checkpoint diagnostics); pile-up = share within 1 % of the directory-wide min / max**

| hyperparameter | method | n values | min | median | max | at min | at max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ls_a | ours_v2_beta1 | 7100 | 0.130 | 1.605 | 15.028 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_beta1 | 7100 | 0.182 | 1.787 | 14.589 | 0 % | 0 % |
| rho | ours_v2_beta1 | 600 | 0.295 | 2.634 | 63.538 | 0 % | 0 % |
| rho | sim_design_composite_v2_beta1 | 600 | 0.409 | 3.098 | 53.412 | 0 % | 0 % |
| s2 | ours_v2_beta1 | 600 | 2.251 | 11.451 | 743.130 | 0 % | 0 % |
| s2 | sim_design_composite_v2_beta1 | 600 | 2.745 | 10.035 | 714.669 | 0 % | 0 % |

**Logged model diagnostics at the final checkpoint (mean over seeds; computed by pmpbo, not re-derived)**

| task | method | slope Û | slope ĝĥ | slope â | corr â | corr Û | corr ĝĥ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | ours_v2_beta1 | 0.26 | 0.42 | 0.25 | 0.77 | 0.78 | 0.72 |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.36 | 0.35 | 0.35 | 0.76 | 0.76 | 0.64 |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | ours_v2_beta1 | 0.44 | 0.45 | 0.43 | 0.81 | 0.82 | 0.84 |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.48 | 0.35 | 0.49 | 0.81 | 0.82 | 0.51 |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1 | 0.31 | 0.45 | 0.29 | 0.75 | 0.83 | 0.84 |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.35 | 0.21 | 0.37 | 0.88 | 0.90 | 0.86 |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v2_beta1 | 0.37 | 0.51 | 0.36 | 0.82 | 0.82 | 0.64 |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.43 | 0.39 | 0.43 | 0.85 | 0.84 | 0.64 |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v2_beta1 | 0.45 | 0.52 | 0.44 | 0.84 | 0.85 | 0.68 |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.76 | 0.27 | 0.78 | 0.84 | 0.85 | 0.44 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | 0.55 | 0.54 | 0.55 | 0.87 | 0.87 | 0.65 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.44 | 0.35 | 0.44 | 0.88 | 0.88 | 0.58 |

**Recommendations: cube corners and frozen recommendations**

| task | method | runs | final rec on exact vertex | final-rec coords exactly 0/1 | x* coords on bound | compared designs on vertex | frozen over 2nd half | never changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 50 % | 13/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0/10 | 50 % | 13/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 38 % | 5/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0/10 | 53 % | 5/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 15 % | 1/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0/10 | 18 % | 1/4 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 50 % | 15/20 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0/10 | 52 % | 15/20 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 51 % | 7/10 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0/10 | 51 % | 7/10 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 34 % | 2/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0/10 | 33 % | 2/7 | 0 % | 0 % | 0 % |

**Methods sharing a prefix of identical comparisons (same seed); expected when they share a code path and schedule**

| task | method 1 | method 2 | seeds | mean identical prefix (comparisons) | fully identical | identical recommendations |
| --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 15.1 | 1 | 1 |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 2.9 | 0 | 0 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 23.3 | 2 | 2 |

## F. Determinism (reruns) — PASS

- **INFO** determinism: 3/3 randomly chosen logs reproduced bit-identically with a snapshot of /pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521_suite (content hash bdad7f6e3f9c); candidates: 120 of 120 logs
- **PASS** rerun of RE37_chebyshev_bump_lam3.14_L20_07fd2a__ours_v2_beta1__b100__s4.json: 300 queries and 10 checkpoint regrets bit-identical (threads 1)
- **PASS** rerun of RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v2_beta1__b100__s9.json: 300 queries and 10 checkpoint regrets bit-identical (threads 1)
- **PASS** rerun of RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v2_beta1__b100__s3.json: 300 queries and 10 checkpoint regrets bit-identical (threads 1)

## G. Statistics (independent recomputation) — PASS

- **NA** no project summary given (--diff-summary FILE): the audit's tables were not diffed against the project's
- **INFO** statistics written to reports/suite/suite_lift_NS10d_stats.csv (one row per task × method × checkpoint, and per method pair)
- **PASS** independent statistics computed per task for 6 task(s); nothing is pooled across tasks; paired differences use the seed intersection

**RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0241 ± 0.0042 | 1.47 | 0.0241 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0246 ± 0.0025 | 1.50 | 0.0223 |

**RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0005 ± 0.0043 | -0.03 | 6/10 |

**RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0144 ± 0.0021 | 0.88 | 0.0138 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0126 ± 0.0021 | 0.77 | 0.0133 |

**RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0018 ± 0.0031 | +0.11 | 6/10 |

**RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0040 ± 0.0015 | 0.24 | 0.0026 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0027 ± 0.0008 | 0.16 | 0.0017 |

**RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0013 ± 0.0016 | +0.08 | 4/10 |

**RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.01254**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0552 ± 0.0061 | 4.40 | 0.0629 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0495 ± 0.0034 | 3.95 | 0.0513 |

**RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0057 ± 0.0087 | +0.45 | 4/10 |

**RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.01254**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0140 ± 0.0031 | 1.12 | 0.0109 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0218 ± 0.0057 | 1.74 | 0.0165 |

**RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0077 ± 0.0058 | -0.62 | 6/10 |

**RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.01254**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0077 ± 0.0024 | 0.61 | 0.0058 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0092 ± 0.0029 | 0.74 | 0.0058 |

**RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0016 ± 0.0019 | -0.12 | 3/10 |

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
