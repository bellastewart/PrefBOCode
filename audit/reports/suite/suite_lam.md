# Audit report — /pscratch/sd/i/istewart/prefbo_runs/suite_lam

Generated 2026-11-30 16:11 by `audit/audit.py` (audit seed 20261130). Logs: 600 runs, 12 task(s). Code dir: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521_suite` (snapshot bdad7f6e3f9c). Wall time 139 s.

## Verdict: **WARN**

| check | status | FAIL | CANNOT AUDIT | WARN | not checkable |
| --- | --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | WARN | 0 | 0 | 25 | 0 |
| B. Simulated human (calibration, orientation, dependence, query quality) | WARN | 0 | 0 | 19 | 0 |
| C. Information access and budgets | WARN | 0 | 0 | 13 | 0 |
| D. Completeness, balance, mixtures | WARN | 0 | 0 | 1 | 1 |
| E. Model health | WARN | 0 | 0 | 17 | 2 |
| F. Determinism (reruns) | PASS | 0 | 0 | 0 | 0 |
| G. Statistics (independent recomputation) | WARN | 0 | 0 | 2 | 1 |
| H. Metamorphic tests on the code | NA | 0 | 0 | 0 | 1 |

## A. Ground truth (U, regret, optimum, reference levels) — WARN

- **WARN** RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100: no BOPE floor — argmax of g∘h has regret 0.83 s under U; this task cannot separate methods that learn a from BOPE
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100: 4 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1081, centre 0.0411, BOPE floor 0.0078)
  - bope (0.0093, n = 10): best of 58 random; ours_v2_beta1 (0.0029, n = 10): best of 217 random; pbo_v2_beta1 (0.0032, n = 10): best of 200 random; sim_design_composite_v2_beta1 (0.0026, n = 10): best of 219 random
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100: boundary optimum — 3/7 coordinates of x* on a bound; best cube corner has regret 3.7 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1227, centre 0.0405, BOPE floor 0.0315)
  - bope (0.0325, n = 10): best of 58 random
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100: near-deterministic human — sd(U)/s = 29.9, range(U)/s = 182, random pairs answered against the true order 1.4 % of the time; latent variance 892 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.3964, centre 0.2419, BOPE floor 0.2826)
  - bope (0.2631, n = 10): centre, best of 66 random
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100: near-deterministic human — sd(U)/s = 8.5, range(U)/s = 54, random pairs answered against the true order 4.6 % of the time; latent variance 72 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100: near-deterministic human — sd(U)/s = 12.1, range(U)/s = 89, random pairs answered against the true order 3.4 % of the time; latent variance 146 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1671, centre 0.0546, BOPE floor 0.0941)
  - bope (0.0940, n = 10): centre, best of 58 random
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100: near-deterministic human — sd(U)/s = 15.5, range(U)/s = 96, random pairs answered against the true order 2.6 % of the time; latent variance 241 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1916, centre 0.1517, BOPE floor 0.1253)
  - bope (0.1174, n = 10): best of 66 random
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100: near-deterministic human — sd(U)/s = 22.1, range(U)/s = 135, random pairs answered against the true order 1.8 % of the time; latent variance 487 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.2696, centre 0.0967, BOPE floor 0.2331)
  - bope (0.2310, n = 10): centre, best of 58 random
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100: boundary optimum — 3/6 coordinates of x* on a bound; best cube corner has regret 5.9 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100: near-deterministic human — sd(U)/s = 10.4, range(U)/s = 76, random pairs answered against the true order 4.5 % of the time; latent variance 108 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.6863, centre 1.1787, BOPE floor 0.1810)
  - bope (0.8203, n = 10): best of 64 random, best corner
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100: boundary optimum — 3/6 coordinates of x* on a bound; best cube corner has regret 9.2 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100: near-deterministic human — sd(U)/s = 12.2, range(U)/s = 89, random pairs answered against the true order 3.5 % of the time; latent variance 148 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 1.0633, centre 1.3330, BOPE floor 0.4979)
  - bope (1.6690, n = 10): centre, best of 64 random, best corner
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100: boundary optimum — 3/6 coordinates of x* on a bound; best cube corner has regret 15.9 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100: near-deterministic human — sd(U)/s = 16.8, range(U)/s = 114, random pairs answered against the true order 2.4 % of the time; latent variance 283 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 1.8462, centre 1.6705, BOPE floor 1.1605)
  - bope (3.3953, n = 10): centre, best of 64 random, best corner
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100: boundary optimum — 3/6 coordinates of x* on a bound; best cube corner has regret 29.6 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100: near-deterministic human — sd(U)/s = 27.9, range(U)/s = 172, random pairs answered against the true order 1.5 % of the time; latent variance 776 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 3.4377, centre 2.3712, BOPE floor 2.5116)
  - bope (6.8737, n = 10): centre, best of 64 random, best corner
- **INFO** recomputed: U at 6000 recommendations (max |diff| 3.6e-15), 6000 regrets (max 3.6e-15), 14697 simulation outputs (max 1.1e-15), 0 oracle values (max 0.0e+00)
- PASS × 135 (e.g. RE41: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00))

**Reference levels per task (regret in U units and in noise scales s; all from the audit's own optimum)**

| task | s | sd(U)/s | BT error, random pairs | x* coords on bound | BOPE floor | best corner | centre |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | 0.00940 | 5.2 | 7.3 % | 0/3 | 0.0078 (0.8 s) | 0.1081 (11.5 s) | 0.0411 (4 s) |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | 0.01254 | 5.2 | 7.3 % | 3/7 | 0.0155 (1.2 s) | 0.0462 (3.7 s) | 0.0923 (7 s) |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | 0.00940 | 7.3 | 5.4 % | 0/3 | 0.0315 (3.4 s) | 0.1227 (13.1 s) | 0.0405 (4 s) |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | 0.01254 | 29.9 | 1.4 % | 2/7 | 0.2826 (22.5 s) | 0.3964 (31.6 s) | 0.2419 (19 s) |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | 0.01254 | 8.5 | 4.6 % | 2/7 | 0.0489 (3.9 s) | 0.0915 (7.3 s) | 0.1089 (9 s) |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | 0.00940 | 12.1 | 3.4 % | 0/3 | 0.0941 (10.0 s) | 0.1671 (17.8 s) | 0.0546 (6 s) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | 0.01254 | 15.5 | 2.6 % | 2/7 | 0.1253 (10.0 s) | 0.1916 (15.3 s) | 0.1517 (12 s) |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | 0.00940 | 22.1 | 1.8 % | 0/3 | 0.2331 (24.8 s) | 0.2696 (28.7 s) | 0.0967 (10 s) |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | 0.11597 | 10.4 | 4.5 % | 3/6 | 0.1810 (1.6 s) | 0.6863 (5.9 s) | 1.1787 (10 s) |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | 0.11597 | 12.2 | 3.5 % | 3/6 | 0.4979 (4.3 s) | 1.0633 (9.2 s) | 1.3330 (11 s) |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | 0.11597 | 16.8 | 2.4 % | 3/6 | 1.1605 (10.0 s) | 1.8462 (15.9 s) | 1.6705 (14 s) |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | 0.11597 | 27.9 | 1.5 % | 3/6 | 2.5116 (21.7 s) | 3.4377 (29.6 s) | 2.3712 (20 s) |

**Methods against the reference levels (design count N = N_S + 2 N_D; 'seeds below' = seeds whose final regret is below the level)**

| task | method | seeds | mean final regret | N | E[best of N random] | seeds below best corner | seeds below BOPE floor | levels NOT beaten in mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | bope | 10 | 0.0093 | 58 | 0.0059 | 10/10 | 5/10 | best of 58 random |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0029 | 217 | 0.0022 | 10/10 | 10/10 | best of 217 random |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0020 | 199 | 0.0024 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0032 | 200 | 0.0024 | 10/10 | 10/10 | best of 200 random |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0.0026 | 219 | 0.0022 | 10/10 | 10/10 | best of 219 random |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | bope | 10 | 0.0162 | 66 | 0.0496 | 10/10 | 8/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0081 | 225 | 0.0374 | 10/10 | 8/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0104 | 195 | 0.0386 | 10/10 | 9/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0112 | 200 | 0.0384 | 10/10 | 8/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0.0094 | 234 | 0.0371 | 10/10 | 9/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | bope | 10 | 0.0325 | 58 | 0.0068 | 10/10 | 5/10 | best of 58 random |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0023 | 224 | 0.0027 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0012 | 199 | 0.0029 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0014 | 200 | 0.0029 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0.0018 | 224 | 0.0027 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | bope | 10 | 0.2631 | 66 | 0.0913 | 10/10 | 9/10 | centre, best of 66 random |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0099 | 222 | 0.0645 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0119 | 195 | 0.0668 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0076 | 200 | 0.0664 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0.0103 | 232 | 0.0638 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | bope | 10 | 0.0468 | 66 | 0.0547 | 10/10 | 9/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0062 | 225 | 0.0404 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0086 | 192 | 0.0419 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0040 | 200 | 0.0415 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0.0080 | 237 | 0.0399 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | bope | 10 | 0.0940 | 58 | 0.0110 | 10/10 | 5/10 | centre, best of 58 random |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0006 | 220 | 0.0046 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0045 | 195 | 0.0050 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0007 | 200 | 0.0049 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0.0022 | 220 | 0.0046 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | bope | 10 | 0.1174 | 66 | 0.0682 | 10/10 | 9/10 | best of 66 random |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0156 | 218 | 0.0499 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0083 | 194 | 0.0514 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0108 | 200 | 0.0510 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0.0076 | 230 | 0.0493 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | bope | 10 | 0.2310 | 58 | 0.0203 | 8/10 | 5/10 | centre, best of 58 random |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0012 | 212 | 0.0088 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0009 | 197 | 0.0092 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0006 | 200 | 0.0091 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0.0009 | 233 | 0.0083 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | bope | 10 | 0.8203 | 64 | 0.5556 | 4/10 | 3/10 | best of 64 random, best corner |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0601 | 231 | 0.4169 | 10/10 | 9/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0476 | 192 | 0.4349 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0611 | 200 | 0.4309 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0.1047 | 242 | 0.4125 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | bope | 10 | 1.6690 | 64 | 0.6332 | 3/10 | 3/10 | centre, best of 64 random, best corner |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0503 | 222 | 0.4785 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0552 | 193 | 0.4940 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0316 | 200 | 0.4901 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0.0621 | 233 | 0.4733 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | bope | 10 | 3.3953 | 64 | 0.7592 | 3/10 | 3/10 | centre, best of 64 random, best corner |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0373 | 228 | 0.5644 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0888 | 186 | 0.5914 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0599 | 200 | 0.5816 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0.0451 | 233 | 0.5616 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | bope | 10 | 6.8737 | 64 | 0.9671 | 3/10 | 3/10 | centre, best of 64 random, best corner |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0439 | 227 | 0.6959 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0353 | 191 | 0.7258 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0414 | 200 | 0.7177 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0.0769 | 234 | 0.6908 | 10/10 | 10/10 | – |

## B. Simulated human (calibration, orientation, dependence, query quality) — WARN

- **WARN** RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100: ours_v2_beta1_exacth [O] 21 % of pairs repeat an earlier pair of the same run
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100: ours_v2_beta1_exacth [D] 22 % of pairs repeat an earlier pair of the same run
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100: ours_v2_beta1_exacth [O] 56.2 % near-duplicate pairs (max-norm distance < 0.001); PairwiseGP merges points closer than 1e-4
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100: ours_v2_beta1_exacth [O] 31 % of pairs repeat an earlier pair of the same run
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100: sim_design_composite_v2_beta1 [D] 28 % of pairs repeat an earlier pair of the same run
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100: ours_v2_beta1_exacth [O] 2.4 % near-duplicate pairs (max-norm distance < 0.001); PairwiseGP merges points closer than 1e-4
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100: ours_v2_beta1_exacth [O] 21 % of pairs repeat an earlier pair of the same run
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100: for 2 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 78 % (median |gap| 12.0 s); ours_v2_beta1_exacth [O] 80 % (median |gap| 8.5 s)
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 85 % (median |gap| 14.2 s); ours_v2_beta1 [O] 74 % (median |gap| 4.0 s); ours_v2_beta1_exacth [O] 60 % (median |gap| 3.9 s)
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 78 % (median |gap| 12.0 s); ours_v2_beta1 [O] 57 % (median |gap| 3.7 s); ours_v2_beta1_exacth [O] 100 % (median |gap| 5.8 s)
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100: for 2 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 85 % (median |gap| 14.2 s); ours_v2_beta1 [O] 59 % (median |gap| 4.8 s)
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 85 % (median |gap| 14.2 s); ours_v2_beta1 [O] 67 % (median |gap| 4.8 s); ours_v2_beta1_exacth [O] 60 % (median |gap| 4.0 s)
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 78 % (median |gap| 12.0 s); ours_v2_beta1 [O] 52 % (median |gap| 4.6 s); ours_v2_beta1_exacth [O] 92 % (median |gap| 14.3 s)
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 85 % (median |gap| 14.2 s); ours_v2_beta1 [O] 64 % (median |gap| 5.0 s); ours_v2_beta1_exacth [O] 60 % (median |gap| 3.8 s)
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100: for 2 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 78 % (median |gap| 12.0 s); ours_v2_beta1 [O] 79 % (median |gap| 6.4 s)
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 77 % (median |gap| 24.2 s); ours_v2_beta1 [O] 81 % (median |gap| 18.4 s); ours_v2_beta1_exacth [O] 88 % (median |gap| 14.5 s)
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 77 % (median |gap| 24.2 s); ours_v2_beta1 [O] 95 % (median |gap| 18.7 s); ours_v2_beta1_exacth [O] 89 % (median |gap| 15.1 s)
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 77 % (median |gap| 24.2 s); ours_v2_beta1 [O] 92 % (median |gap| 17.5 s); ours_v2_beta1_exacth [O] 96 % (median |gap| 6.1 s)
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 77 % (median |gap| 24.2 s); ours_v2_beta1 [O] 97 % (median |gap| 18.5 s); ours_v2_beta1_exacth [O] 89 % (median |gap| 8.0 s)
- PASS × 86 (e.g. RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100: bope [O] n = 1000: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.81, agreement 0.938 vs expected 0.937, scale multiplier 0.99))
- **PASS** all O-comparisons pooled (n = 12731, 1000 independent human draws (seed × comparison index) shared across runs): cluster-robust z = -0.38, p = 0.702 (naive z assuming independent runs: -0.83)
- **PASS** all D-comparisons pooled (n = 47269, 1000 independent human draws (seed × comparison index) shared across runs): cluster-robust z = +0.70, p = 0.486 (naive z assuming independent runs: +3.86)

**Simulated human: calibration, orientation, dependence (per task, method, query type)**

| task | method | type | n | observed P(first) | expected | z | agreement with true order (obs / exp) | fitted 1/s multiplier | dependence on a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | bope | O | 1000 | 0.520 | 0.515 | +0.81 (z) | 0.938 / 0.937 | 0.99 (p=0.94) | weight of a: 0.01 (should be 0; LR p = 0.89; logL(g) − logL(g + a) = +47.6) |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | ours_v2_beta1 | D | 980 | 0.518 | 0.520 | -0.11 (z) | 0.671 / 0.680 | 1.10 (p=0.39) | weight of a: 1.02 (should be 1; LR p = 0.77; logL(U) − logL(g∘h only) = +127.7) |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | ours_v2_beta1 | O | 20 | 0.600 | 0.604 | -0.05 (MC) | 0.800 / 0.781 | 0.97 (p=0.97) | weight of a: -0.12 (should be 0; LR p = 0.56; logL(g) − logL(g + a) = +9.7) |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 995 | 0.510 | 0.506 | +0.29 (z) | 0.671 / 0.675 | 1.07 (p=0.55) | weight of a: 0.97 (should be 1; LR p = 0.59; logL(U) − logL(g∘h only) = +166.8) |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 5 | 0.400 | 0.457 | -0.63 (MC) | 1.000 / 0.941 | 20.00 (p=0.41) | weight of a: -2.58 (should be 0; LR p = 0.58; logL(g) − logL(g + a) = +0.1) |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.510 | 0.516 | -0.44 (z) | 0.716 / 0.702 | 1.10 (p=0.35) | weight of a: 1.01 (should be 1; LR p = 0.86; logL(U) − logL(g∘h only) = +222.4) |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 0.507 | 0.508 | -0.07 (z) | 0.676 / 0.675 | 1.11 (p=0.34) | weight of a: 1.01 (should be 1; LR p = 0.86; logL(U) − logL(g∘h only) = +140.6) |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | bope | O | 1000 | 0.521 | 0.526 | -0.91 (z) | 0.962 / 0.960 | 1.10 (p=0.52) | weight of a: 0.18 (should be 0; LR p = 0.027; logL(g) − logL(g + a) = +29.2) |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1 | D | 981 | 0.547 | 0.531 | +1.32 (z) | 0.731 / 0.742 | 0.93 (p=0.43) | weight of a: 1.01 (should be 1; LR p = 0.9; logL(U) − logL(g∘h only) = +174.6) |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1 | O | 19 | 0.632 | 0.642 | -0.23 (MC) | 1.000 / 0.956 | 20.00 (p=0.18) | weight of a: 0.22 (should be 0; LR p = 0.56; logL(g) − logL(g + a) = +0.2) |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 975 | 0.548 | 0.530 | +1.34 (z) | 0.737 / 0.732 | 1.03 (p=0.73) | weight of a: 1.03 (should be 1; LR p = 0.65; logL(U) − logL(g∘h only) = +196.6) |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 25 | 0.280 | 0.333 | -1.02 (MC) | 0.920 / 0.901 | 1.46 (p=0.5) | weight of a: -0.16 (should be 0; LR p = 0.38; logL(g) − logL(g + a) = +27.2) |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.502 | 0.511 | -0.69 (z) | 0.749 / 0.747 | 1.05 (p=0.55) | weight of a: 0.97 (should be 1; LR p = 0.67; logL(U) − logL(g∘h only) = +179.3) |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 0.522 | 0.511 | +0.94 (z) | 0.775 / 0.777 | 1.07 (p=0.43) | weight of a: 0.94 (should be 1; LR p = 0.38; logL(U) − logL(g∘h only) = +224.1) |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | bope | O | 1000 | 0.520 | 0.515 | +0.81 (z) | 0.938 / 0.937 | 0.99 (p=0.94) | weight of a: 0.01 (should be 0; LR p = 0.89; logL(g) − logL(g + a) = +159.4) |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | ours_v2_beta1 | D | 977 | 0.522 | 0.520 | +0.13 (z) | 0.693 / 0.695 | 1.09 (p=0.43) | weight of a: 1.09 (should be 1; LR p = 0.06; logL(U) − logL(g∘h only) = +320.3) |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | ours_v2_beta1 | O | 23 | 0.522 | 0.495 | +0.49 (MC) | 0.913 / 0.896 | 1.09 (p=0.87) | weight of a: -0.21 (should be 0; LR p = 0.27; logL(g) − logL(g + a) = +27.6) |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 997 | 0.511 | 0.500 | +0.75 (z) | 0.687 / 0.690 | 1.04 (p=0.69) | weight of a: 1.00 (should be 1; LR p = 0.94; logL(U) − logL(g∘h only) = +334.4) |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 3 | 0.667 | 0.654 | +0.19 (MC) | 1.000 / 0.988 | 10.55 (p=0.78) | weight of a: 1.29 (should be 0; LR p = 0.87; logL(g) − logL(g + a) = -0.0) |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.513 | 0.510 | +0.24 (z) | 0.693 / 0.708 | 0.99 (p=0.92) | weight of a: 0.96 (should be 1; LR p = 0.19; logL(U) − logL(g∘h only) = +401.2) |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 0.527 | 0.522 | +0.36 (z) | 0.680 / 0.675 | 1.04 (p=0.71) | weight of a: 1.01 (should be 1; LR p = 0.85; logL(U) − logL(g∘h only) = +302.2) |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | bope | O | 1000 | 0.521 | 0.526 | -0.91 (z) | 0.962 / 0.960 | 1.10 (p=0.52) | weight of a: 0.02 (should be 0; LR p = 0.027; logL(g) − logL(g + a) = +909.6) |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | ours_v2_beta1 | D | 978 | 0.520 | 0.515 | +0.46 (z) | 0.785 / 0.792 | 1.06 (p=0.57) | weight of a: 0.99 (should be 1; LR p = 0.91; logL(U) − logL(g∘h only) = +585.6) |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | ours_v2_beta1 | O | 22 | 0.682 | 0.607 | +1.24 (MC) | 1.000 / 0.877 | 20.00 (p=0.017) | weight of a: 0.01 (should be 0; LR p = 0.75; logL(g) − logL(g + a) = +48.3) |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 975 | 0.565 | 0.553 | +1.08 (z) | 0.815 / 0.817 | 0.93 (p=0.43) | weight of a: 0.92 (should be 1; LR p = 0.15; logL(U) − logL(g∘h only) = +616.7) |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 25 | 0.360 | 0.406 | -0.78 (MC) | 0.960 / 0.875 | 9.43 (p=0.021) | weight of a: -0.02 (should be 0; LR p = 0.34; logL(g) − logL(g + a) = +218.4) |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.529 | 0.527 | +0.21 (z) | 0.788 / 0.795 | 1.01 (p=0.95) | weight of a: 0.93 (should be 1; LR p = 0.25; logL(U) − logL(g∘h only) = +515.7) |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 0.533 | 0.525 | +0.72 (z) | 0.801 / 0.804 | 1.00 (p=0.96) | weight of a: 1.17 (should be 1; LR p = 0.0089; logL(U) − logL(g∘h only) = +630.2) |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | bope | O | 1000 | 0.521 | 0.526 | -0.91 (z) | 0.962 / 0.960 | 1.10 (p=0.52) | weight of a: 0.09 (should be 0; LR p = 0.027; logL(g) − logL(g + a) = +113.5) |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | ours_v2_beta1 | D | 976 | 0.532 | 0.516 | +1.26 (z) | 0.748 / 0.758 | 0.96 (p=0.63) | weight of a: 0.97 (should be 1; LR p = 0.62; logL(U) − logL(g∘h only) = +293.9) |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | ours_v2_beta1 | O | 24 | 0.625 | 0.593 | +0.65 (MC) | 0.958 / 0.926 | 1.71 (p=0.35) | weight of a: -0.00 (should be 0; LR p = 0.96; logL(g) − logL(g + a) = +18.0) |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 958 | 0.527 | 0.520 | +0.54 (z) | 0.770 / 0.765 | 0.96 (p=0.69) | weight of a: 1.03 (should be 1; LR p = 0.58; logL(U) − logL(g∘h only) = +344.1) |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 42 | 0.381 | 0.398 | -0.41 (MC) | 0.952 / 0.901 | 2.02 (p=0.14) | weight of a: -0.04 (should be 0; LR p = 0.61; logL(g) − logL(g + a) = +79.8) |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.535 | 0.518 | +1.37 (z) | 0.765 / 0.765 | 1.10 (p=0.27) | weight of a: 1.03 (should be 1; LR p = 0.47; logL(U) − logL(g∘h only) = +367.2) |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 0.519 | 0.518 | +0.10 (z) | 0.769 / 0.783 | 0.93 (p=0.41) | weight of a: 0.98 (should be 1; LR p = 0.76; logL(U) − logL(g∘h only) = +374.4) |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | bope | O | 1000 | 0.520 | 0.515 | +0.81 (z) | 0.938 / 0.937 | 0.99 (p=0.94) | weight of a: 0.00 (should be 0; LR p = 0.89; logL(g) − logL(g + a) = +499.0) |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1 | D | 977 | 0.527 | 0.517 | +0.74 (z) | 0.714 / 0.690 | 1.22 (p=0.095) | weight of a: 1.00 (should be 1; LR p = 0.93; logL(U) − logL(g∘h only) = +387.2) |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1 | O | 23 | 0.609 | 0.664 | -0.95 (MC) | 0.957 / 0.888 | 1.32 (p=0.63) | weight of a: -0.07 (should be 0; LR p = 0.29; logL(g) − logL(g + a) = +96.8) |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 976 | 0.517 | 0.498 | +1.49 (z) | 0.698 / 0.704 | 0.98 (p=0.84) | weight of a: 1.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +428.4) |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 24 | 0.292 | 0.297 | -0.18 (MC) | 1.000 / 0.968 | 20.00 (p=0.17) | weight of a: -0.20 (should be 0; LR p = 0.49; logL(g) − logL(g + a) = +6.4) |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.530 | 0.521 | +0.67 (z) | 0.700 / 0.700 | 1.10 (p=0.39) | weight of a: 0.96 (should be 1; LR p = 0.28; logL(U) − logL(g∘h only) = +433.3) |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 0.504 | 0.502 | +0.15 (z) | 0.668 / 0.692 | 0.85 (p=0.16) | weight of a: 0.90 (should be 1; LR p = 0.025; logL(U) − logL(g∘h only) = +373.5) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | bope | O | 1000 | 0.521 | 0.526 | -0.91 (z) | 0.962 / 0.960 | 1.10 (p=0.52) | weight of a: 0.04 (should be 0; LR p = 0.027; logL(g) − logL(g + a) = +356.0) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | D | 961 | 0.531 | 0.506 | +2.07 (z) | 0.771 / 0.780 | 0.96 (p=0.62) | weight of a: 1.06 (should be 1; LR p = 0.28; logL(U) − logL(g∘h only) = +461.4) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | O | 39 | 0.590 | 0.594 | -0.10 (MC) | 0.949 / 0.901 | 3.15 (p=0.076) | weight of a: -0.03 (should be 0; LR p = 0.36; logL(g) − logL(g + a) = +143.6) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 970 | 0.537 | 0.522 | +1.25 (z) | 0.792 / 0.775 | 1.11 (p=0.26) | weight of a: 0.99 (should be 1; LR p = 0.85; logL(U) − logL(g∘h only) = +519.5) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 30 | 0.267 | 0.366 | -2.04 (MC) | 0.933 / 0.895 | 4.22 (p=0.073) | weight of a: -0.05 (should be 0; LR p = 0.33; logL(g) − logL(g + a) = +150.8) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.532 | 0.514 | +1.54 (z) | 0.779 / 0.766 | 1.20 (p=0.054) | weight of a: 1.00 (should be 1; LR p = 0.99; logL(U) − logL(g∘h only) = +407.1) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 0.514 | 0.512 | +0.17 (z) | 0.784 / 0.798 | 0.89 (p=0.21) | weight of a: 0.90 (should be 1; LR p = 0.067; logL(U) − logL(g∘h only) = +413.4) |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | bope | O | 1000 | 0.520 | 0.515 | +0.81 (z) | 0.938 / 0.937 | 0.99 (p=0.94) | weight of a: 0.00 (should be 0; LR p = 0.89; logL(g) − logL(g + a) = +1354.0) |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | ours_v2_beta1 | D | 972 | 0.515 | 0.519 | -0.24 (z) | 0.711 / 0.714 | 0.89 (p=0.31) | weight of a: 0.91 (should be 1; LR p = 0.057; logL(U) − logL(g∘h only) = +530.5) |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | ours_v2_beta1 | O | 28 | 0.607 | 0.611 | -0.11 (MC) | 0.964 / 0.944 | 3.87 (p=0.16) | weight of a: -0.03 (should be 0; LR p = 0.41; logL(g) − logL(g + a) = +201.4) |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 984 | 0.487 | 0.499 | -0.96 (z) | 0.709 / 0.706 | 0.93 (p=0.52) | weight of a: 1.00 (should be 1; LR p = 0.99; logL(U) − logL(g∘h only) = +553.7) |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 16 | 0.688 | 0.477 | +2.04 (MC) | 0.688 / 0.669 | 20.00 (p=0.17) | weight of a: -0.07 (should be 0; LR p = 0.97; logL(g) − logL(g + a) = +7.9) |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.536 | 0.528 | +0.62 (z) | 0.725 / 0.706 | 1.05 (p=0.68) | weight of a: 1.03 (should be 1; LR p = 0.54; logL(U) − logL(g∘h only) = +544.8) |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 0.525 | 0.518 | +0.55 (z) | 0.756 / 0.749 | 1.14 (p=0.31) | weight of a: 1.07 (should be 1; LR p = 0.25; logL(U) − logL(g∘h only) = +517.6) |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | bope | O | 1000 | 0.516 | 0.521 | -0.80 (z) | 0.927 / 0.930 | 1.02 (p=0.86) | weight of a: 0.00 (should be 0; LR p = 0.95; logL(g) − logL(g + a) = +242.2) |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | ours_v2_beta1 | D | 963 | 0.536 | 0.524 | +0.89 (z) | 0.749 / 0.729 | 1.28 (p=0.011) | weight of a: 1.14 (should be 1; LR p = 0.08; logL(U) − logL(g∘h only) = +158.1) |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | ours_v2_beta1 | O | 37 | 0.865 | 0.834 | +1.15 (MC) | 0.946 / 0.963 | 1.11 (p=0.86) | weight of a: 1.00 (should be 0; LR p = 0.47; logL(g) − logL(g + a) = -0.3) |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 959 | 0.539 | 0.528 | +0.84 (z) | 0.723 / 0.740 | 1.03 (p=0.73) | weight of a: 1.04 (should be 1; LR p = 0.61; logL(U) − logL(g∘h only) = +127.3) |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 41 | 0.659 | 0.639 | +0.91 (MC) | 0.927 / 0.972 | 0.52 (p=0.15) | weight of a: 1.17 (should be 0; LR p = 0.33; logL(g) − logL(g + a) = -0.5) |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.542 | 0.531 | +0.87 (z) | 0.750 / 0.730 | 1.26 (p=0.014) | weight of a: 1.13 (should be 1; LR p = 0.072; logL(U) − logL(g∘h only) = +165.2) |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 0.522 | 0.520 | +0.17 (z) | 0.727 / 0.728 | 1.00 (p=0.97) | weight of a: 1.06 (should be 1; LR p = 0.44; logL(U) − logL(g∘h only) = +145.9) |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | bope | O | 1000 | 0.516 | 0.521 | -0.80 (z) | 0.927 / 0.930 | 1.02 (p=0.86) | weight of a: 0.00 (should be 0; LR p = 0.95; logL(g) − logL(g + a) = +675.0) |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | ours_v2_beta1 | D | 941 | 0.545 | 0.531 | +1.13 (z) | 0.766 / 0.759 | 1.12 (p=0.22) | weight of a: 1.05 (should be 1; LR p = 0.45; logL(U) − logL(g∘h only) = +250.8) |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | ours_v2_beta1 | O | 59 | 0.763 | 0.760 | +0.28 (MC) | 1.000 / 0.995 | 19.65 (p=0.43) | weight of a: 0.06 (should be 0; LR p = 0.85; logL(g) − logL(g + a) = +6.9) |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 964 | 0.525 | 0.523 | +0.12 (z) | 0.752 / 0.756 | 1.03 (p=0.78) | weight of a: 0.95 (should be 1; LR p = 0.28; logL(U) − logL(g∘h only) = +276.9) |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 36 | 0.667 | 0.666 | +0.02 (MC) | 0.972 / 0.972 | 0.64 (p=0.48) | weight of a: -0.50 (should be 0; LR p = 0.36; logL(g) − logL(g + a) = +3.3) |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.537 | 0.517 | +1.57 (z) | 0.762 / 0.744 | 1.06 (p=0.54) | weight of a: 0.99 (should be 1; LR p = 0.89; logL(U) − logL(g∘h only) = +290.0) |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 0.531 | 0.532 | -0.11 (z) | 0.761 / 0.760 | 1.07 (p=0.47) | weight of a: 0.97 (should be 1; LR p = 0.61; logL(U) − logL(g∘h only) = +237.9) |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | bope | O | 1000 | 0.516 | 0.521 | -0.80 (z) | 0.927 / 0.930 | 1.02 (p=0.86) | weight of a: 0.00 (should be 0; LR p = 0.95; logL(g) − logL(g + a) = +1744.1) |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1 | D | 960 | 0.539 | 0.530 | +0.71 (z) | 0.752 / 0.755 | 0.91 (p=0.36) | weight of a: 0.99 (should be 1; LR p = 0.87; logL(U) − logL(g∘h only) = +500.9) |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1 | O | 40 | 0.825 | 0.824 | +0.07 (MC) | 1.000 / 0.992 | 20.00 (p=0.42) | weight of a: 0.04 (should be 0; LR p = 0.81; logL(g) − logL(g + a) = +25.3) |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 930 | 0.518 | 0.534 | -1.27 (z) | 0.782 / 0.764 | 1.06 (p=0.57) | weight of a: 1.02 (should be 1; LR p = 0.62; logL(U) − logL(g∘h only) = +677.7) |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 70 | 0.586 | 0.584 | +0.13 (MC) | 1.000 / 0.991 | 20.00 (p=0.25) | weight of a: 0.19 (should be 0; LR p = 0.37; logL(g) − logL(g + a) = +13.2) |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.524 | 0.515 | +0.72 (z) | 0.756 / 0.761 | 1.00 (p=0.98) | weight of a: 0.97 (should be 1; LR p = 0.4; logL(U) − logL(g∘h only) = +589.3) |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 0.569 | 0.547 | +1.92 (z) | 0.782 / 0.797 | 0.92 (p=0.35) | weight of a: 0.98 (should be 1; LR p = 0.59; logL(U) − logL(g∘h only) = +847.0) |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | bope | O | 1000 | 0.516 | 0.521 | -0.80 (z) | 0.927 / 0.930 | 1.02 (p=0.86) | weight of a: 0.00 (should be 0; LR p = 0.95; logL(g) − logL(g + a) = +5537.5) |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | ours_v2_beta1 | D | 967 | 0.518 | 0.521 | -0.22 (z) | 0.766 / 0.775 | 0.89 (p=0.25) | weight of a: 1.02 (should be 1; LR p = 0.67; logL(U) − logL(g∘h only) = +788.2) |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | ours_v2_beta1 | O | 33 | 0.818 | 0.785 | +3.08 (MC) | 0.970 / 0.996 | 0.42 (p=0.059) | weight of a: 0.05 (should be 0; LR p = 0.43; logL(g) − logL(g + a) = +131.5) |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 953 | 0.551 | 0.536 | +1.24 (z) | 0.783 / 0.777 | 0.96 (p=0.69) | weight of a: 1.00 (should be 1; LR p = 0.96; logL(U) − logL(g∘h only) = +1119.9) |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 47 | 0.596 | 0.602 | -0.38 (MC) | 0.957 / 0.983 | 0.64 (p=0.25) | weight of a: 0.01 (should be 0; LR p = 0.8; logL(g) − logL(g + a) = +124.3) |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.505 | 0.505 | -0.01 (z) | 0.781 / 0.772 | 1.08 (p=0.41) | weight of a: 1.00 (should be 1; LR p = 0.98; logL(U) − logL(g∘h only) = +1187.8) |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 0.542 | 0.532 | +0.96 (z) | 0.819 / 0.807 | 0.99 (p=0.92) | weight of a: 1.00 (should be 1; LR p = 0.95; logL(U) − logL(g∘h only) = +1184.4) |

**Query quality**

| task | method | type | n | foregone (|gap| > 3 s) | median |gap| / s | near-duplicate | repeated pair | comparison designs on a cube vertex |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | bope | O | 1000 | 78 % | 12.0 | 0.0 % | 0 % | – |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | ours_v2_beta1 | D | 980 | 19 % | 0.4 | 0.0 % | 15 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | ours_v2_beta1 | O | 20 | 35 % | 0.9 | 0.0 % | 0 % | – |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 995 | 16 % | 0.4 | 0.0 % | 12 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 5 | 80 % | 8.5 | 0.0 % | 0 % | – |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 20 % | 0.5 | 0.0 % | 8 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 18 % | 0.4 | 0.0 % | 12 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | bope | O | 1000 | 85 % | 14.2 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1 | D | 981 | 22 % | 0.8 | 0.0 % | 9 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1 | O | 19 | 74 % | 4.0 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 975 | 22 % | 0.8 | 0.0 % | 12 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 25 | 60 % | 3.9 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 24 % | 0.9 | 0.0 % | 9 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 32 % | 1.2 | 0.0 % | 16 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | bope | O | 1000 | 78 % | 12.0 | 0.0 % | 0 % | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | ours_v2_beta1 | D | 977 | 20 % | 0.5 | 0.0 % | 12 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | ours_v2_beta1 | O | 23 | 57 % | 3.7 | 0.0 % | 0 % | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 997 | 20 % | 0.5 | 0.0 % | 10 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 3 | 100 % | 5.8 | 0.0 % | 0 % | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 19 % | 0.6 | 0.0 % | 10 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 19 % | 0.4 | 0.0 % | 18 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | bope | O | 1000 | 85 % | 14.2 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | ours_v2_beta1 | D | 978 | 38 % | 1.4 | 0.0 % | 14 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | ours_v2_beta1 | O | 22 | 59 % | 4.8 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 975 | 43 % | 1.9 | 0.0 % | 10 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 25 | 48 % | 2.3 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 36 % | 1.4 | 0.0 % | 10 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 41 % | 1.5 | 0.0 % | 13 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | bope | O | 1000 | 85 % | 14.2 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | ours_v2_beta1 | D | 976 | 27 % | 1.0 | 0.0 % | 9 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | ours_v2_beta1 | O | 24 | 67 % | 4.8 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 958 | 30 % | 1.0 | 0.0 % | 8 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 42 | 60 % | 4.0 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 28 % | 1.1 | 0.0 % | 10 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 34 % | 1.2 | 0.0 % | 16 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | bope | O | 1000 | 78 % | 12.0 | 0.0 % | 0 % | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1 | D | 977 | 22 % | 0.4 | 0.0 % | 14 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1 | O | 23 | 52 % | 4.6 | 0.0 % | 4 % | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 976 | 25 % | 0.4 | 0.0 % | 20 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 24 | 92 % | 14.3 | 0.0 % | 21 % | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 21 % | 0.5 | 0.0 % | 11 % | 1 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 21 % | 0.4 | 0.0 % | 19 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | bope | O | 1000 | 85 % | 14.2 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | D | 961 | 33 % | 1.3 | 0.0 % | 11 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | O | 39 | 64 % | 5.0 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 970 | 34 % | 1.1 | 0.0 % | 10 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 30 | 60 % | 3.8 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 32 % | 1.0 | 0.0 % | 9 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 39 % | 1.5 | 0.0 % | 12 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | bope | O | 1000 | 78 % | 12.0 | 0.0 % | 0 % | – |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | ours_v2_beta1 | D | 972 | 26 % | 0.5 | 0.0 % | 18 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | ours_v2_beta1 | O | 28 | 79 % | 6.4 | 0.0 % | 0 % | – |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 984 | 26 % | 0.4 | 0.0 % | 22 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 16 | 31 % | 0.0 | 56.2 % | 31 % | – |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 24 % | 0.5 | 0.0 % | 16 % | 1 % |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 36 % | 0.7 | 0.0 % | 28 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | bope | O | 1000 | 77 % | 24.2 | 0.0 % | 0 % | – |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | ours_v2_beta1 | D | 963 | 24 % | 0.7 | 0.0 % | 11 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | ours_v2_beta1 | O | 37 | 81 % | 18.4 | 0.0 % | 0 % | – |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 959 | 25 % | 0.8 | 0.0 % | 14 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 41 | 88 % | 14.5 | 2.4 % | 0 % | – |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 24 % | 0.7 | 0.0 % | 12 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 26 % | 0.7 | 0.0 % | 18 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | bope | O | 1000 | 77 % | 24.2 | 0.0 % | 0 % | – |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | ours_v2_beta1 | D | 941 | 30 % | 0.9 | 0.0 % | 10 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | ours_v2_beta1 | O | 59 | 95 % | 18.7 | 0.0 % | 10 % | – |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 964 | 28 % | 0.9 | 0.0 % | 13 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 36 | 89 % | 15.1 | 0.0 % | 0 % | – |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 26 % | 0.8 | 0.0 % | 14 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 32 % | 1.1 | 0.0 % | 15 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | bope | O | 1000 | 77 % | 24.2 | 0.0 % | 0 % | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1 | D | 960 | 32 % | 0.9 | 0.0 % | 16 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1 | O | 40 | 92 % | 17.5 | 0.0 % | 0 % | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 930 | 34 % | 1.0 | 0.0 % | 12 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 70 | 96 % | 6.1 | 0.0 % | 21 % | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 32 % | 0.9 | 0.0 % | 12 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 38 % | 1.4 | 0.0 % | 14 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | bope | O | 1000 | 77 % | 24.2 | 0.0 % | 0 % | – |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | ours_v2_beta1 | D | 967 | 35 % | 1.1 | 0.0 % | 14 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | ours_v2_beta1 | O | 33 | 97 % | 18.5 | 0.0 % | 0 % | – |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 953 | 37 % | 1.2 | 0.0 % | 17 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 47 | 89 % | 8.0 | 0.0 % | 0 % | – |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 34 % | 1.1 | 0.0 % | 18 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 44 % | 1.9 | 0.0 % | 19 % | 0 % |

**Binned reliability, all O-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 4650 | 0.001 | 0.000 | -1.01 |
| [0.02, 0.10) | 301 | 0.056 | 0.047 | -0.70 |
| [0.10, 0.30) | 465 | 0.207 | 0.215 | +0.44 |
| [0.30, 0.50) | 618 | 0.401 | 0.375 | -1.29 |
| [0.50, 0.70) | 600 | 0.596 | 0.613 | +0.86 |
| [0.70, 0.90) | 557 | 0.801 | 0.756 | -2.69 |
| [0.90, 0.98) | 366 | 0.948 | 0.975 | +2.40 |
| [0.98, 1.00) | 5174 | 1.000 | 1.000 | +1.56 |

**Binned reliability, all D-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 4999 | 0.002 | 0.002 | -0.82 |
| [0.02, 0.10) | 1734 | 0.054 | 0.051 | -0.54 |
| [0.10, 0.30) | 3771 | 0.211 | 0.198 | -2.00 |
| [0.30, 0.50) | 12283 | 0.423 | 0.440 | +3.85 |
| [0.50, 0.70) | 12024 | 0.576 | 0.591 | +3.25 |
| [0.70, 0.90) | 3818 | 0.790 | 0.788 | -0.23 |
| [0.90, 0.98) | 1731 | 0.945 | 0.949 | +0.74 |
| [0.98, 1.00) | 6909 | 0.998 | 0.998 | +0.46 |

## C. Information access and budgets — WARN

- **WARN** exact_h runs present ({'ours_v2_beta1_exacth': 120}): these read the TRUE h(x) at any design without a simulation being counted (N_S = 0 in the log). They are diagnostics with unlimited simulator access, not methods at the protocol's budget; never rank them with the others
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '58.0', 'ours_v2_beta1': '21.0', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '19.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '66.0', 'ours_v2_beta1': '29.2', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '34.3'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '58.0', 'ours_v2_beta1': '28.9', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '24.1'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '66.0', 'ours_v2_beta1': '26.5', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '31.5'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '66.0', 'ours_v2_beta1': '30.0', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '37.4'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '58.0', 'ours_v2_beta1': '24.5', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '19.6'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '66.0', 'ours_v2_beta1': '25.8', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '29.8'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '58.0', 'ours_v2_beta1': '18.0', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '33.4'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '64.0', 'ours_v2_beta1': '38.4', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '42.2'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '64.0', 'ours_v2_beta1': '33.9', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '33.1'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '64.0', 'ours_v2_beta1': '35.8', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '33.4'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '64.0', 'ours_v2_beta1': '33.7', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '34.2'}); a regret comparison at equal human budget is not at equal simulation budget
- **PASS** per-run information access, counts and budgets: 0 violation(s) in 600 runs
- **PASS** initial designs identical across methods (and λ) for the same problem/dimension/seed: 30/30 (problem, seed) cells consistent
- **PASS** methods without design comparisons are λ-invariant: 180/180 (method, seed) pairs have identical query sequences and labels across λ

**Query counts per task and method (mean [min–max] over seeds)**

| task | method | runs | N_S | N_O | N_D |
| --- | --- | --- | --- | --- | --- |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | bope | 10 | 58.0 [58–58] | 100.0 [100–100] | 0.0 [0–0] |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | ours_v2_beta1 | 10 | 21.0 [14–30] | 2.0 [0–6] | 98.0 [94–100] |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 0.5 [0–2] | 99.5 [98–100] |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 19.0 [11–30] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | bope | 10 | 66.0 [66–66] | 100.0 [100–100] | 0.0 [0–0] |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1 | 10 | 29.2 [24–36] | 1.9 [1–4] | 98.1 [96–99] |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 2.5 [1–5] | 97.5 [95–99] |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 34.3 [25–66] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | bope | 10 | 58.0 [58–58] | 100.0 [100–100] | 0.0 [0–0] |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | ours_v2_beta1 | 10 | 28.9 [15–58] | 2.3 [0–8] | 97.7 [92–100] |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 0.3 [0–1] | 99.7 [99–100] |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 24.1 [15–58] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | bope | 10 | 66.0 [66–66] | 100.0 [100–100] | 0.0 [0–0] |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | ours_v2_beta1 | 10 | 26.5 [21–43] | 2.2 [1–4] | 97.8 [96–99] |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 2.5 [1–4] | 97.5 [96–99] |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 31.5 [20–66] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | bope | 10 | 66.0 [66–66] | 100.0 [100–100] | 0.0 [0–0] |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | ours_v2_beta1 | 10 | 30.0 [21–66] | 2.4 [1–6] | 97.6 [94–99] |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 4.2 [1–13] | 95.8 [87–99] |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 37.4 [23–66] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | bope | 10 | 58.0 [58–58] | 100.0 [100–100] | 0.0 [0–0] |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1 | 10 | 24.5 [11–51] | 2.3 [0–6] | 97.7 [94–100] |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 2.4 [0–20] | 97.6 [80–100] |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 19.6 [11–30] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | bope | 10 | 66.0 [66–66] | 100.0 [100–100] | 0.0 [0–0] |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | 10 | 25.8 [21–35] | 3.9 [0–14] | 96.1 [86–100] |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 3.0 [1–7] | 97.0 [93–99] |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 29.8 [20–66] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | bope | 10 | 58.0 [58–58] | 100.0 [100–100] | 0.0 [0–0] |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | ours_v2_beta1 | 10 | 18.0 [14–23] | 2.8 [0–13] | 97.2 [87–100] |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 1.6 [0–10] | 98.4 [90–100] |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 33.4 [13–58] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | bope | 10 | 64.0 [64–64] | 100.0 [100–100] | 0.0 [0–0] |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | ours_v2_beta1 | 10 | 38.4 [23–64] | 3.7 [1–8] | 96.3 [92–99] |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 4.1 [1–13] | 95.9 [87–99] |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 42.2 [25–64] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | bope | 10 | 64.0 [64–64] | 100.0 [100–100] | 0.0 [0–0] |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | ours_v2_beta1 | 10 | 33.9 [19–59] | 5.9 [2–29] | 94.1 [71–98] |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 3.6 [1–6] | 96.4 [94–99] |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 33.1 [26–64] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | bope | 10 | 64.0 [64–64] | 100.0 [100–100] | 0.0 [0–0] |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1 | 10 | 35.8 [25–64] | 4.0 [1–8] | 96.0 [92–99] |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 7.0 [1–40] | 93.0 [60–99] |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 33.4 [20–64] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | bope | 10 | 64.0 [64–64] | 100.0 [100–100] | 0.0 [0–0] |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | ours_v2_beta1 | 10 | 33.7 [21–64] | 3.3 [1–9] | 96.7 [91–99] |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 4.7 [1–11] | 95.3 [89–99] |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 34.2 [17–64] | 0.0 [0–0] | 100.0 [100–100] |

## D. Completeness, balance, mixtures — WARN

- **WARN** mixed engines in one directory: {'pilot': ['bope'], 'v2': ['ours_v2_beta1', 'ours_v2_beta1_exacth', 'pbo_v2_beta1', 'sim_design_composite_v2_beta1']}
- **NA** no task list given (--tasks): cells or whole methods/problems that never produced a log cannot be detected, only imbalance among what is present
- PASS × 16 (e.g. 600/600 logs have the full checkpoint sequence)

**Seeds present per task and method**

| task | method | n | seeds | missing vs union |
| --- | --- | --- | --- | --- |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |

## E. Model health — WARN

- **WARN** RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 5 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.37; ours_v2_beta1: slope_gh = 0.24; ours_v2_beta1_exacth: slope_U = 0.48, slope_gh = 0.39, slope_a = 0.33; pbo_v2_beta1: slope_U = 0.34; sim_design_composite_v2_beta1: slope_U = 0.49, slope_gh = 0.17
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 4 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.33; ours_v2_beta1: slope_gh = 0.38; pbo_v2_beta1: slope_U = 0.36; sim_design_composite_v2_beta1: slope_gh = 0.33
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 5 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.37; ours_v2_beta1: slope_gh = 0.17; ours_v2_beta1_exacth: slope_U = 0.39, slope_gh = 0.34, slope_a = 0.26; pbo_v2_beta1: slope_U = 0.28; sim_design_composite_v2_beta1: slope_gh = 0.19
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 5 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.33; ours_v2_beta1: slope_U = 0.32, slope_gh = 0.33, slope_a = 0.33; ours_v2_beta1_exacth: slope_U = 0.39, slope_gh = 0.49, slope_a = 0.39; pbo_v2_beta1: slope_U = 0.17; sim_design_composite_v2_beta1: slope_U = 0.29, slope_gh = 0.36, slope_a = 0.29
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 4 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.33; ours_v2_beta1: slope_U = 0.48, slope_a = 0.45; pbo_v2_beta1: slope_U = 0.29; sim_design_composite_v2_beta1: slope_gh = 0.37
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 5 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.37; ours_v2_beta1: slope_U = 0.44, slope_gh = 0.14, slope_a = 0.44; ours_v2_beta1_exacth: slope_gh = 0.35; pbo_v2_beta1: slope_U = 0.23; sim_design_composite_v2_beta1: slope_U = 0.43, slope_gh = 0.18, slope_a = 0.38
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 5 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.33; ours_v2_beta1: slope_U = 0.41, slope_gh = 0.42, slope_a = 0.41; ours_v2_beta1_exacth: slope_U = 0.48, slope_gh = 0.48, slope_a = 0.49; pbo_v2_beta1: slope_U = 0.28; sim_design_composite_v2_beta1: slope_gh = 0.29
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 5 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.37; ours_v2_beta1: slope_U = 0.35, slope_gh = 0.21, slope_a = 0.34; ours_v2_beta1_exacth: slope_U = 0.46, slope_gh = 0.34, slope_a = 0.41; pbo_v2_beta1: slope_U = 0.21; sim_design_composite_v2_beta1: slope_U = 0.42, slope_gh = 0.10, slope_a = 0.40
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 5 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.14; ours_v2_beta1: slope_U = 0.24, slope_gh = 0.14, slope_a = 0.40; ours_v2_beta1_exacth: slope_U = 0.27, slope_gh = 0.15, slope_a = 0.37; pbo_v2_beta1: slope_U = 0.24; sim_design_composite_v2_beta1: slope_U = 0.21, slope_gh = 0.10, slope_a = 0.37
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 5 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.14; ours_v2_beta1: slope_U = 0.37, slope_gh = 0.17, slope_a = 0.46; ours_v2_beta1_exacth: slope_U = 0.35, slope_gh = 0.14, slope_a = 0.45; pbo_v2_beta1: slope_U = 0.22; sim_design_composite_v2_beta1: slope_U = 0.27, slope_gh = 0.11, slope_a = 0.35
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 5 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.14; ours_v2_beta1: slope_U = 0.31, slope_gh = 0.15, slope_a = 0.33; ours_v2_beta1_exacth: slope_U = 0.30, slope_gh = 0.15, slope_a = 0.34; pbo_v2_beta1: slope_U = 0.18; sim_design_composite_v2_beta1: slope_U = 0.34, slope_gh = 0.06, slope_a = 0.40
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 5 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.14; ours_v2_beta1: slope_U = 0.31, slope_gh = 0.13, slope_a = 0.32; ours_v2_beta1_exacth: slope_U = 0.30, slope_gh = 0.10, slope_a = 0.33; pbo_v2_beta1: slope_U = 0.14; sim_design_composite_v2_beta1: slope_U = 0.35, slope_gh = 0.03, slope_a = 0.39
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 2/10 seeds and identical recommendations at every checkpoint in 2/10 — the two settings do not differ in effect
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 2/10 seeds and identical recommendations at every checkpoint in 2/10 — the two settings do not differ in effect
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 2/10 seeds and identical recommendations at every checkpoint in 2/10 — the two settings do not differ in effect
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 1/10 seeds and identical recommendations at every checkpoint in 1/10 — the two settings do not differ in effect
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 1/10 seeds and identical recommendations at every checkpoint in 1/10 — the two settings do not differ in effect
- **NA** hyperparameter bounds/priors are not logged: pile-up at the directory-wide extreme is used as a proxy for 'at bound'
- **NA** fields absent from the logs that would make model-health checks direct: `hyperparameters` (kernel hyperparameters after every fit, with their bounds/priors); `fit_log` (per-fit convergence flag, iterations, gradient norm); `env` (OMP/MKL thread env, hostname, device)
- **INFO** identical-trajectory test across methods done for every method pair with common seeds
- PASS × 13 (e.g. non-finite values: 0 log(s) affected)

**Fit status (as logged)**

| method | runs | non-converged fits / run | per human comparison | fit exceptions | other events |
| --- | --- | --- | --- | --- | --- |
| bope | 120 | 0.0 | 0.00 | 0 | – |
| ours_v2_beta1 | 120 | 0.9 | 0.01 | 0 | – |
| ours_v2_beta1_exacth | 120 | 1.0 | 0.01 | 0 | – |
| pbo_v2_beta1 | 120 | 0.0 | 0.00 | 0 | – |
| sim_design_composite_v2_beta1 | 120 | 1.3 | 0.01 | 0 | – |

**Logged hyperparameters (checkpoint diagnostics); pile-up = share within 1 % of the directory-wide min / max**

| hyperparameter | method | n values | min | median | max | at min | at max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ls_a | ours_v2_beta1 | 6400 | 0.079 | 0.750 | 8.907 | 0 % | 0 % |
| ls_a | ours_v2_beta1_exacth | 6400 | 0.098 | 0.772 | 10.753 | 0 % | 0 % |
| ls_a | pbo_v2_beta1 | 6400 | 0.065 | 0.728 | 9.546 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_beta1 | 6400 | 0.099 | 0.770 | 11.197 | 0 % | 0 % |
| rho | ours_v2_beta1 | 1200 | 0.295 | 1.916 | 58.788 | 0 % | 0 % |
| rho | ours_v2_beta1_exacth | 1200 | 0.271 | 1.702 | 43.275 | 0 % | 0 % |
| rho | sim_design_composite_v2_beta1 | 1200 | 0.235 | 2.096 | 104.339 | 0 % | 0 % |
| s2 | ours_v2_beta1 | 1200 | 2.047 | 15.124 | 1000.000 | 0 % | 0 % |
| s2 | ours_v2_beta1_exacth | 1200 | 2.899 | 16.421 | 972.502 | 0 % | 0 % |
| s2 | pbo_v2_beta1 | 1200 | 2.973 | 17.697 | 1000.000 | 0 % | 0 % |
| s2 | sim_design_composite_v2_beta1 | 1200 | 2.047 | 14.481 | 1000.000 | 0 % | 1 % |

**Logged model diagnostics at the final checkpoint (mean over seeds; computed by pmpbo, not re-derived)**

| task | method | slope Û | slope ĝĥ | slope â | corr â | corr Û | corr ĝĥ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | bope | – | 0.37 | – | – | 0.62 | 0.75 |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | ours_v2_beta1 | 0.61 | 0.24 | 0.76 | 0.59 | 0.77 | 0.56 |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.48 | 0.39 | 0.33 | 0.55 | 0.84 | 0.76 |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | pbo_v2_beta1 | 0.34 | – | – | – | 0.79 | – |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.49 | 0.17 | 0.59 | 0.60 | 0.79 | 0.50 |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | bope | – | 0.33 | – | – | 0.51 | 0.63 |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1 | 0.64 | 0.38 | 0.71 | 0.72 | 0.79 | 0.62 |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.72 | 0.60 | 0.75 | 0.68 | 0.79 | 0.74 |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v2_beta1 | 0.36 | – | – | – | 0.72 | – |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.78 | 0.33 | 0.90 | 0.64 | 0.76 | 0.61 |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | bope | – | 0.37 | – | – | 0.50 | 0.75 |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | ours_v2_beta1 | 0.50 | 0.17 | 0.54 | 0.65 | 0.79 | 0.41 |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.39 | 0.34 | 0.26 | 0.66 | 0.84 | 0.65 |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | pbo_v2_beta1 | 0.28 | – | – | – | 0.86 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.74 | 0.19 | 0.76 | 0.68 | 0.83 | 0.35 |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | bope | – | 0.33 | – | – | 0.30 | 0.63 |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | ours_v2_beta1 | 0.32 | 0.33 | 0.33 | 0.85 | 0.85 | 0.60 |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.39 | 0.49 | 0.39 | 0.88 | 0.88 | 0.54 |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | pbo_v2_beta1 | 0.17 | – | – | – | 0.86 | – |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.29 | 0.36 | 0.29 | 0.84 | 0.84 | 0.65 |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | bope | – | 0.33 | – | – | 0.42 | 0.63 |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | ours_v2_beta1 | 0.48 | 0.51 | 0.45 | 0.76 | 0.77 | 0.54 |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.91 | 0.70 | 0.94 | 0.83 | 0.85 | 0.69 |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | pbo_v2_beta1 | 0.29 | – | – | – | 0.80 | – |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.75 | 0.37 | 0.79 | 0.79 | 0.81 | 0.46 |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | bope | – | 0.37 | – | – | 0.38 | 0.75 |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1 | 0.44 | 0.14 | 0.44 | 0.82 | 0.85 | 0.28 |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.64 | 0.35 | 0.59 | 0.76 | 0.85 | 0.46 |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v2_beta1 | 0.23 | – | – | – | 0.88 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.43 | 0.18 | 0.38 | 0.76 | 0.86 | 0.31 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | bope | – | 0.33 | – | – | 0.35 | 0.63 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | 0.41 | 0.42 | 0.41 | 0.82 | 0.83 | 0.60 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.48 | 0.48 | 0.49 | 0.85 | 0.86 | 0.64 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v2_beta1 | 0.28 | – | – | – | 0.81 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.58 | 0.29 | 0.59 | 0.83 | 0.84 | 0.51 |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | bope | – | 0.37 | – | – | 0.28 | 0.75 |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | ours_v2_beta1 | 0.35 | 0.21 | 0.34 | 0.84 | 0.87 | 0.40 |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.46 | 0.34 | 0.41 | 0.85 | 0.89 | 0.44 |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | pbo_v2_beta1 | 0.21 | – | – | – | 0.87 | – |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.42 | 0.10 | 0.40 | 0.83 | 0.87 | 0.17 |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | bope | – | 0.14 | – | – | 0.75 | 0.77 |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | ours_v2_beta1 | 0.24 | 0.14 | 0.40 | 0.52 | 0.77 | 0.70 |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.27 | 0.15 | 0.37 | 0.45 | 0.75 | 0.69 |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | pbo_v2_beta1 | 0.24 | – | – | – | 0.75 | – |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.21 | 0.10 | 0.37 | 0.53 | 0.77 | 0.61 |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | bope | – | 0.14 | – | – | 0.69 | 0.77 |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | ours_v2_beta1 | 0.37 | 0.17 | 0.46 | 0.68 | 0.82 | 0.76 |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.35 | 0.14 | 0.45 | 0.58 | 0.76 | 0.72 |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | pbo_v2_beta1 | 0.22 | – | – | – | 0.78 | – |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.27 | 0.11 | 0.35 | 0.67 | 0.81 | 0.65 |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | bope | – | 0.14 | – | – | 0.58 | 0.77 |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1 | 0.31 | 0.15 | 0.33 | 0.82 | 0.88 | 0.69 |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.30 | 0.15 | 0.34 | 0.79 | 0.84 | 0.63 |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v2_beta1 | 0.18 | – | – | – | 0.85 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.34 | 0.06 | 0.40 | 0.80 | 0.86 | 0.45 |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | bope | – | 0.14 | – | – | 0.44 | 0.77 |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | ours_v2_beta1 | 0.31 | 0.13 | 0.32 | 0.84 | 0.86 | 0.69 |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.30 | 0.10 | 0.33 | 0.88 | 0.90 | 0.65 |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | pbo_v2_beta1 | 0.14 | – | – | – | 0.89 | – |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.35 | 0.03 | 0.39 | 0.85 | 0.87 | 0.25 |

**Recommendations: cube corners and frozen recommendations**

| task | method | runs | final rec on exact vertex | final-rec coords exactly 0/1 | x* coords on bound | compared designs on vertex | frozen over 2nd half | never changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | bope | 10 | 0/10 | 33 % | 0/3 | – | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 13 % | 0/3 | 0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0/10 | 20 % | 0/3 | 0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 20 % | 0/3 | 0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0/10 | 20 % | 0/3 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | bope | 10 | 0/10 | 81 % | 3/7 | – | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 50 % | 3/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0/10 | 44 % | 3/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 60 % | 3/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0/10 | 51 % | 3/7 | 0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | bope | 10 | 0/10 | 33 % | 0/3 | – | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 3 % | 0/3 | 0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0/10 | 0 % | 0/3 | 0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 0 % | 0/3 | 0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0/10 | 0 % | 0/3 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | bope | 10 | 0/10 | 81 % | 2/7 | – | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 34 % | 2/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0/10 | 36 % | 2/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 34 % | 2/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0/10 | 34 % | 2/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | bope | 10 | 0/10 | 81 % | 2/7 | – | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 36 % | 2/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0/10 | 36 % | 2/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 41 % | 2/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0/10 | 40 % | 2/7 | 0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | bope | 10 | 0/10 | 33 % | 0/3 | – | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 0 % | 0/3 | 0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0/10 | 3 % | 0/3 | 0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 0 % | 0/3 | 1 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0/10 | 0 % | 0/3 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | bope | 10 | 0/10 | 81 % | 2/7 | – | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 36 % | 2/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0/10 | 34 % | 2/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 33 % | 2/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0/10 | 34 % | 2/7 | 0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | bope | 10 | 0/10 | 33 % | 0/3 | – | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 0 % | 0/3 | 0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0/10 | 0 % | 0/3 | 0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 0 % | 0/3 | 1 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0/10 | 0 % | 0/3 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | bope | 10 | 0/10 | 78 % | 3/6 | – | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 48 % | 3/6 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0/10 | 50 % | 3/6 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 50 % | 3/6 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0/10 | 58 % | 3/6 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | bope | 10 | 0/10 | 78 % | 3/6 | – | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 42 % | 3/6 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0/10 | 47 % | 3/6 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 47 % | 3/6 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0/10 | 43 % | 3/6 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | bope | 10 | 0/10 | 78 % | 3/6 | – | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 47 % | 3/6 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0/10 | 45 % | 3/6 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 45 % | 3/6 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0/10 | 43 % | 3/6 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | bope | 10 | 0/10 | 78 % | 3/6 | – | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 37 % | 3/6 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0/10 | 45 % | 3/6 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 45 % | 3/6 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0/10 | 40 % | 3/6 | 0 % | 0 % | 0 % |

**Methods sharing a prefix of identical comparisons (same seed); expected when they share a code path and schedule**

| task | method 1 | method 2 | seeds | mean identical prefix (comparisons) | fully identical | identical recommendations |
| --- | --- | --- | --- | --- | --- | --- |
| RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 35.2 | 2 | 2 |
| RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 4.1 | 0 | 0 |
| RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 24.9 | 2 | 2 |
| RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 10.9 | 0 | 0 |
| RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 4.2 | 0 | 0 |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 25.4 | 2 | 2 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 13.8 | 1 | 1 |
| RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 25.4 | 1 | 1 |
| RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 3.0 | 0 | 0 |
| RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 3.0 | 0 | 0 |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 2.7 | 0 | 0 |
| RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 2.1 | 0 | 0 |

## F. Determinism (reruns) — PASS

- **INFO** determinism: 3/3 randomly chosen logs reproduced bit-identically with a snapshot of /pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521_suite (content hash bdad7f6e3f9c); candidates: 480 of 600 logs
- **PASS** rerun of RE61_chebyshev_bump_lam1.38_dnat_51baac__pbo_v2_beta1__b100__s4.json: 100 queries and 10 checkpoint regrets bit-identical (threads 1)
- **PASS** rerun of RE42_target_then_min_bump_lam0.65_dnat_2386fd__pbo_v2_beta1__b100__s0.json: 100 queries and 10 checkpoint regrets bit-identical (threads 1)
- **PASS** rerun of RE42_target_then_min_bump_lam2.6_dnat_2fb6a3__sim_design_composite_v2_beta1__b100__s2.json: 129 queries and 10 checkpoint regrets bit-identical (threads 1)

## G. Statistics (independent recomputation) — WARN

- **WARN** 2 different tasks in this directory share λ = 1.3 (RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100; RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100): a summary or figure keyed by (λ, method) would overwrite or pool runs of different tasks — check the project's summary with --diff-summary
- **WARN** 2 different tasks in this directory share λ = 2.6 (RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100; RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100): a summary or figure keyed by (λ, method) would overwrite or pool runs of different tasks — check the project's summary with --diff-summary
- **NA** no project summary given (--diff-summary FILE): the audit's tables were not diffed against the project's
- **INFO** statistics written to reports/suite/suite_lam_stats.csv (one row per task × method × checkpoint, and per method pair)
- **PASS** independent statistics computed per task for 12 task(s); nothing is pooled across tasks; paired differences use the seed intersection

**RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.00940**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0093 ± 0.0028 | 0.99 | 0.0074 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0029 ± 0.0004 | 0.30 | 0.0025 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0020 ± 0.0002 | 0.22 | 0.0017 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0032 ± 0.0006 | 0.34 | 0.0025 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0026 ± 0.0005 | 0.28 | 0.0021 |

**RE61/chebyshev/bump[0,1,2]/lam=0.69/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.0064 ± 0.0030 | +0.68 | 2/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.0073 ± 0.0028 | +0.77 | 0/10 |
| bope − pbo_v2_beta1 | 10 | +0.0061 ± 0.0028 | +0.65 | 2/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.0067 ± 0.0030 | +0.71 | 2/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | +0.0008 ± 0.0005 | +0.09 | 3/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | -0.0003 ± 0.0008 | -0.03 | 5/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0002 ± 0.0002 | +0.02 | 3/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | -0.0011 ± 0.0006 | -0.12 | 8/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | -0.0006 ± 0.0005 | -0.06 | 7/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0006 ± 0.0009 | +0.06 | 4/10 |

**RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.01254**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0162 ± 0.0031 | 1.30 | 0.0133 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0081 ± 0.0027 | 0.64 | 0.0049 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0104 ± 0.0037 | 0.83 | 0.0074 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0112 ± 0.0029 | 0.89 | 0.0084 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0094 ± 0.0034 | 0.75 | 0.0050 |

**RE41/chebyshev/bump[0,1,2]/lam=1.3/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.0082 ± 0.0047 | +0.65 | 3/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.0058 ± 0.0056 | +0.46 | 3/10 |
| bope − pbo_v2_beta1 | 10 | +0.0050 ± 0.0050 | +0.40 | 3/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.0069 ± 0.0049 | +0.55 | 3/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | -0.0024 ± 0.0053 | -0.19 | 6/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | -0.0031 ± 0.0036 | -0.25 | 8/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0013 ± 0.0027 | -0.10 | 6/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | -0.0008 ± 0.0052 | -0.06 | 5/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | +0.0011 ± 0.0057 | +0.08 | 5/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0018 ± 0.0028 | +0.15 | 4/10 |

**RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.00940**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0325 ± 0.0049 | 3.46 | 0.0302 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0023 ± 0.0011 | 0.24 | 0.0011 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0012 ± 0.0002 | 0.13 | 0.0013 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0014 ± 0.0002 | 0.15 | 0.0016 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0018 ± 0.0007 | 0.20 | 0.0014 |

**RE61/chebyshev/bump[0,1,2]/lam=1.38/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.0302 ± 0.0051 | +3.22 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.0312 ± 0.0050 | +3.32 | 0/10 |
| bope − pbo_v2_beta1 | 10 | +0.0310 ± 0.0050 | +3.30 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.0306 ± 0.0049 | +3.26 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | +0.0010 ± 0.0009 | +0.11 | 3/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | +0.0008 ± 0.0012 | +0.09 | 5/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0004 ± 0.0013 | +0.04 | 4/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | -0.0002 ± 0.0003 | -0.02 | 6/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | -0.0006 ± 0.0006 | -0.06 | 6/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0004 ± 0.0007 | -0.04 | 5/10 |

**RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.01254**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.2631 ± 0.0105 | 20.97 | 0.2579 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0099 ± 0.0035 | 0.79 | 0.0059 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0119 ± 0.0036 | 0.95 | 0.0076 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0076 ± 0.0015 | 0.60 | 0.0059 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0103 ± 0.0029 | 0.82 | 0.0074 |

**RE41/chebyshev/bump[0,1,2]/lam=10.4/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.2532 ± 0.0117 | +20.18 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.2513 ± 0.0115 | +20.03 | 0/10 |
| bope − pbo_v2_beta1 | 10 | +0.2555 ± 0.0110 | +20.37 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.2528 ± 0.0121 | +20.15 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | -0.0019 ± 0.0047 | -0.15 | 6/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | +0.0024 ± 0.0040 | +0.19 | 5/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0004 ± 0.0037 | -0.03 | 5/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | +0.0043 ± 0.0038 | +0.34 | 5/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | +0.0016 ± 0.0045 | +0.12 | 4/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0027 ± 0.0033 | -0.22 | 7/10 |

**RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.01254**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0468 ± 0.0041 | 3.73 | 0.0444 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0062 ± 0.0012 | 0.50 | 0.0057 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0086 ± 0.0027 | 0.69 | 0.0055 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0040 ± 0.0011 | 0.32 | 0.0029 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0080 ± 0.0022 | 0.64 | 0.0051 |

**RE41/chebyshev/bump[0,1,2]/lam=2.6/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.0406 ± 0.0038 | +3.23 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.0382 ± 0.0046 | +3.04 | 0/10 |
| bope − pbo_v2_beta1 | 10 | +0.0428 ± 0.0044 | +3.42 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.0388 ± 0.0049 | +3.09 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | -0.0024 ± 0.0032 | -0.19 | 6/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | +0.0023 ± 0.0020 | +0.18 | 3/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0018 ± 0.0021 | -0.14 | 7/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | +0.0047 ± 0.0027 | +0.37 | 1/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | +0.0006 ± 0.0039 | +0.05 | 4/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0041 ± 0.0027 | -0.32 | 7/10 |

**RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.00940**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0940 ± 0.0093 | 10.00 | 0.0911 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0006 ± 0.0002 | 0.06 | 0.0003 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0045 ± 0.0027 | 0.48 | 0.0016 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0007 ± 0.0002 | 0.08 | 0.0007 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0022 ± 0.0010 | 0.23 | 0.0008 |

**RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.0934 ± 0.0094 | +9.94 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.0895 ± 0.0107 | +9.52 | 0/10 |
| bope − pbo_v2_beta1 | 10 | +0.0933 ± 0.0093 | +9.93 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.0918 ± 0.0095 | +9.77 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | -0.0039 ± 0.0027 | -0.42 | 8/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | -0.0001 ± 0.0003 | -0.01 | 7/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0016 ± 0.0010 | -0.17 | 6/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | +0.0038 ± 0.0027 | +0.41 | 2/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | +0.0024 ± 0.0025 | +0.25 | 2/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0015 ± 0.0009 | -0.16 | 7/10 |

**RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.01254**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1174 ± 0.0061 | 9.36 | 0.1133 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0156 ± 0.0043 | 1.24 | 0.0100 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0083 ± 0.0017 | 0.66 | 0.0076 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0108 ± 0.0030 | 0.86 | 0.0074 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0076 ± 0.0011 | 0.60 | 0.0065 |

**RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.1018 ± 0.0061 | +8.12 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.1091 ± 0.0062 | +8.70 | 0/10 |
| bope − pbo_v2_beta1 | 10 | +0.1066 ± 0.0073 | +8.49 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.1098 ± 0.0064 | +8.76 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | +0.0073 ± 0.0038 | +0.58 | 4/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | +0.0048 ± 0.0054 | +0.38 | 3/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0080 ± 0.0039 | +0.64 | 3/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | -0.0026 ± 0.0039 | -0.20 | 6/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | +0.0007 ± 0.0019 | +0.06 | 5/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0033 ± 0.0036 | +0.26 | 6/10 |

**RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.00940**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.2310 ± 0.0182 | 24.57 | 0.2268 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0012 ± 0.0003 | 0.13 | 0.0009 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0009 ± 0.0002 | 0.10 | 0.0009 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0006 ± 0.0002 | 0.06 | 0.0004 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0009 ± 0.0002 | 0.10 | 0.0008 |

**RE61/chebyshev/bump[0,1,2]/lam=5.52/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.2297 ± 0.0182 | +24.44 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.2301 ± 0.0182 | +24.47 | 0/10 |
| bope − pbo_v2_beta1 | 10 | +0.2304 ± 0.0181 | +24.50 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.2300 ± 0.0182 | +24.47 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | +0.0003 ± 0.0004 | +0.04 | 5/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | +0.0006 ± 0.0004 | +0.07 | 3/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0003 ± 0.0004 | +0.03 | 4/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | +0.0003 ± 0.0003 | +0.03 | 3/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | -0.0000 ± 0.0002 | -0.00 | 5/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0003 ± 0.0004 | -0.04 | 6/10 |

**RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.11597**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.8203 ± 0.1544 | 7.07 | 1.0476 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0601 ± 0.0204 | 0.52 | 0.0409 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0476 ± 0.0152 | 0.41 | 0.0253 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0611 ± 0.0130 | 0.53 | 0.0570 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1047 ± 0.0160 | 0.90 | 0.1044 |

**RE42/target_then_min/bump[0,1,2]/lam=0.325/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.7602 ± 0.1494 | +6.56 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.7727 ± 0.1541 | +6.66 | 0/10 |
| bope − pbo_v2_beta1 | 10 | +0.7592 ± 0.1519 | +6.55 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.7156 ± 0.1613 | +6.17 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | +0.0125 ± 0.0289 | +0.11 | 5/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | -0.0010 ± 0.0207 | -0.01 | 7/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0446 ± 0.0285 | -0.38 | 7/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | -0.0135 ± 0.0215 | -0.12 | 6/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | -0.0571 ± 0.0254 | -0.49 | 7/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0436 ± 0.0203 | -0.38 | 8/10 |

**RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.11597**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 1.6690 ± 0.2941 | 14.39 | 2.0322 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0503 ± 0.0121 | 0.43 | 0.0500 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0552 ± 0.0118 | 0.48 | 0.0383 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0316 ± 0.0092 | 0.27 | 0.0240 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0621 ± 0.0284 | 0.54 | 0.0298 |

**RE42/target_then_min/bump[0,1,2]/lam=0.65/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +1.6187 ± 0.2902 | +13.96 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +1.6138 ± 0.2885 | +13.92 | 0/10 |
| bope − pbo_v2_beta1 | 10 | +1.6375 ± 0.2970 | +14.12 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +1.6069 ± 0.3048 | +13.86 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | -0.0049 ± 0.0167 | -0.04 | 6/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | +0.0187 ± 0.0146 | +0.16 | 4/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0118 ± 0.0279 | -0.10 | 3/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | +0.0236 ± 0.0180 | +0.20 | 4/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | -0.0069 ± 0.0333 | -0.06 | 4/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0306 ± 0.0291 | -0.26 | 4/10 |

**RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.11597**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 3.3953 ± 0.5748 | 29.28 | 3.9974 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0373 ± 0.0110 | 0.32 | 0.0178 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0888 ± 0.0661 | 0.77 | 0.0149 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0599 ± 0.0097 | 0.52 | 0.0714 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0451 ± 0.0113 | 0.39 | 0.0356 |

**RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +3.3580 ± 0.5781 | +28.96 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +3.3065 ± 0.6058 | +28.51 | 0/10 |
| bope − pbo_v2_beta1 | 10 | +3.3354 ± 0.5727 | +28.76 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +3.3502 ± 0.5749 | +28.89 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | -0.0516 ± 0.0697 | -0.44 | 3/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | -0.0227 ± 0.0158 | -0.20 | 7/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0078 ± 0.0189 | -0.07 | 4/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | +0.0289 ± 0.0636 | +0.25 | 6/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | +0.0437 ± 0.0655 | +0.38 | 7/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0148 ± 0.0150 | +0.13 | 4/10 |

**RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.11597**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 6.8737 ± 1.1368 | 59.27 | 7.9535 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0439 ± 0.0083 | 0.38 | 0.0514 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0353 ± 0.0135 | 0.30 | 0.0139 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0414 ± 0.0105 | 0.36 | 0.0425 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0769 ± 0.0309 | 0.66 | 0.0601 |

**RE42/target_then_min/bump[0,1,2]/lam=2.6/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +6.8298 ± 1.1366 | +58.89 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +6.8384 ± 1.1302 | +58.97 | 0/10 |
| bope − pbo_v2_beta1 | 10 | +6.8323 ± 1.1428 | +58.91 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +6.7967 ± 1.1333 | +58.61 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | +0.0086 ± 0.0109 | +0.07 | 3/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | +0.0025 ± 0.0166 | +0.02 | 5/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0330 ± 0.0302 | -0.28 | 6/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | -0.0061 ± 0.0218 | -0.05 | 7/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | -0.0416 ± 0.0254 | -0.36 | 7/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0355 ± 0.0340 | -0.31 | 5/10 |

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
