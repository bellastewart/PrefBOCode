# Audit report — /pscratch/sd/i/istewart/prefbo_runs/suite_lift

Generated 2026-11-30 16:16 by `audit/audit.py` (audit seed 20261130). Logs: 360 runs, 6 task(s). Code dir: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521_suite` (snapshot bdad7f6e3f9c). Wall time 140 s.

## Verdict: **WARN**

| check | status | FAIL | CANNOT AUDIT | WARN | not checkable |
| --- | --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | WARN | 0 | 0 | 16 | 5 |
| B. Simulated human (calibration, orientation, dependence, query quality) | WARN | 0 | 0 | 8 | 0 |
| C. Information access and budgets | WARN | 0 | 0 | 7 | 1 |
| D. Completeness, balance, mixtures | WARN | 0 | 0 | 1 | 1 |
| E. Model health | WARN | 0 | 0 | 8 | 3 |
| F. Determinism (reruns) | PASS | 0 | 0 | 0 | 0 |
| G. Statistics (independent recomputation) | PASS | 0 | 0 | 0 | 1 |
| H. Metamorphic tests on the code | NA | 0 | 0 | 0 | 1 |

## A. Ground truth (U, regret, optimum, reference levels) — WARN

- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100: boundary optimum — 13/20 coordinates of x* on a bound; best cube corner has regret 16.1 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100: near-deterministic human — sd(U)/s = 15.3, range(U)/s = 97, random pairs answered against the true order 2.7 % of the time; latent variance 234 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.2642, centre 0.2110, BOPE floor 0.1605)
  - bope (0.2252, n = 10): centre, best of 92 random
- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100: boundary optimum — 5/10 coordinates of x* on a bound; best cube corner has regret 16.9 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100: near-deterministic human — sd(U)/s = 17.2, range(U)/s = 104, random pairs answered against the true order 2.3 % of the time; latent variance 296 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.2780, centre 0.2097, BOPE floor 0.1641)
  - bope (0.2487, n = 10): centre, best of 72 random
- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100: near-deterministic human — sd(U)/s = 21.6, range(U)/s = 128, random pairs answered against the true order 1.9 % of the time; latent variance 467 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.3306, centre 0.2027, BOPE floor 0.1644)
  - bope (0.1534, n = 10): best of 60 random
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100: boundary optimum — 15/20 coordinates of x* on a bound; best cube corner has regret 13.1 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100: near-deterministic human — sd(U)/s = 12.3, range(U)/s = 76, random pairs answered against the true order 3.3 % of the time; latent variance 151 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1647, centre 0.1644, BOPE floor 0.1256)
  - bope (0.2392, n = 10): centre, best of 92 random, best corner
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100: boundary optimum — 7/10 coordinates of x* on a bound; best cube corner has regret 13.1 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100: near-deterministic human — sd(U)/s = 12.6, range(U)/s = 82, random pairs answered against the true order 3.2 % of the time; latent variance 158 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1649, centre 0.1632, BOPE floor 0.1252)
  - bope (0.2520, n = 10): centre, best of 72 random, best corner
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100: near-deterministic human — sd(U)/s = 15.5, range(U)/s = 96, random pairs answered against the true order 2.6 % of the time; latent variance 241 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1916, centre 0.1517, BOPE floor 0.1253)
  - bope (0.1174, n = 10): best of 66 random
- **NA** the lift matrix is not in the logs (field to add: `lift_matrix`)
- **NA** RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **INFO** recomputed: U at 3600 recommendations (max |diff| 2.2e-16), 3600 regrets (max 2.8e-16), 8654 simulation outputs (max 1.2e-15), 0 oracle values (max 0.0e+00)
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
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | bope | 10 | 0.2252 | 92 | 0.0951 | 7/10 | 2/10 | centre, best of 92 random |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0268 | 236 | 0.0807 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0339 | 183 | 0.0842 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0341 | 200 | 0.0829 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0.0312 | 245 | 0.0802 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 10 | 0.0282 | 200 | 0.0829 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | bope | 10 | 0.2487 | 72 | 0.0775 | 7/10 | 3/10 | centre, best of 72 random |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0147 | 225 | 0.0562 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0116 | 188 | 0.0590 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0129 | 200 | 0.0580 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0.0134 | 230 | 0.0559 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 10 | 0.0135 | 200 | 0.0580 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | bope | 10 | 0.1534 | 60 | 0.0419 | 10/10 | 6/10 | best of 60 random |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0064 | 217 | 0.0216 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0037 | 180 | 0.0236 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0016 | 200 | 0.0224 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0.0036 | 224 | 0.0212 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 10 | 0.0030 | 200 | 0.0224 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | bope | 10 | 0.2392 | 92 | 0.0953 | 4/10 | 3/10 | centre, best of 92 random, best corner |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0561 | 229 | 0.0860 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0490 | 185 | 0.0879 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0512 | 200 | 0.0872 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0.0529 | 245 | 0.0854 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 10 | 0.0443 | 200 | 0.0872 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | bope | 10 | 0.2520 | 72 | 0.0957 | 2/10 | 2/10 | centre, best of 72 random, best corner |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0195 | 225 | 0.0799 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0243 | 190 | 0.0819 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0184 | 200 | 0.0813 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0.0216 | 233 | 0.0795 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 10 | 0.0321 | 200 | 0.0813 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | bope | 10 | 0.1174 | 66 | 0.0682 | 10/10 | 9/10 | best of 66 random |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0156 | 218 | 0.0499 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0083 | 194 | 0.0514 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0108 | 200 | 0.0510 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0.0076 | 230 | 0.0493 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 10 | 0.0057 | 200 | 0.0510 | 10/10 | 10/10 | – |

## B. Simulated human (calibration, orientation, dependence, query quality) — WARN

- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100: sim_design_composite_v2_beta1 [D] 22 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100: sim_design_composite_v2_beta1_exacth [D] 22 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 86 % (median |gap| 15.4 s); ours_v2_beta1 [O] 75 % (median |gap| 5.3 s); ours_v2_beta1_exacth [O] 85 % (median |gap| 6.2 s)
- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 86 % (median |gap| 15.8 s); ours_v2_beta1 [O] 77 % (median |gap| 5.5 s); ours_v2_beta1_exacth [O] 87 % (median |gap| 7.5 s)
- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 81 % (median |gap| 13.8 s); ours_v2_beta1 [O] 90 % (median |gap| 8.7 s); ours_v2_beta1_exacth [O] 99 % (median |gap| 12.8 s)
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 86 % (median |gap| 16.5 s)
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100: for 2 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 85 % (median |gap| 15.1 s); ours_v2_beta1 [O] 52 % (median |gap| 3.1 s)
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 85 % (median |gap| 14.2 s); ours_v2_beta1 [O] 64 % (median |gap| 5.0 s); ours_v2_beta1_exacth [O] 60 % (median |gap| 3.8 s)
- PASS × 50 (e.g. RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100: bope [O] n = 1000: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.33, agreement 0.967 vs expected 0.963, scale multiplier 1.40))
- **PASS** all O-comparisons pooled (n = 6667, 1000 independent human draws (seed × comparison index) shared across runs): cluster-robust z = -0.03, p = 0.974 (naive z assuming independent runs: -0.04)
- **PASS** all D-comparisons pooled (n = 29333, 1000 independent human draws (seed × comparison index) shared across runs): cluster-robust z = +0.85, p = 0.396 (naive z assuming independent runs: +3.55)

**Simulated human: calibration, orientation, dependence (per task, method, query type)**

| task | method | type | n | observed P(first) | expected | z | agreement with true order (obs / exp) | fitted 1/s multiplier | dependence on a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | bope | O | 1000 | 0.479 | 0.477 | +0.33 (MC) | 0.967 / 0.963 | 1.40 (p=0.048) | weight of a: -0.00 (should be 0; LR p = 0.91; logL(g) − logL(g + a) = +789.0) |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | ours_v2_beta1 | D | 947 | 0.512 | 0.506 | +0.57 (z) | 0.807 / 0.802 | 1.05 (p=0.58) | weight of a: 1.02 (should be 1; LR p = 0.73; logL(U) − logL(g∘h only) = +437.4) |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | ours_v2_beta1 | O | 53 | 0.642 | 0.641 | +0.01 (MC) | 1.000 / 0.955 | 20.00 (p=0.02) | weight of a: 0.01 (should be 0; LR p = 0.82; logL(g) − logL(g + a) = +176.7) |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | ours_v2_beta1_exacth | D | 916 | 0.513 | 0.505 | +0.66 (z) | 0.808 / 0.804 | 1.01 (p=0.93) | weight of a: 1.10 (should be 1; LR p = 0.15; logL(U) − logL(g∘h only) = +401.1) |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | ours_v2_beta1_exacth | O | 84 | 0.476 | 0.526 | -2.59 (MC) | 0.964 / 0.958 | 1.39 (p=0.39) | weight of a: -0.02 (should be 0; LR p = 0.56; logL(g) − logL(g + a) = +201.0) |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.536 | 0.531 | +0.48 (z) | 0.794 / 0.812 | 0.93 (p=0.38) | weight of a: 0.96 (should be 1; LR p = 0.52; logL(U) − logL(g∘h only) = +413.5) |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 0.530 | 0.517 | +1.16 (z) | 0.797 / 0.804 | 0.99 (p=0.91) | weight of a: 0.95 (should be 1; LR p = 0.44; logL(U) − logL(g∘h only) = +437.5) |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 1000 | 0.506 | 0.493 | +1.13 (z) | 0.814 / 0.803 | 1.11 (p=0.23) | weight of a: 1.04 (should be 1; LR p = 0.53; logL(U) − logL(g∘h only) = +505.3) |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | bope | O | 1000 | 0.522 | 0.517 | +0.90 (z) | 0.962 / 0.961 | 1.08 (p=0.63) | weight of a: 0.01 (should be 0; LR p = 0.52; logL(g) − logL(g + a) = +705.6) |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | ours_v2_beta1 | D | 956 | 0.543 | 0.532 | +0.91 (z) | 0.787 / 0.782 | 1.03 (p=0.71) | weight of a: 1.02 (should be 1; LR p = 0.79; logL(U) − logL(g∘h only) = +422.7) |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | ours_v2_beta1 | O | 44 | 0.523 | 0.542 | -0.68 (MC) | 0.977 / 0.955 | 1.39 (p=0.49) | weight of a: -0.02 (should be 0; LR p = 0.54; logL(g) − logL(g + a) = +89.5) |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | ours_v2_beta1_exacth | D | 939 | 0.526 | 0.526 | +0.03 (z) | 0.775 / 0.783 | 1.06 (p=0.52) | weight of a: 1.12 (should be 1; LR p = 0.096; logL(U) − logL(g∘h only) = +447.7) |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | ours_v2_beta1_exacth | O | 61 | 0.525 | 0.533 | -0.40 (MC) | 0.984 / 0.956 | 2.07 (p=0.33) | weight of a: -0.02 (should be 0; LR p = 0.55; logL(g) − logL(g + a) = +147.3) |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.526 | 0.525 | +0.08 (z) | 0.796 / 0.793 | 1.03 (p=0.7) | weight of a: 0.97 (should be 1; LR p = 0.56; logL(U) − logL(g∘h only) = +404.8) |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 0.532 | 0.512 | +1.73 (z) | 0.807 / 0.787 | 1.04 (p=0.64) | weight of a: 1.03 (should be 1; LR p = 0.56; logL(U) − logL(g∘h only) = +499.7) |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 1000 | 0.528 | 0.534 | -0.49 (z) | 0.776 / 0.784 | 0.93 (p=0.4) | weight of a: 1.03 (should be 1; LR p = 0.54; logL(U) − logL(g∘h only) = +533.2) |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | bope | O | 1000 | 0.494 | 0.490 | +0.67 (z) | 0.943 / 0.937 | 1.08 (p=0.64) | weight of a: 0.00 (should be 0; LR p = 0.77; logL(g) − logL(g + a) = +889.8) |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1 | D | 970 | 0.526 | 0.517 | +0.65 (z) | 0.695 / 0.719 | 0.90 (p=0.34) | weight of a: 1.04 (should be 1; LR p = 0.5; logL(U) − logL(g∘h only) = +411.4) |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1 | O | 30 | 0.500 | 0.487 | +0.55 (MC) | 1.000 / 0.980 | 20.00 (p=0.25) | weight of a: 0.63 (should be 0; LR p = 0.45; logL(g) − logL(g + a) = -0.3) |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 900 | 0.523 | 0.517 | +0.49 (z) | 0.714 / 0.734 | 0.85 (p=0.13) | weight of a: 1.02 (should be 1; LR p = 0.78; logL(U) − logL(g∘h only) = +363.7) |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 100 | 0.440 | 0.435 | +0.90 (MC) | 1.000 / 0.995 | 20.00 (p=0.39) | weight of a: 0.83 (should be 0; LR p = 0.73; logL(g) − logL(g + a) = -0.1) |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.507 | 0.509 | -0.19 (z) | 0.745 / 0.734 | 1.07 (p=0.51) | weight of a: 1.02 (should be 1; LR p = 0.7; logL(U) − logL(g∘h only) = +423.4) |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 0.523 | 0.512 | +0.85 (z) | 0.736 / 0.748 | 0.88 (p=0.23) | weight of a: 0.96 (should be 1; LR p = 0.46; logL(U) − logL(g∘h only) = +407.9) |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 1000 | 0.530 | 0.529 | +0.09 (z) | 0.731 / 0.715 | 1.07 (p=0.54) | weight of a: 1.07 (should be 1; LR p = 0.23; logL(U) − logL(g∘h only) = +443.1) |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | bope | O | 1000 | 0.492 | 0.492 | +0.03 (z) | 0.969 / 0.963 | 1.09 (p=0.55) | weight of a: -0.02 (should be 0; LR p = 0.31; logL(g) − logL(g + a) = +754.8) |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v2_beta1 | D | 930 | 0.513 | 0.518 | -0.45 (z) | 0.804 / 0.813 | 0.97 (p=0.69) | weight of a: 0.96 (should be 1; LR p = 0.49; logL(U) − logL(g∘h only) = +408.5) |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v2_beta1 | O | 70 | 0.529 | 0.506 | +0.63 (MC) | 0.943 / 0.879 | 1.12 (p=0.65) | weight of a: -0.02 (should be 0; LR p = 0.54; logL(g) − logL(g + a) = +225.2) |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v2_beta1_exacth | D | 923 | 0.537 | 0.522 | +1.34 (z) | 0.809 / 0.802 | 1.07 (p=0.45) | weight of a: 0.98 (should be 1; LR p = 0.82; logL(U) − logL(g∘h only) = +386.8) |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v2_beta1_exacth | O | 77 | 0.532 | 0.518 | +0.40 (MC) | 0.870 / 0.852 | 1.25 (p=0.35) | weight of a: -0.01 (should be 0; LR p = 0.74; logL(g) − logL(g + a) = +291.2) |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.537 | 0.535 | +0.17 (z) | 0.802 / 0.802 | 0.98 (p=0.77) | weight of a: 1.01 (should be 1; LR p = 0.88; logL(U) − logL(g∘h only) = +346.6) |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 0.537 | 0.535 | +0.17 (z) | 0.805 / 0.808 | 1.02 (p=0.79) | weight of a: 0.98 (should be 1; LR p = 0.72; logL(U) − logL(g∘h only) = +386.1) |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 1000 | 0.537 | 0.531 | +0.55 (z) | 0.810 / 0.806 | 1.07 (p=0.4) | weight of a: 0.91 (should be 1; LR p = 0.14; logL(U) − logL(g∘h only) = +362.2) |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | bope | O | 1000 | 0.476 | 0.479 | -0.64 (z) | 0.967 / 0.964 | 1.19 (p=0.22) | weight of a: -0.01 (should be 0; LR p = 0.43; logL(g) − logL(g + a) = +949.0) |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v2_beta1 | D | 969 | 0.520 | 0.521 | -0.11 (z) | 0.781 / 0.793 | 0.98 (p=0.85) | weight of a: 1.00 (should be 1; LR p = 0.98; logL(U) − logL(g∘h only) = +500.6) |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v2_beta1 | O | 31 | 0.387 | 0.379 | +0.15 (MC) | 0.903 / 0.874 | 1.95 (p=0.18) | weight of a: 0.01 (should be 0; LR p = 0.55; logL(g) − logL(g + a) = +143.5) |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v2_beta1_exacth | D | 952 | 0.533 | 0.521 | +1.03 (z) | 0.780 / 0.808 | 0.86 (p=0.072) | weight of a: 0.93 (should be 1; LR p = 0.24; logL(U) − logL(g∘h only) = +454.6) |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v2_beta1_exacth | O | 48 | 0.604 | 0.568 | +0.83 (MC) | 0.854 / 0.867 | 0.95 (p=0.88) | weight of a: 0.02 (should be 0; LR p = 0.46; logL(g) − logL(g + a) = +144.1) |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.538 | 0.542 | -0.33 (z) | 0.806 / 0.806 | 1.04 (p=0.58) | weight of a: 1.01 (should be 1; LR p = 0.81; logL(U) − logL(g∘h only) = +485.8) |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 0.529 | 0.514 | +1.36 (z) | 0.806 / 0.813 | 0.97 (p=0.74) | weight of a: 1.05 (should be 1; LR p = 0.44; logL(U) − logL(g∘h only) = +486.3) |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 1000 | 0.535 | 0.521 | +1.27 (z) | 0.781 / 0.800 | 0.96 (p=0.6) | weight of a: 0.97 (should be 1; LR p = 0.66; logL(U) − logL(g∘h only) = +497.4) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | bope | O | 1000 | 0.521 | 0.526 | -0.91 (z) | 0.962 / 0.960 | 1.10 (p=0.52) | weight of a: 0.04 (should be 0; LR p = 0.027; logL(g) − logL(g + a) = +356.0) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | D | 961 | 0.531 | 0.506 | +2.07 (z) | 0.771 / 0.780 | 0.96 (p=0.62) | weight of a: 1.06 (should be 1; LR p = 0.28; logL(U) − logL(g∘h only) = +461.4) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | O | 39 | 0.590 | 0.594 | -0.10 (MC) | 0.949 / 0.901 | 3.15 (p=0.076) | weight of a: -0.03 (should be 0; LR p = 0.36; logL(g) − logL(g + a) = +143.6) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 970 | 0.537 | 0.522 | +1.25 (z) | 0.792 / 0.775 | 1.11 (p=0.26) | weight of a: 0.99 (should be 1; LR p = 0.85; logL(U) − logL(g∘h only) = +519.5) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 30 | 0.267 | 0.366 | -2.04 (MC) | 0.933 / 0.895 | 4.22 (p=0.073) | weight of a: -0.05 (should be 0; LR p = 0.33; logL(g) − logL(g + a) = +150.8) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.532 | 0.514 | +1.54 (z) | 0.779 / 0.766 | 1.20 (p=0.054) | weight of a: 1.00 (should be 1; LR p = 0.99; logL(U) − logL(g∘h only) = +407.1) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 0.514 | 0.512 | +0.17 (z) | 0.784 / 0.798 | 0.89 (p=0.21) | weight of a: 0.90 (should be 1; LR p = 0.067; logL(U) − logL(g∘h only) = +413.4) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 1000 | 0.534 | 0.519 | +1.33 (z) | 0.784 / 0.787 | 1.04 (p=0.7) | weight of a: 0.95 (should be 1; LR p = 0.35; logL(U) − logL(g∘h only) = +461.9) |

**Query quality**

| task | method | type | n | foregone (|gap| > 3 s) | median |gap| / s | near-duplicate | repeated pair | comparison designs on a cube vertex |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | bope | O | 1000 | 86 % | 15.4 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | ours_v2_beta1 | D | 947 | 36 % | 1.5 | 0.0 % | 1 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | ours_v2_beta1 | O | 53 | 75 % | 5.3 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | ours_v2_beta1_exacth | D | 916 | 36 % | 1.5 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | ours_v2_beta1_exacth | O | 84 | 85 % | 6.2 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 38 % | 1.6 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 37 % | 1.5 | 0.0 % | 1 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 1000 | 38 % | 1.5 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | bope | O | 1000 | 86 % | 15.8 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | ours_v2_beta1 | D | 956 | 33 % | 1.3 | 0.0 % | 4 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | ours_v2_beta1 | O | 44 | 77 % | 5.5 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | ours_v2_beta1_exacth | D | 939 | 35 % | 1.3 | 0.0 % | 5 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | ours_v2_beta1_exacth | O | 61 | 87 % | 7.5 | 0.0 % | 2 % | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 36 % | 1.4 | 0.0 % | 6 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 34 % | 1.4 | 0.0 % | 4 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 1000 | 35 % | 1.2 | 0.0 % | 8 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | bope | O | 1000 | 81 % | 13.8 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1 | D | 970 | 25 % | 0.6 | 0.0 % | 20 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1 | O | 30 | 90 % | 8.7 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 900 | 27 % | 0.7 | 0.0 % | 18 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 100 | 99 % | 12.8 | 0.0 % | 1 % | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 27 % | 0.7 | 0.0 % | 15 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 30 % | 0.7 | 0.0 % | 22 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 1000 | 26 % | 0.5 | 0.0 % | 22 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | bope | O | 1000 | 86 % | 16.5 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v2_beta1 | D | 930 | 35 % | 1.6 | 0.0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v2_beta1 | O | 70 | 49 % | 3.0 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v2_beta1_exacth | D | 923 | 34 % | 1.4 | 0.0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v2_beta1_exacth | O | 77 | 39 % | 2.3 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 33 % | 1.5 | 0.0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 35 % | 1.5 | 0.0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 1000 | 35 % | 1.5 | 0.0 % | 1 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | bope | O | 1000 | 85 % | 15.1 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v2_beta1 | D | 969 | 32 % | 1.4 | 0.0 % | 5 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v2_beta1 | O | 31 | 52 % | 3.1 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v2_beta1_exacth | D | 952 | 36 % | 1.5 | 0.0 % | 4 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v2_beta1_exacth | O | 48 | 50 % | 3.1 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 34 % | 1.6 | 0.0 % | 4 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 38 % | 1.8 | 0.0 % | 6 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 1000 | 36 % | 1.5 | 0.0 % | 8 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | bope | O | 1000 | 85 % | 14.2 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | D | 961 | 33 % | 1.3 | 0.0 % | 11 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | O | 39 | 64 % | 5.0 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 970 | 34 % | 1.1 | 0.0 % | 10 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 30 | 60 % | 3.8 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 32 % | 1.0 | 0.0 % | 9 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 39 % | 1.5 | 0.0 % | 12 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 1000 | 38 % | 1.3 | 0.0 % | 15 % | 0 % |

**Binned reliability, all O-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 2691 | 0.000 | 0.000 | -0.26 |
| [0.02, 0.10) | 181 | 0.054 | 0.028 | -1.57 |
| [0.10, 0.30) | 247 | 0.195 | 0.170 | -1.01 |
| [0.30, 0.50) | 229 | 0.406 | 0.371 | -1.09 |
| [0.50, 0.70) | 235 | 0.587 | 0.630 | +1.34 |
| [0.70, 0.90) | 204 | 0.801 | 0.819 | +0.65 |
| [0.90, 0.98) | 179 | 0.946 | 0.972 | +1.53 |
| [0.98, 1.00) | 2701 | 0.999 | 1.000 | +0.36 |

**Binned reliability, all D-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 3787 | 0.002 | 0.002 | -0.91 |
| [0.02, 0.10) | 1404 | 0.055 | 0.054 | -0.11 |
| [0.10, 0.30) | 2944 | 0.208 | 0.215 | +0.86 |
| [0.30, 0.50) | 5984 | 0.412 | 0.435 | +3.60 |
| [0.50, 0.70) | 5856 | 0.587 | 0.600 | +1.97 |
| [0.70, 0.90) | 3000 | 0.792 | 0.785 | -1.00 |
| [0.90, 0.98) | 1397 | 0.943 | 0.956 | +2.17 |
| [0.98, 1.00) | 4961 | 0.998 | 0.998 | +0.42 |

## C. Information access and budgets — WARN

- **WARN** exact_h runs present ({'ours_v2_beta1_exacth': 60, 'sim_design_composite_v2_beta1_exacth': 60}): these read the TRUE h(x) at any design without a simulation being counted (N_S = 0 in the log). They are diagnostics with unlimited simulator access, not methods at the protocol's budget; never rank them with the others
- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '92.0', 'ours_v2_beta1': '46.4', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '44.9', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '72.0', 'ours_v2_beta1': '34.2', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '30.5', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '60.0', 'ours_v2_beta1': '23.2', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '24.3', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '92.0', 'ours_v2_beta1': '43.4', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '45.2', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '72.0', 'ours_v2_beta1': '30.8', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '32.9', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '66.0', 'ours_v2_beta1': '25.8', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '29.8', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **NA** λ-invariance of methods without design comparisons: no such method was run independently at two values of λ in this directory
- **PASS** per-run information access, counts and budgets: 0 violation(s) in 360 runs
- **PASS** initial designs identical across methods (and λ) for the same problem/dimension/seed: 60/60 (problem, seed) cells consistent

**Query counts per task and method (mean [min–max] over seeds)**

| task | method | runs | N_S | N_O | N_D |
| --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | bope | 10 | 92.0 [92–92] | 100.0 [100–100] | 0.0 [0–0] |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 46.4 [43–56] | 5.3 [2–10] | 94.7 [90–98] |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 8.4 [3–12] | 91.6 [88–97] |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 44.9 [43–52] | 0.0 [0–0] | 100.0 [100–100] |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | bope | 10 | 72.0 [72–72] | 100.0 [100–100] | 0.0 [0–0] |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 34.2 [28–45] | 4.4 [2–10] | 95.6 [90–98] |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 6.1 [2–14] | 93.9 [86–98] |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 30.5 [23–46] | 0.0 [0–0] | 100.0 [100–100] |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | bope | 10 | 60.0 [60–60] | 100.0 [100–100] | 0.0 [0–0] |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1 | 10 | 23.2 [17–33] | 3.0 [0–13] | 97.0 [87–100] |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 10.0 [1–62] | 90.0 [38–99] |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 24.3 [17–60] | 0.0 [0–0] | 100.0 [100–100] |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | bope | 10 | 92.0 [92–92] | 100.0 [100–100] | 0.0 [0–0] |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 43.4 [42–45] | 7.0 [4–12] | 93.0 [88–96] |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 7.7 [4–13] | 92.3 [87–96] |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 45.2 [42–55] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | bope | 10 | 72.0 [72–72] | 100.0 [100–100] | 0.0 [0–0] |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 30.8 [23–49] | 3.1 [1–7] | 96.9 [93–99] |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 4.8 [1–7] | 95.2 [93–99] |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 32.9 [25–55] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | bope | 10 | 66.0 [66–66] | 100.0 [100–100] | 0.0 [0–0] |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | 10 | 25.8 [21–35] | 3.9 [0–14] | 96.1 [86–100] |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 3.0 [1–7] | 97.0 [93–99] |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 29.8 [20–66] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |

## D. Completeness, balance, mixtures — WARN

- **WARN** mixed engines in one directory: {'pilot': ['bope'], 'v2': ['ours_v2_beta1', 'ours_v2_beta1_exacth', 'pbo_v2_beta1', 'sim_design_composite_v2_beta1', 'sim_design_composite_v2_beta1_exacth']}
- **NA** no task list given (--tasks): cells or whole methods/problems that never produced a log cannot be detected, only imbalance among what is present
- **PASS** 360/360 logs have the full checkpoint sequence
- **PASS** RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100: 6 methods, identical seed set (10 seeds) for all
- **PASS** RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100: 6 methods, identical seed set (10 seeds) for all
- **PASS** RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100: 6 methods, identical seed set (10 seeds) for all
- **PASS** RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100: 6 methods, identical seed set (10 seeds) for all
- **PASS** RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100: 6 methods, identical seed set (10 seeds) for all
- **PASS** RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100: 6 methods, identical seed set (10 seeds) for all
- **PASS** library versions: 1 distinct set(s)
- **PASS** one thread count (1) for all runs
- **PASS** one code version for all logs: 584c521550c7dbea (written over 22 min)

**Seeds present per task and method**

| task | method | n | seeds | missing vs union |
| --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |

## E. Model health — WARN

- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100: amplitude shrinkage at the final checkpoint for 6 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.41; ours_v2_beta1: slope_U = 0.31, slope_a = 0.30; ours_v2_beta1_exacth: slope_U = 0.25, slope_gh = 0.47, slope_a = 0.24; pbo_v2_beta1: slope_U = 0.24; sim_design_composite_v2_beta1: slope_U = 0.31, slope_gh = 0.34, slope_a = 0.30; sim_design_composite_v2_beta1_exacth: slope_U = 0.33, slope_gh = 0.32, slope_a = 0.33
- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100: amplitude shrinkage at the final checkpoint for 6 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.39; ours_v2_beta1: slope_U = 0.41, slope_gh = 0.42, slope_a = 0.41; ours_v2_beta1_exacth: slope_a = 0.49; pbo_v2_beta1: slope_U = 0.27; sim_design_composite_v2_beta1: slope_U = 0.38, slope_gh = 0.26, slope_a = 0.39; sim_design_composite_v2_beta1_exacth: slope_U = 0.41, slope_gh = 0.32, slope_a = 0.41
- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 6 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.31; ours_v2_beta1: slope_U = 0.38, slope_gh = 0.37, slope_a = 0.37; ours_v2_beta1_exacth: slope_U = 0.31, slope_gh = 0.36, slope_a = 0.29; pbo_v2_beta1: slope_U = 0.21; sim_design_composite_v2_beta1: slope_U = 0.42, slope_gh = 0.28, slope_a = 0.44; sim_design_composite_v2_beta1_exacth: slope_U = 0.37, slope_gh = 0.31, slope_a = 0.38
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100: amplitude shrinkage at the final checkpoint for 6 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.49; ours_v2_beta1: slope_U = 0.32, slope_a = 0.30; ours_v2_beta1_exacth: slope_U = 0.39, slope_a = 0.38; pbo_v2_beta1: slope_U = 0.22; sim_design_composite_v2_beta1: slope_U = 0.47, slope_a = 0.46; sim_design_composite_v2_beta1_exacth: slope_U = 0.40, slope_a = 0.40
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100: amplitude shrinkage at the final checkpoint for 5 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.43, slope_gh = 0.36, slope_a = 0.43; ours_v2_beta1_exacth: slope_U = 0.37, slope_gh = 0.36, slope_a = 0.37; pbo_v2_beta1: slope_U = 0.27; sim_design_composite_v2_beta1: slope_U = 0.42, slope_gh = 0.32, slope_a = 0.42; sim_design_composite_v2_beta1_exacth: slope_gh = 0.42
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 6 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.33; ours_v2_beta1: slope_U = 0.41, slope_gh = 0.42, slope_a = 0.41; ours_v2_beta1_exacth: slope_U = 0.48, slope_gh = 0.48, slope_a = 0.49; pbo_v2_beta1: slope_U = 0.28; sim_design_composite_v2_beta1: slope_gh = 0.29; sim_design_composite_v2_beta1_exacth: slope_U = 0.49, slope_gh = 0.48, slope_a = 0.48
- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 2/10 seeds and identical recommendations at every checkpoint in 2/10 — the two settings do not differ in effect
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 1/10 seeds and identical recommendations at every checkpoint in 1/10 — the two settings do not differ in effect
- **NA** hyperparameter bounds/priors are not logged: pile-up at the directory-wide extreme is used as a proxy for 'at bound'
- **NA** identical-queries-across-λ: only one λ per method in this directory
- **NA** fields absent from the logs that would make model-health checks direct: `hyperparameters` (kernel hyperparameters after every fit, with their bounds/priors); `fit_log` (per-fit convergence flag, iterations, gradient norm); `env` (OMP/MKL thread env, hostname, device)
- **INFO** identical-trajectory test across methods done for every method pair with common seeds
- **PASS** non-finite values: 0 log(s) affected

**Fit status (as logged)**

| method | runs | non-converged fits / run | per human comparison | fit exceptions | other events |
| --- | --- | --- | --- | --- | --- |
| bope | 60 | 0.0 | 0.00 | 0 | – |
| ours_v2_beta1 | 60 | 0.8 | 0.01 | 0 | – |
| ours_v2_beta1_exacth | 60 | 0.6 | 0.01 | 0 | – |
| pbo_v2_beta1 | 60 | 0.0 | 0.00 | 0 | – |
| sim_design_composite_v2_beta1 | 60 | 2.3 | 0.02 | 0 | – |
| sim_design_composite_v2_beta1_exacth | 60 | 1.1 | 0.01 | 0 | – |

**Logged hyperparameters (checkpoint diagnostics); pile-up = share within 1 % of the directory-wide min / max**

| hyperparameter | method | n values | min | median | max | at min | at max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ls_a | ours_v2_beta1 | 7100 | 0.182 | 1.622 | 8.189 | 0 % | 0 % |
| ls_a | ours_v2_beta1_exacth | 7100 | 0.108 | 1.558 | 9.104 | 0 % | 0 % |
| ls_a | pbo_v2_beta1 | 7100 | 0.078 | 1.689 | 7.979 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_beta1 | 7100 | 0.118 | 1.739 | 10.243 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_beta1_exacth | 7100 | 0.068 | 1.715 | 8.856 | 0 % | 0 % |
| rho | ours_v2_beta1 | 600 | 0.368 | 2.678 | 45.434 | 0 % | 0 % |
| rho | ours_v2_beta1_exacth | 600 | 0.262 | 2.546 | 29.486 | 0 % | 0 % |
| rho | sim_design_composite_v2_beta1 | 600 | 0.479 | 2.558 | 77.533 | 0 % | 0 % |
| rho | sim_design_composite_v2_beta1_exacth | 600 | 0.257 | 3.121 | 61.674 | 0 % | 0 % |
| s2 | ours_v2_beta1 | 600 | 1.690 | 11.261 | 1000.000 | 0 % | 0 % |
| s2 | ours_v2_beta1_exacth | 600 | 1.659 | 11.730 | 1000.000 | 0 % | 0 % |
| s2 | pbo_v2_beta1 | 600 | 3.086 | 13.767 | 1000.000 | 0 % | 0 % |
| s2 | sim_design_composite_v2_beta1 | 600 | 2.100 | 9.562 | 1000.000 | 0 % | 0 % |
| s2 | sim_design_composite_v2_beta1_exacth | 600 | 2.619 | 11.548 | 902.198 | 0 % | 0 % |

**Logged model diagnostics at the final checkpoint (mean over seeds; computed by pmpbo, not re-derived)**

| task | method | slope Û | slope ĝĥ | slope â | corr â | corr Û | corr ĝĥ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | bope | – | 0.41 | – | – | 0.25 | 0.58 |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | ours_v2_beta1 | 0.31 | 0.56 | 0.30 | 0.79 | 0.80 | 0.85 |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | ours_v2_beta1_exacth | 0.25 | 0.47 | 0.24 | 0.74 | 0.76 | 0.90 |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | pbo_v2_beta1 | 0.24 | – | – | – | 0.82 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.31 | 0.34 | 0.30 | 0.81 | 0.81 | 0.74 |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 0.33 | 0.32 | 0.33 | 0.75 | 0.76 | 0.43 |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | bope | – | 0.39 | – | – | 0.39 | 0.67 |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | ours_v2_beta1 | 0.41 | 0.42 | 0.41 | 0.80 | 0.82 | 0.72 |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | ours_v2_beta1_exacth | 0.51 | 0.70 | 0.49 | 0.80 | 0.83 | 0.89 |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | pbo_v2_beta1 | 0.27 | – | – | – | 0.84 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.38 | 0.26 | 0.39 | 0.78 | 0.79 | 0.59 |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 0.41 | 0.32 | 0.41 | 0.80 | 0.82 | 0.71 |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | bope | – | 0.31 | – | – | 0.56 | 0.74 |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1 | 0.38 | 0.37 | 0.37 | 0.83 | 0.86 | 0.73 |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.31 | 0.36 | 0.29 | 0.84 | 0.89 | 0.77 |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | pbo_v2_beta1 | 0.21 | – | – | – | 0.88 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.42 | 0.28 | 0.44 | 0.84 | 0.87 | 0.70 |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 0.37 | 0.31 | 0.38 | 0.87 | 0.88 | 0.69 |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | bope | – | 0.49 | – | – | 0.23 | 0.63 |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v2_beta1 | 0.32 | 0.80 | 0.30 | 0.77 | 0.76 | 0.77 |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v2_beta1_exacth | 0.39 | 0.60 | 0.38 | 0.78 | 0.78 | 0.72 |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | pbo_v2_beta1 | 0.22 | – | – | – | 0.83 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.47 | 0.56 | 0.46 | 0.82 | 0.81 | 0.59 |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 0.40 | 0.60 | 0.40 | 0.83 | 0.82 | 0.65 |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | bope | – | 0.51 | – | – | 0.24 | 0.76 |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v2_beta1 | 0.43 | 0.36 | 0.43 | 0.79 | 0.80 | 0.62 |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v2_beta1_exacth | 0.37 | 0.36 | 0.37 | 0.84 | 0.85 | 0.73 |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | pbo_v2_beta1 | 0.27 | – | – | – | 0.86 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.42 | 0.32 | 0.42 | 0.81 | 0.82 | 0.71 |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 0.72 | 0.42 | 0.72 | 0.83 | 0.84 | 0.58 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | bope | – | 0.33 | – | – | 0.35 | 0.63 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | 0.41 | 0.42 | 0.41 | 0.82 | 0.83 | 0.60 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.48 | 0.48 | 0.49 | 0.85 | 0.86 | 0.64 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v2_beta1 | 0.28 | – | – | – | 0.81 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.58 | 0.29 | 0.59 | 0.83 | 0.84 | 0.51 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 0.49 | 0.48 | 0.48 | 0.80 | 0.80 | 0.61 |

**Recommendations: cube corners and frozen recommendations**

| task | method | runs | final rec on exact vertex | final-rec coords exactly 0/1 | x* coords on bound | compared designs on vertex | frozen over 2nd half | never changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | bope | 10 | 0/10 | 66 % | 13/20 | – | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 49 % | 13/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0/10 | 49 % | 13/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 48 % | 13/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0/10 | 52 % | 13/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 10 | 0/10 | 57 % | 13/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | bope | 10 | 0/10 | 53 % | 5/10 | – | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 40 % | 5/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0/10 | 40 % | 5/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 34 % | 5/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0/10 | 41 % | 5/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 10 | 0/10 | 48 % | 5/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | bope | 10 | 0/10 | 57 % | 1/4 | – | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 15 % | 1/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0/10 | 20 % | 1/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 18 % | 1/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0/10 | 20 % | 1/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 10 | 0/10 | 18 % | 1/4 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | bope | 10 | 0/10 | 84 % | 15/20 | – | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 42 % | 15/20 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0/10 | 52 % | 15/20 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 46 % | 15/20 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0/10 | 51 % | 15/20 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 10 | 0/10 | 52 % | 15/20 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | bope | 10 | 0/10 | 80 % | 7/10 | – | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 51 % | 7/10 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0/10 | 49 % | 7/10 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 55 % | 7/10 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0/10 | 48 % | 7/10 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 10 | 0/10 | 45 % | 7/10 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | bope | 10 | 0/10 | 81 % | 2/7 | – | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 36 % | 2/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0/10 | 34 % | 2/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 33 % | 2/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0/10 | 34 % | 2/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 10 | 0/10 | 34 % | 2/7 | 0 % | 0 % | 0 % |

**Methods sharing a prefix of identical comparisons (same seed); expected when they share a code path and schedule**

| task | method 1 | method 2 | seeds | mean identical prefix (comparisons) | fully identical | identical recommendations |
| --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 27.3 | 2 | 2 |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1_exacth | sim_design_composite_v2_beta1_exacth | 10 | 2.2 | 0 | 0 |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 2.9 | 0 | 0 |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v2_beta1_exacth | sim_design_composite_v2_beta1_exacth | 10 | 5.3 | 0 | 0 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 13.8 | 1 | 1 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1_exacth | sim_design_composite_v2_beta1_exacth | 10 | 3.4 | 0 | 0 |

## F. Determinism (reruns) — PASS

- **INFO** determinism: 3/3 randomly chosen logs reproduced bit-identically with a snapshot of /pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521_suite (content hash bdad7f6e3f9c); candidates: 300 of 360 logs
- **PASS** rerun of RE41_chebyshev_bump_lam4.24_L20_f5af82__ours_v2_beta1_exacth__b100__s9.json: 100 queries and 10 checkpoint regrets bit-identical (threads 1)
- **PASS** rerun of RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v2_beta1_exacth__b100__s7.json: 100 queries and 10 checkpoint regrets bit-identical (threads 1)
- **PASS** rerun of RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v2_beta1_exacth__b100__s1.json: 100 queries and 10 checkpoint regrets bit-identical (threads 1)

## G. Statistics (independent recomputation) — PASS

- **NA** no project summary given (--diff-summary FILE): the audit's tables were not diffed against the project's
- **INFO** statistics written to reports/suite/suite_lift_stats.csv (one row per task × method × checkpoint, and per method pair)
- **PASS** independent statistics computed per task for 6 task(s); nothing is pooled across tasks; paired differences use the seed intersection

**RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.2252 ± 0.0220 | 13.70 | 0.2332 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0268 ± 0.0053 | 1.63 | 0.0231 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0339 ± 0.0067 | 2.06 | 0.0281 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0341 ± 0.0049 | 2.07 | 0.0334 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0312 ± 0.0039 | 1.90 | 0.0326 |
| sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0282 ± 0.0086 | 1.72 | 0.0179 |

**RE37/chebyshev/bump[0,1,2]/lam=3.14/lift20/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.1985 ± 0.0249 | +12.07 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.1913 ± 0.0241 | +11.64 | 0/10 |
| bope − pbo_v2_beta1 | 10 | +0.1912 ± 0.0213 | +11.62 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.1940 ± 0.0204 | +11.80 | 0/10 |
| bope − sim_design_composite_v2_beta1_exacth | 10 | +0.1970 ± 0.0241 | +11.98 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | -0.0071 ± 0.0101 | -0.43 | 4/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | -0.0073 ± 0.0064 | -0.44 | 7/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0044 ± 0.0054 | -0.27 | 6/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0015 ± 0.0099 | -0.09 | 4/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | -0.0002 ± 0.0094 | -0.01 | 7/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | +0.0027 ± 0.0098 | +0.16 | 6/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 10 | +0.0057 ± 0.0093 | +0.34 | 4/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0029 ± 0.0047 | +0.17 | 6/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0058 ± 0.0065 | +0.35 | 2/10 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0030 ± 0.0100 | +0.18 | 2/10 |

**RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.2487 ± 0.0563 | 15.12 | 0.1818 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0147 ± 0.0024 | 0.90 | 0.0109 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0116 ± 0.0016 | 0.71 | 0.0112 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0129 ± 0.0020 | 0.79 | 0.0112 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0134 ± 0.0023 | 0.81 | 0.0127 |
| sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0135 ± 0.0019 | 0.82 | 0.0130 |

**RE37/chebyshev/bump[0,1,2]/lam=3.45/lift10/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.2340 ± 0.0562 | +14.23 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.2371 ± 0.0566 | +14.42 | 0/10 |
| bope − pbo_v2_beta1 | 10 | +0.2358 ± 0.0563 | +14.34 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.2354 ± 0.0562 | +14.31 | 0/10 |
| bope − sim_design_composite_v2_beta1_exacth | 10 | +0.2352 ± 0.0549 | +14.30 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | +0.0031 ± 0.0029 | +0.19 | 5/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | +0.0018 ± 0.0037 | +0.11 | 5/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0014 ± 0.0027 | +0.08 | 5/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0012 ± 0.0032 | +0.07 | 5/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | -0.0013 ± 0.0029 | -0.08 | 4/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | -0.0018 ± 0.0028 | -0.11 | 5/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 10 | -0.0019 ± 0.0023 | -0.12 | 5/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0004 ± 0.0037 | -0.03 | 4/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0006 ± 0.0034 | -0.04 | 7/10 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0001 ± 0.0028 | -0.01 | 6/10 |

**RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1534 ± 0.0090 | 9.33 | 0.1463 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0064 ± 0.0024 | 0.39 | 0.0035 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0037 ± 0.0011 | 0.22 | 0.0028 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0016 ± 0.0004 | 0.10 | 0.0013 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0036 ± 0.0012 | 0.22 | 0.0023 |
| sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0030 ± 0.0011 | 0.18 | 0.0022 |

**RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.1470 ± 0.0083 | +8.94 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.1497 ± 0.0084 | +9.11 | 0/10 |
| bope − pbo_v2_beta1 | 10 | +0.1518 ± 0.0088 | +9.23 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.1498 ± 0.0084 | +9.11 | 0/10 |
| bope − sim_design_composite_v2_beta1_exacth | 10 | +0.1504 ± 0.0093 | +9.15 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | +0.0027 ± 0.0028 | +0.16 | 5/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | +0.0048 ± 0.0025 | +0.29 | 2/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0028 ± 0.0018 | +0.17 | 2/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0034 ± 0.0025 | +0.20 | 3/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | +0.0021 ± 0.0011 | +0.13 | 4/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | +0.0001 ± 0.0016 | +0.01 | 6/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 10 | +0.0007 ± 0.0018 | +0.04 | 3/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0020 ± 0.0011 | -0.12 | 8/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0014 ± 0.0012 | -0.09 | 7/10 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0006 ± 0.0016 | +0.04 | 6/10 |

**RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.01254**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.2392 ± 0.0367 | 19.06 | 0.2193 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0561 ± 0.0044 | 4.47 | 0.0556 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0490 ± 0.0058 | 3.90 | 0.0418 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0512 ± 0.0044 | 4.08 | 0.0534 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0529 ± 0.0041 | 4.21 | 0.0548 |
| sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0443 ± 0.0058 | 3.53 | 0.0454 |

**RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.1831 ± 0.0386 | +14.59 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.1902 ± 0.0370 | +15.16 | 0/10 |
| bope − pbo_v2_beta1 | 10 | +0.1880 ± 0.0354 | +14.99 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.1863 ± 0.0386 | +14.85 | 0/10 |
| bope − sim_design_composite_v2_beta1_exacth | 10 | +0.1948 ± 0.0380 | +15.53 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | +0.0071 ± 0.0057 | +0.57 | 4/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | +0.0049 ± 0.0068 | +0.39 | 4/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0032 ± 0.0057 | +0.26 | 4/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0117 ± 0.0063 | +0.94 | 3/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | -0.0022 ± 0.0086 | -0.18 | 5/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | -0.0039 ± 0.0078 | -0.31 | 6/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 10 | +0.0046 ± 0.0042 | +0.37 | 6/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0017 ± 0.0048 | -0.13 | 6/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0068 ± 0.0082 | +0.55 | 4/10 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0085 ± 0.0076 | +0.68 | 3/10 |

**RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.01254**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.2520 ± 0.0343 | 20.09 | 0.2552 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0195 ± 0.0038 | 1.56 | 0.0197 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0243 ± 0.0057 | 1.94 | 0.0233 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0184 ± 0.0044 | 1.46 | 0.0176 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0216 ± 0.0037 | 1.72 | 0.0219 |
| sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0321 ± 0.0064 | 2.56 | 0.0315 |

**RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.2325 ± 0.0340 | +18.54 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.2277 ± 0.0345 | +18.15 | 0/10 |
| bope − pbo_v2_beta1 | 10 | +0.2337 ± 0.0342 | +18.63 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.2304 ± 0.0351 | +18.37 | 0/10 |
| bope − sim_design_composite_v2_beta1_exacth | 10 | +0.2200 ± 0.0365 | +17.53 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | -0.0048 ± 0.0059 | -0.38 | 7/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | +0.0012 ± 0.0055 | +0.09 | 6/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0021 ± 0.0044 | -0.17 | 7/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0126 ± 0.0072 | -1.00 | 7/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | +0.0060 ± 0.0043 | +0.48 | 2/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | +0.0027 ± 0.0049 | +0.22 | 4/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 10 | -0.0078 ± 0.0070 | -0.62 | 7/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0032 ± 0.0046 | -0.26 | 7/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0137 ± 0.0073 | -1.09 | 6/10 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0105 ± 0.0066 | -0.84 | 6/10 |

**RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.01254**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1174 ± 0.0061 | 9.36 | 0.1133 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0156 ± 0.0043 | 1.24 | 0.0100 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0083 ± 0.0017 | 0.66 | 0.0076 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0108 ± 0.0030 | 0.86 | 0.0074 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0076 ± 0.0011 | 0.60 | 0.0065 |
| sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0057 ± 0.0012 | 0.46 | 0.0043 |

**RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.1018 ± 0.0061 | +8.12 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.1091 ± 0.0062 | +8.70 | 0/10 |
| bope − pbo_v2_beta1 | 10 | +0.1066 ± 0.0073 | +8.49 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.1098 ± 0.0064 | +8.76 | 0/10 |
| bope − sim_design_composite_v2_beta1_exacth | 10 | +0.1117 ± 0.0066 | +8.90 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | +0.0073 ± 0.0038 | +0.58 | 4/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | +0.0048 ± 0.0054 | +0.38 | 3/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0080 ± 0.0039 | +0.64 | 3/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0099 ± 0.0041 | +0.79 | 1/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | -0.0026 ± 0.0039 | -0.20 | 6/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | +0.0007 ± 0.0019 | +0.06 | 5/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 10 | +0.0025 ± 0.0023 | +0.20 | 2/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0033 ± 0.0036 | +0.26 | 6/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0051 ± 0.0030 | +0.41 | 5/10 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0018 ± 0.0012 | +0.15 | 2/10 |

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
