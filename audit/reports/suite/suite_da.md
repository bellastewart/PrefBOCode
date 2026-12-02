# Audit report — /pscratch/sd/i/istewart/prefbo_runs/suite_da

Generated 2026-11-30 16:13 by `audit/audit.py` (audit seed 20261130). Logs: 480 runs, 12 task(s). Code dir: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521_suite` (snapshot bdad7f6e3f9c). Wall time 144 s.

## Verdict: **WARN**

| check | status | FAIL | CANNOT AUDIT | WARN | not checkable |
| --- | --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | WARN | 0 | 0 | 15 | 0 |
| B. Simulated human (calibration, orientation, dependence, query quality) | WARN | 0 | 0 | 25 | 0 |
| C. Information access and budgets | WARN | 0 | 0 | 13 | 1 |
| D. Completeness, balance, mixtures | WARN | 0 | 0 | 1 | 1 |
| E. Model health | WARN | 0 | 0 | 20 | 3 |
| F. Determinism (reruns) | PASS | 0 | 0 | 0 | 0 |
| G. Statistics (independent recomputation) | PASS | 0 | 0 | 0 | 1 |
| H. Metamorphic tests on the code | NA | 0 | 0 | 0 | 1 |

## A. Ground truth (U, regret, optimum, reference levels) — WARN

- **WARN** RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100: near-deterministic human — sd(U)/s = 13.6, range(U)/s = 91, random pairs answered against the true order 2.9 % of the time; latent variance 184 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100: near-deterministic human — sd(U)/s = 11.8, range(U)/s = 76, random pairs answered against the true order 3.4 % of the time; latent variance 139 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100: near-deterministic human — sd(U)/s = 15.5, range(U)/s = 96, random pairs answered against the true order 2.6 % of the time; latent variance 241 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100: boundary optimum — 3/5 coordinates of x* on a bound; best cube corner has regret 10.0 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100: near-deterministic human — sd(U)/s = 13.6, range(U)/s = 77, random pairs answered against the true order 3.2 % of the time; latent variance 186 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100: boundary optimum — 4/7 coordinates of x* on a bound; best cube corner has regret 17.4 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100: near-deterministic human — sd(U)/s = 19.5, range(U)/s = 105, random pairs answered against the true order 2.4 % of the time; latent variance 380 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100: boundary optimum — 4/5 coordinates of x* on a bound; best cube corner has regret 10.0 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100: near-deterministic human — sd(U)/s = 17.7, range(U)/s = 77, random pairs answered against the true order 3.4 % of the time; latent variance 312 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100: boundary optimum — 5/7 coordinates of x* on a bound; best cube corner has regret 11.2 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100: near-deterministic human — sd(U)/s = 16.6, range(U)/s = 73, random pairs answered against the true order 3.8 % of the time; latent variance 276 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100: trivial design nearly optimal — the cube centre has regret 1.00 s (< 1 s): a method can score well on this task without learning anything
- **WARN** RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100: trivial design nearly optimal — the cube centre has regret 0.69 s (< 1 s): a method can score well on this task without learning anything
- **WARN** RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100: 2 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1685, centre 0.0114, BOPE floor 0.1648)
  - pbo_v2_beta1 (0.0066, n = 10): best of 200 random; sim_design_composite_v2_beta1 (0.0073, n = 10): best of 220 random
- **WARN** RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100: boundary optimum — 2/4 coordinates of x* on a bound; best cube corner has regret 11.3 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **INFO** recomputed: U at 4800 recommendations (max |diff| 1.1e-16), 4800 regrets (max 3.9e-16), 7626 simulation outputs (max 0.0e+00), 0 oracle values (max 0.0e+00)
- PASS × 135 (e.g. RE34: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00))

**Reference levels per task (regret in U units and in noise scales s; all from the audit's own optimum)**

| task | s | sd(U)/s | BT error, random pairs | x* coords on bound | BOPE floor | best corner | centre |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100 | 0.03279 | 6.9 | 5.7 % | 1/5 | 0.3266 (10.0 s) | 0.3266 (10.0 s) | 0.1585 (5 s) |
| RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100 | 0.01254 | 13.6 | 2.9 % | 2/7 | 0.1252 (10.0 s) | 0.1778 (14.2 s) | 0.1438 (11 s) |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | 0.03279 | 11.8 | 3.4 % | 2/5 | 0.3270 (10.0 s) | 0.3270 (10.0 s) | 0.4397 (13 s) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | 0.01254 | 15.5 | 2.6 % | 2/7 | 0.1253 (10.0 s) | 0.1916 (15.3 s) | 0.1517 (12 s) |
| RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100 | 0.03279 | 13.6 | 3.2 % | 3/5 | 0.3275 (10.0 s) | 0.3275 (10.0 s) | 0.4491 (14 s) |
| RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100 | 0.01254 | 19.5 | 2.4 % | 4/7 | 0.1255 (10.0 s) | 0.2185 (17.4 s) | 0.1739 (14 s) |
| RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100 | 0.03279 | 17.7 | 3.4 % | 4/5 | 0.3284 (10.0 s) | 0.3284 (10.0 s) | 0.4650 (14 s) |
| RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100 | 0.01254 | 16.6 | 3.8 % | 5/7 | 0.1256 (10.0 s) | 0.1410 (11.2 s) | 0.1458 (12 s) |
| RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100 | 0.01644 | 5.5 | 7.3 % | 0/4 | 0.1643 (10.0 s) | 0.2087 (12.7 s) | 0.0164 (1 s) |
| RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100 | 0.01644 | 5.2 | 7.8 % | 0/4 | 0.1646 (10.0 s) | 0.1925 (11.7 s) | 0.0210 (1 s) |
| RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100 | 0.01644 | 4.7 | 8.7 % | 1/4 | 0.1648 (10.0 s) | 0.1685 (10.2 s) | 0.0114 (1 s) |
| RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100 | 0.01644 | 5.4 | 7.9 % | 2/4 | 0.1643 (10.0 s) | 0.1859 (11.3 s) | 0.0835 (5 s) |

**Methods against the reference levels (design count N = N_S + 2 N_D; 'seeds below' = seeds whose final regret is below the level)**

| task | method | seeds | mean final regret | N | E[best of N random] | seeds below best corner | seeds below BOPE floor | levels NOT beaten in mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0087 | 210 | 0.0463 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0142 | 195 | 0.0474 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0133 | 200 | 0.0470 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0.0156 | 224 | 0.0453 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0107 | 221 | 0.0484 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0064 | 192 | 0.0501 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0112 | 200 | 0.0496 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0.0114 | 231 | 0.0478 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0091 | 231 | 0.1092 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0165 | 192 | 0.1151 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0033 | 200 | 0.1138 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0.0054 | 240 | 0.1080 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0156 | 218 | 0.0499 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0083 | 194 | 0.0514 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0108 | 200 | 0.0510 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0.0076 | 230 | 0.0493 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0066 | 230 | 0.1030 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0055 | 194 | 0.1079 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0070 | 200 | 0.1070 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0.0034 | 246 | 0.1012 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0074 | 230 | 0.0596 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0058 | 194 | 0.0617 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0149 | 200 | 0.0613 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0.0078 | 235 | 0.0594 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0114 | 239 | 0.1051 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0070 | 196 | 0.1097 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0161 | 200 | 0.1092 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0.0131 | 248 | 0.1043 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0093 | 234 | 0.0517 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0096 | 190 | 0.0537 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0132 | 200 | 0.0532 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0.0078 | 237 | 0.0516 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0075 | 223 | 0.0106 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0055 | 190 | 0.0115 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0071 | 200 | 0.0112 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0.0028 | 224 | 0.0106 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0039 | 219 | 0.0089 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0034 | 197 | 0.0094 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0039 | 200 | 0.0094 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0.0050 | 222 | 0.0089 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0029 | 218 | 0.0060 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0062 | 196 | 0.0063 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0066 | 200 | 0.0063 | 10/10 | 10/10 | best of 200 random |
| RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0.0073 | 220 | 0.0060 | 10/10 | 10/10 | best of 220 random |
| RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0028 | 232 | 0.0235 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0016 | 196 | 0.0250 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0037 | 200 | 0.0248 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0.0012 | 235 | 0.0234 | 10/10 | 10/10 | – |

## B. Simulated human (calibration, orientation, dependence, query quality) — WARN

- **WARN** RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100: sim_design_composite_v2_beta1 [D] n = 1000: noise scale borderline: fitted multiplier 0.73 (LR p = 1.6e-04)
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100: sim_design_composite_v2_beta1 [D] 21 % of pairs repeat an earlier pair of the same run
- **WARN** RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100: ours_v2_beta1 [D] 22 % of pairs repeat an earlier pair of the same run
- **WARN** RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100: sim_design_composite_v2_beta1 [D] 28 % of pairs repeat an earlier pair of the same run
- **WARN** RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100: ours_v2_beta1 [D] 25 % of pairs repeat an earlier pair of the same run
- **WARN** RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100: ours_v2_beta1_exacth [D] 30 % of pairs repeat an earlier pair of the same run
- **WARN** RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100: pbo_v2_beta1 [D] 24 % of pairs repeat an earlier pair of the same run
- **WARN** RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100: sim_design_composite_v2_beta1 [D] 30 % of pairs repeat an earlier pair of the same run
- **WARN** RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100: ours_v2_beta1_exacth [O] 24 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100: ours_v2_beta1_exacth [O] 33 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100: ours_v2_beta1 [D] 24 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100: ours_v2_beta1_exacth [D] 22 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100: sim_design_composite_v2_beta1 [D] 21 % of pairs repeat an earlier pair of the same run
- **WARN** RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100: for 2 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1 [O] 93 % (median |gap| 8.7 s); ours_v2_beta1_exacth [O] 87 % (median |gap| 8.6 s)
- **WARN** RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1_exacth [O] 56 % (median |gap| 3.8 s)
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100: for 2 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1 [O] 92 % (median |gap| 7.1 s); ours_v2_beta1_exacth [O] 85 % (median |gap| 9.6 s)
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100: for 2 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1 [O] 64 % (median |gap| 5.0 s); ours_v2_beta1_exacth [O] 60 % (median |gap| 3.8 s)
- **WARN** RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100: for 2 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1 [O] 75 % (median |gap| 4.4 s); ours_v2_beta1_exacth [O] 73 % (median |gap| 7.2 s)
- **WARN** RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1_exacth [O] 57 % (median |gap| 3.5 s)
- **WARN** RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100: for 2 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1 [O] 82 % (median |gap| 6.3 s); ours_v2_beta1_exacth [O] 71 % (median |gap| 8.2 s)
- **WARN** RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100: for 2 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1 [O] 58 % (median |gap| 3.4 s); ours_v2_beta1_exacth [O] 82 % (median |gap| 5.6 s)
- **WARN** RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100: for 2 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1 [O] 82 % (median |gap| 8.9 s); ours_v2_beta1_exacth [O] 92 % (median |gap| 7.1 s)
- **WARN** RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100: for 2 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1 [O] 67 % (median |gap| 4.7 s); ours_v2_beta1_exacth [O] 73 % (median |gap| 8.4 s)
- **WARN** RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100: for 2 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1 [O] 91 % (median |gap| 9.1 s); ours_v2_beta1_exacth [O] 73 % (median |gap| 8.6 s)
- **WARN** RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100: for 2 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1 [O] 73 % (median |gap| 8.7 s); ours_v2_beta1_exacth [O] 80 % (median |gap| 11.5 s)
- PASS × 73 (e.g. RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100: ours_v2_beta1 [D] n = 939: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +1.78, agreement 0.753 vs expected 0.748, scale multiplier 1.04))
- **PASS** all O-comparisons pooled (n = 695, 356 independent human draws (seed × comparison index) shared across runs): cluster-robust z = +0.28, p = 0.776 (naive z assuming independent runs: +0.30)
- **PASS** all D-comparisons pooled (n = 47305, 1000 independent human draws (seed × comparison index) shared across runs): cluster-robust z = +0.57, p = 0.572 (naive z assuming independent runs: +3.16)

**Simulated human: calibration, orientation, dependence (per task, method, query type)**

| task | method | type | n | observed P(first) | expected | z | agreement with true order (obs / exp) | fitted 1/s multiplier | dependence on a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100 | ours_v2_beta1 | D | 939 | 0.529 | 0.506 | +1.78 (z) | 0.753 / 0.748 | 1.04 (p=0.66) | weight of a: 1.01 (should be 1; LR p = 0.85; logL(U) − logL(g∘h only) = +1103.5) |
| RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100 | ours_v2_beta1 | O | 61 | 0.574 | 0.568 | +0.38 (MC) | 0.967 / 0.974 | 1.51 (p=0.56) | weight of a: 0.01 (should be 0; LR p = 0.83; logL(g) − logL(g + a) = +86.1) |
| RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 977 | 0.529 | 0.530 | -0.03 (z) | 0.708 / 0.724 | 0.98 (p=0.85) | weight of a: 1.00 (should be 1; LR p = 0.93; logL(U) − logL(g∘h only) = +984.8) |
| RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 23 | 0.565 | 0.581 | -0.53 (MC) | 0.913 / 0.977 | 0.47 (p=0.073) | weight of a: 0.11 (should be 0; LR p = 0.63; logL(g) − logL(g + a) = +28.4) |
| RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.536 | 0.534 | +0.16 (z) | 0.725 / 0.724 | 1.09 (p=0.34) | weight of a: 1.01 (should be 1; LR p = 0.67; logL(U) − logL(g∘h only) = +1083.1) |
| RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 0.523 | 0.518 | +0.42 (z) | 0.743 / 0.745 | 0.98 (p=0.81) | weight of a: 1.05 (should be 1; LR p = 0.092; logL(U) − logL(g∘h only) = +1010.0) |
| RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100 | ours_v2_beta1 | D | 978 | 0.526 | 0.507 | +1.54 (z) | 0.769 / 0.779 | 0.93 (p=0.42) | weight of a: 1.00 (should be 1; LR p = 0.94; logL(U) − logL(g∘h only) = +362.4) |
| RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100 | ours_v2_beta1 | O | 22 | 0.545 | 0.547 | -0.02 (MC) | 0.864 / 0.860 | 1.09 (p=0.86) | weight of a: -0.03 (should be 0; LR p = 0.29; logL(g) − logL(g + a) = +132.4) |
| RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 959 | 0.550 | 0.537 | +1.11 (z) | 0.799 / 0.788 | 1.04 (p=0.67) | weight of a: 0.99 (should be 1; LR p = 0.81; logL(U) − logL(g∘h only) = +370.6) |
| RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 41 | 0.415 | 0.416 | -0.03 (MC) | 0.878 / 0.893 | 1.48 (p=0.35) | weight of a: 0.05 (should be 0; LR p = 0.11; logL(g) − logL(g + a) = +116.7) |
| RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.542 | 0.528 | +1.20 (z) | 0.776 / 0.785 | 0.97 (p=0.77) | weight of a: 0.93 (should be 1; LR p = 0.25; logL(U) − logL(g∘h only) = +362.1) |
| RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 0.540 | 0.531 | +0.77 (z) | 0.762 / 0.798 | 0.73 (p=0.00016) | weight of a: 0.88 (should be 1; LR p = 0.015; logL(U) − logL(g∘h only) = +358.5) |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1 | D | 974 | 0.523 | 0.514 | +0.68 (z) | 0.720 / 0.720 | 1.12 (p=0.29) | weight of a: 1.09 (should be 1; LR p = 0.13; logL(U) − logL(g∘h only) = +493.4) |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1 | O | 26 | 0.692 | 0.657 | +1.23 (MC) | 0.962 / 0.973 | 1.35 (p=0.66) | weight of a: 0.12 (should be 0; LR p = 0.53; logL(g) − logL(g + a) = +32.7) |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 961 | 0.521 | 0.519 | +0.18 (z) | 0.714 / 0.728 | 0.98 (p=0.81) | weight of a: 1.03 (should be 1; LR p = 0.58; logL(U) − logL(g∘h only) = +445.8) |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 39 | 0.564 | 0.564 | +0.03 (MC) | 1.000 / 0.986 | 20.00 (p=0.28) | weight of a: 0.02 (should be 0; LR p = 0.9; logL(g) − logL(g + a) = +16.2) |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.546 | 0.545 | +0.10 (z) | 0.725 / 0.734 | 0.96 (p=0.7) | weight of a: 0.95 (should be 1; LR p = 0.28; logL(U) − logL(g∘h only) = +539.0) |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 0.555 | 0.541 | +1.15 (z) | 0.767 / 0.747 | 1.22 (p=0.062) | weight of a: 1.05 (should be 1; LR p = 0.4; logL(U) − logL(g∘h only) = +488.2) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | D | 961 | 0.531 | 0.506 | +2.07 (z) | 0.771 / 0.780 | 0.96 (p=0.62) | weight of a: 1.06 (should be 1; LR p = 0.28; logL(U) − logL(g∘h only) = +461.4) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | O | 39 | 0.590 | 0.594 | -0.10 (MC) | 0.949 / 0.901 | 3.15 (p=0.076) | weight of a: -0.03 (should be 0; LR p = 0.36; logL(g) − logL(g + a) = +143.6) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 970 | 0.537 | 0.522 | +1.25 (z) | 0.792 / 0.775 | 1.11 (p=0.26) | weight of a: 0.99 (should be 1; LR p = 0.85; logL(U) − logL(g∘h only) = +519.5) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 30 | 0.267 | 0.366 | -2.04 (MC) | 0.933 / 0.895 | 4.22 (p=0.073) | weight of a: -0.05 (should be 0; LR p = 0.33; logL(g) − logL(g + a) = +150.8) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.532 | 0.514 | +1.54 (z) | 0.779 / 0.766 | 1.20 (p=0.054) | weight of a: 1.00 (should be 1; LR p = 0.99; logL(U) − logL(g∘h only) = +407.1) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 0.514 | 0.512 | +0.17 (z) | 0.784 / 0.798 | 0.89 (p=0.21) | weight of a: 0.90 (should be 1; LR p = 0.067; logL(U) − logL(g∘h only) = +413.4) |
| RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100 | ours_v2_beta1 | D | 976 | 0.514 | 0.511 | +0.22 (z) | 0.703 / 0.709 | 0.95 (p=0.62) | weight of a: 0.94 (should be 1; LR p = 0.29; logL(U) − logL(g∘h only) = +382.2) |
| RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100 | ours_v2_beta1 | O | 24 | 0.708 | 0.748 | -1.05 (MC) | 0.917 / 0.954 | 0.60 (p=0.17) | weight of a: 0.08 (should be 0; LR p = 0.47; logL(g) − logL(g + a) = +15.5) |
| RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 970 | 0.534 | 0.532 | +0.17 (z) | 0.695 / 0.711 | 0.94 (p=0.6) | weight of a: 0.87 (should be 1; LR p = 0.02; logL(U) − logL(g∘h only) = +349.8) |
| RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 30 | 0.733 | 0.630 | +2.58 (MC) | 0.833 / 0.929 | 0.61 (p=0.28) | weight of a: 0.07 (should be 0; LR p = 0.39; logL(g) − logL(g + a) = +15.9) |
| RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.534 | 0.527 | +0.55 (z) | 0.713 / 0.710 | 1.12 (p=0.31) | weight of a: 1.01 (should be 1; LR p = 0.83; logL(U) − logL(g∘h only) = +471.8) |
| RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 0.540 | 0.546 | -0.50 (z) | 0.772 / 0.793 | 0.81 (p=0.041) | weight of a: 0.96 (should be 1; LR p = 0.55; logL(U) − logL(g∘h only) = +471.9) |
| RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100 | ours_v2_beta1 | D | 988 | 0.515 | 0.507 | +0.64 (z) | 0.754 / 0.762 | 1.00 (p=0.97) | weight of a: 1.02 (should be 1; LR p = 0.77; logL(U) − logL(g∘h only) = +364.0) |
| RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100 | ours_v2_beta1 | O | 12 | 0.667 | 0.562 | +1.19 (MC) | 0.833 / 0.861 | 0.80 (p=0.73) | weight of a: -0.03 (should be 0; LR p = 0.39; logL(g) − logL(g + a) = +44.8) |
| RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 970 | 0.525 | 0.518 | +0.51 (z) | 0.754 / 0.757 | 1.03 (p=0.76) | weight of a: 0.98 (should be 1; LR p = 0.68; logL(U) − logL(g∘h only) = +354.0) |
| RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 30 | 0.633 | 0.640 | -0.15 (MC) | 0.900 / 0.916 | 1.33 (p=0.52) | weight of a: 0.01 (should be 0; LR p = 0.87; logL(g) − logL(g + a) = +68.9) |
| RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.539 | 0.524 | +1.31 (z) | 0.773 / 0.784 | 0.90 (p=0.22) | weight of a: 0.95 (should be 1; LR p = 0.5; logL(U) − logL(g∘h only) = +306.0) |
| RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 0.518 | 0.523 | -0.39 (z) | 0.761 / 0.780 | 0.99 (p=0.9) | weight of a: 1.02 (should be 1; LR p = 0.69; logL(U) − logL(g∘h only) = +525.0) |
| RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100 | ours_v2_beta1 | D | 978 | 0.519 | 0.528 | -0.63 (z) | 0.701 / 0.690 | 1.09 (p=0.43) | weight of a: 1.07 (should be 1; LR p = 0.31; logL(U) − logL(g∘h only) = +316.0) |
| RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100 | ours_v2_beta1 | O | 22 | 0.727 | 0.707 | +0.47 (MC) | 0.955 / 0.940 | 2.17 (p=0.43) | weight of a: 0.03 (should be 0; LR p = 0.67; logL(g) − logL(g + a) = +27.6) |
| RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 979 | 0.511 | 0.522 | -0.81 (z) | 0.681 / 0.674 | 0.94 (p=0.61) | weight of a: 1.07 (should be 1; LR p = 0.28; logL(U) − logL(g∘h only) = +301.8) |
| RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 21 | 0.762 | 0.745 | +0.39 (MC) | 0.952 / 0.952 | 0.84 (p=0.79) | weight of a: 0.05 (should be 0; LR p = 0.67; logL(g) − logL(g + a) = +6.8) |
| RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.552 | 0.537 | +1.11 (z) | 0.704 / 0.692 | 1.11 (p=0.32) | weight of a: 0.97 (should be 1; LR p = 0.49; logL(U) − logL(g∘h only) = +291.6) |
| RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 0.526 | 0.527 | -0.05 (z) | 0.724 / 0.737 | 0.95 (p=0.64) | weight of a: 0.91 (should be 1; LR p = 0.12; logL(U) − logL(g∘h only) = +372.8) |
| RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100 | ours_v2_beta1 | D | 981 | 0.557 | 0.544 | +1.01 (z) | 0.731 / 0.746 | 0.89 (p=0.19) | weight of a: 1.01 (should be 1; LR p = 0.91; logL(U) − logL(g∘h only) = +280.7) |
| RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100 | ours_v2_beta1 | O | 19 | 0.526 | 0.564 | -0.53 (MC) | 0.842 / 0.843 | 2.05 (p=0.41) | weight of a: -0.01 (should be 0; LR p = 0.77; logL(g) − logL(g + a) = +172.9) |
| RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 951 | 0.521 | 0.524 | -0.25 (z) | 0.738 / 0.751 | 0.94 (p=0.53) | weight of a: 0.98 (should be 1; LR p = 0.76; logL(U) − logL(g∘h only) = +355.7) |
| RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 49 | 0.408 | 0.408 | +0.02 (MC) | 0.939 / 0.956 | 1.25 (p=0.61) | weight of a: -0.03 (should be 0; LR p = 0.076; logL(g) − logL(g + a) = +645.0) |
| RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.520 | 0.519 | +0.07 (z) | 0.766 / 0.754 | 1.06 (p=0.47) | weight of a: 0.96 (should be 1; LR p = 0.58; logL(U) − logL(g∘h only) = +255.0) |
| RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 0.528 | 0.534 | -0.49 (z) | 0.765 / 0.759 | 1.00 (p=0.98) | weight of a: 1.05 (should be 1; LR p = 0.47; logL(U) − logL(g∘h only) = +263.4) |
| RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100 | ours_v2_beta1 | D | 983 | 0.477 | 0.468 | +0.66 (z) | 0.690 / 0.715 | 0.95 (p=0.61) | weight of a: 0.98 (should be 1; LR p = 0.65; logL(U) − logL(g∘h only) = +590.8) |
| RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100 | ours_v2_beta1 | O | 17 | 0.588 | 0.493 | +2.14 (MC) | 0.882 / 0.952 | 0.61 (p=0.45) | weight of a: 0.07 (should be 0; LR p = 0.82; logL(g) − logL(g + a) = +11.5) |
| RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 949 | 0.497 | 0.483 | +1.06 (z) | 0.713 / 0.709 | 1.07 (p=0.5) | weight of a: 0.96 (should be 1; LR p = 0.24; logL(U) − logL(g∘h only) = +609.7) |
| RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 51 | 0.471 | 0.464 | +0.42 (MC) | 0.980 / 0.982 | 2.21 (p=0.44) | weight of a: 0.03 (should be 0; LR p = 0.83; logL(g) − logL(g + a) = +13.1) |
| RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.493 | 0.479 | +1.09 (z) | 0.726 / 0.735 | 0.95 (p=0.55) | weight of a: 1.01 (should be 1; LR p = 0.65; logL(U) − logL(g∘h only) = +755.6) |
| RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 0.504 | 0.489 | +1.16 (z) | 0.712 / 0.698 | 1.11 (p=0.3) | weight of a: 1.02 (should be 1; LR p = 0.43; logL(U) − logL(g∘h only) = +661.5) |
| RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100 | ours_v2_beta1 | D | 967 | 0.477 | 0.489 | -0.88 (z) | 0.683 / 0.700 | 0.93 (p=0.43) | weight of a: 1.01 (should be 1; LR p = 0.73; logL(U) − logL(g∘h only) = +718.6) |
| RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100 | ours_v2_beta1 | O | 33 | 0.394 | 0.411 | -0.41 (MC) | 0.879 / 0.909 | 1.30 (p=0.62) | weight of a: 0.10 (should be 0; LR p = 0.68; logL(g) − logL(g + a) = +18.4) |
| RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 985 | 0.509 | 0.508 | +0.08 (z) | 0.694 / 0.690 | 1.07 (p=0.5) | weight of a: 1.01 (should be 1; LR p = 0.8; logL(U) − logL(g∘h only) = +593.2) |
| RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 15 | 0.467 | 0.425 | +0.71 (MC) | 0.933 / 0.919 | 8.14 (p=0.25) | weight of a: 0.01 (should be 0; LR p = 0.97; logL(g) − logL(g + a) = +8.5) |
| RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.504 | 0.498 | +0.47 (z) | 0.757 / 0.736 | 1.10 (p=0.26) | weight of a: 1.01 (should be 1; LR p = 0.84; logL(U) − logL(g∘h only) = +781.0) |
| RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 0.504 | 0.509 | -0.36 (z) | 0.689 / 0.685 | 1.04 (p=0.74) | weight of a: 0.99 (should be 1; LR p = 0.65; logL(U) − logL(g∘h only) = +569.2) |
| RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100 | ours_v2_beta1 | D | 977 | 0.503 | 0.493 | +0.67 (z) | 0.684 / 0.681 | 0.96 (p=0.71) | weight of a: 0.96 (should be 1; LR p = 0.13; logL(U) − logL(g∘h only) = +580.2) |
| RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100 | ours_v2_beta1 | O | 23 | 0.609 | 0.624 | -0.58 (MC) | 1.000 / 0.981 | 20.00 (p=0.33) | weight of a: -0.32 (should be 0; LR p = 0.67; logL(g) − logL(g + a) = +23.4) |
| RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 978 | 0.487 | 0.492 | -0.39 (z) | 0.672 / 0.684 | 0.94 (p=0.49) | weight of a: 0.99 (should be 1; LR p = 0.86; logL(U) − logL(g∘h only) = +560.8) |
| RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 22 | 0.545 | 0.575 | -0.74 (MC) | 0.955 / 0.955 | 1.28 (p=0.71) | weight of a: 0.07 (should be 0; LR p = 0.74; logL(g) − logL(g + a) = +13.9) |
| RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.513 | 0.506 | +0.56 (z) | 0.727 / 0.722 | 1.02 (p=0.84) | weight of a: 1.01 (should be 1; LR p = 0.68; logL(U) − logL(g∘h only) = +624.3) |
| RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 0.510 | 0.505 | +0.37 (z) | 0.671 / 0.672 | 1.19 (p=0.1) | weight of a: 0.98 (should be 1; LR p = 0.55; logL(U) − logL(g∘h only) = +515.7) |
| RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100 | ours_v2_beta1 | D | 974 | 0.507 | 0.495 | +0.88 (z) | 0.674 / 0.667 | 1.03 (p=0.81) | weight of a: 1.05 (should be 1; LR p = 0.34; logL(U) − logL(g∘h only) = +254.5) |
| RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100 | ours_v2_beta1 | O | 26 | 0.538 | 0.539 | -0.01 (MC) | 1.000 / 0.922 | 20.00 (p=0.033) | weight of a: -1.82 (should be 0; LR p = 0.21; logL(g) − logL(g + a) = +18.5) |
| RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 980 | 0.508 | 0.507 | +0.08 (z) | 0.672 / 0.686 | 0.90 (p=0.29) | weight of a: 0.99 (should be 1; LR p = 0.75; logL(U) − logL(g∘h only) = +316.5) |
| RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 20 | 0.500 | 0.519 | -0.55 (MC) | 0.950 / 0.963 | 2.85 (p=0.49) | weight of a: -0.46 (should be 0; LR p = 0.74; logL(g) − logL(g + a) = +1.6) |
| RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.523 | 0.519 | +0.28 (z) | 0.701 / 0.689 | 1.05 (p=0.63) | weight of a: 1.04 (should be 1; LR p = 0.33; logL(U) − logL(g∘h only) = +404.4) |
| RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 0.513 | 0.509 | +0.32 (z) | 0.668 / 0.675 | 1.02 (p=0.88) | weight of a: 0.99 (should be 1; LR p = 0.84; logL(U) − logL(g∘h only) = +278.5) |

**Query quality**

| task | method | type | n | foregone (|gap| > 3 s) | median |gap| / s | near-duplicate | repeated pair | comparison designs on a cube vertex |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100 | ours_v2_beta1 | D | 939 | 26 % | 0.9 | 0.0 % | 13 % | 0 % |
| RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100 | ours_v2_beta1 | O | 61 | 93 % | 8.7 | 0.0 % | 18 % | – |
| RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 977 | 23 % | 0.7 | 0.0 % | 10 % | 0 % |
| RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 23 | 87 % | 8.6 | 0.0 % | 0 % | – |
| RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 22 % | 0.7 | 0.0 % | 9 % | 0 % |
| RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 26 % | 0.8 | 0.0 % | 17 % | 0 % |
| RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100 | ours_v2_beta1 | D | 978 | 35 % | 1.1 | 0.0 % | 10 % | 0 % |
| RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100 | ours_v2_beta1 | O | 22 | 45 % | 2.3 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 959 | 36 % | 1.4 | 0.0 % | 9 % | 0 % |
| RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 41 | 56 % | 3.8 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 35 % | 1.3 | 0.0 % | 8 % | 0 % |
| RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 36 % | 1.6 | 0.0 % | 9 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1 | D | 974 | 25 % | 0.6 | 0.0 % | 17 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1 | O | 26 | 92 % | 7.1 | 0.0 % | 0 % | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 961 | 26 % | 0.7 | 0.0 % | 17 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 39 | 85 % | 9.6 | 0.0 % | 0 % | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 26 % | 0.7 | 0.0 % | 15 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 33 % | 0.8 | 0.0 % | 21 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | D | 961 | 33 % | 1.3 | 0.0 % | 11 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | O | 39 | 64 % | 5.0 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 970 | 34 % | 1.1 | 0.0 % | 10 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 30 | 60 % | 3.8 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 32 % | 1.0 | 0.0 % | 9 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 39 % | 1.5 | 0.0 % | 12 % | 0 % |
| RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100 | ours_v2_beta1 | D | 976 | 23 % | 0.5 | 0.0 % | 22 % | 0 % |
| RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100 | ours_v2_beta1 | O | 24 | 75 % | 4.4 | 0.0 % | 0 % | – |
| RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 970 | 25 % | 0.5 | 0.0 % | 19 % | 0 % |
| RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 30 | 73 % | 7.2 | 0.0 % | 0 % | – |
| RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 25 % | 0.5 | 0.0 % | 18 % | 0 % |
| RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 41 % | 1.5 | 0.0 % | 28 % | 0 % |
| RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100 | ours_v2_beta1 | D | 988 | 29 % | 1.0 | 0.0 % | 15 % | 0 % |
| RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100 | ours_v2_beta1 | O | 12 | 50 % | 2.7 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 970 | 30 % | 0.9 | 0.0 % | 16 % | 0 % |
| RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 30 | 57 % | 3.5 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 31 % | 1.2 | 0.0 % | 11 % | 0 % |
| RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 35 % | 1.2 | 0.0 % | 18 % | 0 % |
| RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100 | ours_v2_beta1 | D | 978 | 18 % | 0.5 | 0.0 % | 25 % | 0 % |
| RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100 | ours_v2_beta1 | O | 22 | 82 % | 6.3 | 0.0 % | 0 % | – |
| RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 979 | 19 % | 0.3 | 0.0 % | 30 % | 0 % |
| RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 21 | 71 % | 8.2 | 0.0 % | 0 % | – |
| RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 18 % | 0.5 | 0.0 % | 24 % | 0 % |
| RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 30 % | 0.7 | 0.0 % | 30 % | 0 % |
| RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100 | ours_v2_beta1 | D | 981 | 24 % | 0.8 | 0.0 % | 15 % | 0 % |
| RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100 | ours_v2_beta1 | O | 19 | 58 % | 3.4 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 951 | 25 % | 0.9 | 0.0 % | 14 % | 0 % |
| RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 49 | 82 % | 5.6 | 0.0 % | 24 % | – |
| RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 24 % | 1.0 | 0.0 % | 12 % | 0 % |
| RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 27 % | 1.0 | 0.0 % | 14 % | 0 % |
| RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100 | ours_v2_beta1 | D | 983 | 20 % | 0.7 | 0.0 % | 13 % | 0 % |
| RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100 | ours_v2_beta1 | O | 17 | 82 % | 8.9 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 949 | 20 % | 0.6 | 0.0 % | 14 % | 0 % |
| RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 51 | 92 % | 7.1 | 0.0 % | 33 % | – |
| RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 24 % | 0.7 | 0.0 % | 9 % | 0 % |
| RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 20 % | 0.4 | 0.0 % | 12 % | 0 % |
| RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100 | ours_v2_beta1 | D | 967 | 21 % | 0.5 | 0.0 % | 12 % | 0 % |
| RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100 | ours_v2_beta1 | O | 33 | 67 % | 4.7 | 0.0 % | 6 % | – |
| RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 985 | 18 % | 0.5 | 0.0 % | 12 % | 0 % |
| RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 15 | 73 % | 8.4 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 21 % | 0.8 | 0.0 % | 8 % | 0 % |
| RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 19 % | 0.4 | 0.0 % | 14 % | 0 % |
| RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100 | ours_v2_beta1 | D | 977 | 16 % | 0.5 | 0.0 % | 11 % | 0 % |
| RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100 | ours_v2_beta1 | O | 23 | 91 % | 9.1 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 978 | 15 % | 0.4 | 0.0 % | 11 % | 0 % |
| RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 22 | 73 % | 8.6 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 19 % | 0.7 | 0.0 % | 11 % | 0 % |
| RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 16 % | 0.4 | 0.0 % | 12 % | 0 % |
| RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100 | ours_v2_beta1 | D | 974 | 15 % | 0.3 | 0.0 % | 24 % | 0 % |
| RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100 | ours_v2_beta1 | O | 26 | 73 % | 8.7 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 980 | 17 % | 0.5 | 0.0 % | 22 % | 0 % |
| RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 20 | 80 % | 11.5 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 18 % | 0.5 | 0.0 % | 18 % | 0 % |
| RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 1000 | 18 % | 0.4 | 0.0 % | 21 % | 0 % |

**Binned reliability, all O-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 220 | 0.003 | 0.000 | -0.79 |
| [0.02, 0.10) | 31 | 0.060 | 0.065 | +0.11 |
| [0.10, 0.30) | 35 | 0.192 | 0.171 | -0.32 |
| [0.30, 0.50) | 32 | 0.405 | 0.531 | +1.47 |
| [0.50, 0.70) | 27 | 0.565 | 0.407 | -1.65 |
| [0.70, 0.90) | 36 | 0.837 | 0.917 | +1.31 |
| [0.90, 0.98) | 57 | 0.952 | 0.947 | -0.15 |
| [0.98, 1.00) | 257 | 0.998 | 1.000 | +0.64 |

**Binned reliability, all D-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 4430 | 0.003 | 0.002 | -0.58 |
| [0.02, 0.10) | 1850 | 0.054 | 0.043 | -2.08 |
| [0.10, 0.30) | 3786 | 0.210 | 0.203 | -1.15 |
| [0.30, 0.50) | 12816 | 0.423 | 0.444 | +4.63 |
| [0.50, 0.70) | 12850 | 0.576 | 0.586 | +2.22 |
| [0.70, 0.90) | 3971 | 0.791 | 0.781 | -1.58 |
| [0.90, 0.98) | 1778 | 0.946 | 0.941 | -0.92 |
| [0.98, 1.00) | 5824 | 0.998 | 0.997 | -1.33 |

## C. Information access and budgets — WARN

- **WARN** exact_h runs present ({'ours_v2_beta1_exacth': 120}): these read the TRUE h(x) at any design without a simulation being counted (N_S = 0 in the log). They are diagnostics with unlimited simulator access, not methods at the protocol's budget; never rank them with the others
- **WARN** RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'ours_v2_beta1': '21.8', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '24.5'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'ours_v2_beta1': '25.5', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '31.2'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'ours_v2_beta1': '36.2', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '40.4'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'ours_v2_beta1': '25.8', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '29.8'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'ours_v2_beta1': '34.4', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '45.7'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'ours_v2_beta1': '32.1', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '35.1'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'ours_v2_beta1': '43.8', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '47.7'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'ours_v2_beta1': '38.2', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '37.4'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'ours_v2_beta1': '26.3', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '23.6'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'ours_v2_beta1': '25.9', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '21.8'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'ours_v2_beta1': '22.9', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '20.4'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'ours_v2_beta1': '37.1', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '35.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **NA** λ-invariance of methods without design comparisons: no such method was run independently at two values of λ in this directory
- **PASS** per-run information access, counts and budgets: 0 violation(s) in 480 runs
- **PASS** initial designs identical across methods (and λ) for the same problem/dimension/seed: 120/120 (problem, seed) cells consistent

**Query counts per task and method (mean [min–max] over seeds)**

| task | method | runs | N_S | N_O | N_D |
| --- | --- | --- | --- | --- | --- |
| RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100 | ours_v2_beta1 | 10 | 21.8 [17–28] | 6.1 [0–32] | 93.9 [68–100] |
| RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 2.3 [0–5] | 97.7 [95–100] |
| RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 24.5 [18–55] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100 | ours_v2_beta1 | 10 | 25.5 [20–33] | 2.2 [0–5] | 97.8 [95–100] |
| RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 4.1 [1–19] | 95.9 [81–99] |
| RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 31.2 [19–66] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1 | 10 | 36.2 [23–62] | 2.6 [0–7] | 97.4 [93–100] |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 3.9 [1–12] | 96.1 [88–99] |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 40.4 [21–62] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | 10 | 25.8 [21–35] | 3.9 [0–14] | 96.1 [86–100] |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 3.0 [1–7] | 97.0 [93–99] |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 29.8 [20–66] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100 | ours_v2_beta1 | 10 | 34.4 [19–62] | 2.4 [1–5] | 97.6 [95–99] |
| RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 3.0 [0–9] | 97.0 [91–100] |
| RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 45.7 [22–62] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100 | ours_v2_beta1 | 10 | 32.1 [21–66] | 1.2 [0–2] | 98.8 [98–100] |
| RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 3.0 [0–5] | 97.0 [95–100] |
| RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 35.1 [21–66] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100 | ours_v2_beta1 | 10 | 43.8 [21–62] | 2.2 [0–7] | 97.8 [93–100] |
| RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 2.1 [0–7] | 97.9 [93–100] |
| RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 47.7 [23–62] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100 | ours_v2_beta1 | 10 | 38.2 [24–66] | 1.9 [0–4] | 98.1 [96–100] |
| RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 4.9 [0–35] | 95.1 [65–100] |
| RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 37.4 [24–66] | 0.0 [0–0] | 100.0 [100–100] |
| RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100 | ours_v2_beta1 | 10 | 26.3 [16–50] | 1.7 [1–4] | 98.3 [96–99] |
| RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 5.1 [0–34] | 94.9 [66–100] |
| RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 23.6 [15–60] | 0.0 [0–0] | 100.0 [100–100] |
| RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100 | ours_v2_beta1 | 10 | 25.9 [14–60] | 3.3 [0–16] | 96.7 [84–100] |
| RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 1.5 [0–3] | 98.5 [97–100] |
| RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 21.8 [18–26] | 0.0 [0–0] | 100.0 [100–100] |
| RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100 | ours_v2_beta1 | 10 | 22.9 [18–31] | 2.3 [1–4] | 97.7 [96–99] |
| RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 2.2 [0–4] | 97.8 [96–100] |
| RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 20.4 [16–24] | 0.0 [0–0] | 100.0 [100–100] |
| RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100 | ours_v2_beta1 | 10 | 37.1 [21–60] | 2.6 [1–5] | 97.4 [95–99] |
| RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 2.0 [0–3] | 98.0 [97–100] |
| RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 35.0 [19–60] | 0.0 [0–0] | 100.0 [100–100] |

## D. Completeness, balance, mixtures — WARN

- **WARN** run options vary within the directory: {'a_coords': ['[0, 1, 2, 3]', '[0, 1, 2]', '[0, 1]', '[0]', '[1, 2, 3, 0]', '[1, 2, 3]', '[1, 2]', '[1]']}
- **NA** no task list given (--tasks): cells or whole methods/problems that never produced a log cannot be detected, only imbalance among what is present
- PASS × 16 (e.g. 480/480 logs have the full checkpoint sequence)

**Seeds present per task and method**

| task | method | n | seeds | missing vs union |
| --- | --- | --- | --- | --- |
| RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |

## E. Model health — WARN

- **WARN** RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 4 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_gh = 0.44; ours_v2_beta1_exacth: slope_gh = 0.28; pbo_v2_beta1: slope_U = 0.36; sim_design_composite_v2_beta1: slope_gh = 0.23
- **WARN** RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 3 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1_exacth: slope_gh = 0.48; pbo_v2_beta1: slope_U = 0.35; sim_design_composite_v2_beta1: slope_gh = 0.39
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 4 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.45, slope_gh = 0.29, slope_a = 0.44; ours_v2_beta1_exacth: slope_U = 0.42, slope_gh = 0.28, slope_a = 0.41; pbo_v2_beta1: slope_U = 0.27; sim_design_composite_v2_beta1: slope_gh = 0.08
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 4 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.41, slope_gh = 0.42, slope_a = 0.41; ours_v2_beta1_exacth: slope_U = 0.48, slope_gh = 0.48, slope_a = 0.49; pbo_v2_beta1: slope_U = 0.28; sim_design_composite_v2_beta1: slope_gh = 0.29
- **WARN** RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 4 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.30, slope_gh = 0.24, slope_a = 0.28; ours_v2_beta1_exacth: slope_U = 0.24, slope_gh = 0.23, slope_a = 0.22; pbo_v2_beta1: slope_U = 0.20; sim_design_composite_v2_beta1: slope_U = 0.40, slope_gh = 0.05, slope_a = 0.39
- **WARN** RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 4 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.34, slope_gh = 0.38, slope_a = 0.33; ours_v2_beta1_exacth: slope_U = 0.41, slope_gh = 0.33, slope_a = 0.42; pbo_v2_beta1: slope_U = 0.19; sim_design_composite_v2_beta1: slope_U = 0.40, slope_gh = 0.40, slope_a = 0.40
- **WARN** RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 4 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.25, slope_gh = 0.26, slope_a = 0.23; ours_v2_beta1_exacth: slope_U = 0.20, slope_gh = 0.24, slope_a = 0.19; pbo_v2_beta1: slope_U = 0.14; sim_design_composite_v2_beta1: slope_U = 0.32, slope_gh = 0.13, slope_a = 0.31
- **WARN** RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 4 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.25, slope_gh = 0.45, slope_a = 0.25; ours_v2_beta1_exacth: slope_U = 0.26, slope_gh = 0.43, slope_a = 0.26; pbo_v2_beta1: slope_U = 0.15; sim_design_composite_v2_beta1: slope_U = 0.28, slope_gh = 0.33, slope_a = 0.28
- **WARN** RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 4 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_gh = 0.41, slope_a = 0.47; ours_v2_beta1_exacth: slope_gh = 0.46; pbo_v2_beta1: slope_U = 0.49; sim_design_composite_v2_beta1: slope_gh = 0.41, slope_a = 0.43
- **WARN** RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 4 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_gh = 0.48; ours_v2_beta1_exacth: slope_a = 0.33; pbo_v2_beta1: slope_U = 0.37; sim_design_composite_v2_beta1: slope_gh = 0.43, slope_a = 0.47
- **WARN** RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 3 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_gh = 0.44, slope_a = 0.28; ours_v2_beta1_exacth: slope_gh = 0.39, slope_a = 0.28; sim_design_composite_v2_beta1: slope_gh = 0.34, slope_a = 0.21
- **WARN** RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 4 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.47, slope_gh = 0.30, slope_a = 0.42; ours_v2_beta1_exacth: slope_U = 0.48, slope_gh = 0.41, slope_a = 0.35; pbo_v2_beta1: slope_U = 0.30; sim_design_composite_v2_beta1: slope_gh = 0.32, slope_a = 0.38
- **WARN** RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 1/10 seeds and identical recommendations at every checkpoint in 1/10 — the two settings do not differ in effect
- **WARN** RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 1/10 seeds and identical recommendations at every checkpoint in 1/10 — the two settings do not differ in effect
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 2/10 seeds and identical recommendations at every checkpoint in 2/10 — the two settings do not differ in effect
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 1/10 seeds and identical recommendations at every checkpoint in 1/10 — the two settings do not differ in effect
- **WARN** RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 1/10 seeds and identical recommendations at every checkpoint in 1/10 — the two settings do not differ in effect
- **WARN** RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 2/10 seeds and identical recommendations at every checkpoint in 2/10 — the two settings do not differ in effect
- **WARN** RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 1/10 seeds and identical recommendations at every checkpoint in 1/10 — the two settings do not differ in effect
- **WARN** RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 2/10 seeds and identical recommendations at every checkpoint in 2/10 — the two settings do not differ in effect
- **NA** hyperparameter bounds/priors are not logged: pile-up at the directory-wide extreme is used as a proxy for 'at bound'
- **NA** identical-queries-across-λ: only one λ per method in this directory
- **NA** fields absent from the logs that would make model-health checks direct: `hyperparameters` (kernel hyperparameters after every fit, with their bounds/priors); `fit_log` (per-fit convergence flag, iterations, gradient norm); `env` (OMP/MKL thread env, hostname, device)
- **INFO** identical-trajectory test across methods done for every method pair with common seeds
- **PASS** non-finite values: 0 log(s) affected

**Fit status (as logged)**

| method | runs | non-converged fits / run | per human comparison | fit exceptions | other events |
| --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 120 | 0.1 | 0.00 | 0 | – |
| ours_v2_beta1_exacth | 120 | 0.3 | 0.00 | 0 | – |
| pbo_v2_beta1 | 120 | 0.0 | 0.00 | 0 | – |
| sim_design_composite_v2_beta1 | 120 | 0.7 | 0.01 | 0 | – |

**Logged hyperparameters (checkpoint diagnostics); pile-up = share within 1 % of the directory-wide min / max**

| hyperparameter | method | n values | min | median | max | at min | at max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ls_a | ours_v2_beta1 | 6400 | 0.045 | 0.970 | 9.436 | 0 % | 0 % |
| ls_a | ours_v2_beta1_exacth | 6400 | 0.051 | 0.935 | 6.624 | 0 % | 0 % |
| ls_a | pbo_v2_beta1 | 6400 | 0.060 | 0.821 | 7.774 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_beta1 | 6400 | 0.083 | 0.968 | 7.454 | 0 % | 0 % |
| rho | ours_v2_beta1 | 1200 | 0.212 | 2.163 | 39.330 | 0 % | 0 % |
| rho | ours_v2_beta1_exacth | 1200 | 0.237 | 2.073 | 53.798 | 0 % | 0 % |
| rho | sim_design_composite_v2_beta1 | 1200 | 0.309 | 2.144 | 77.533 | 0 % | 0 % |
| s2 | ours_v2_beta1 | 1200 | 1.857 | 14.617 | 1000.000 | 0 % | 0 % |
| s2 | ours_v2_beta1_exacth | 1200 | 2.395 | 13.213 | 834.589 | 0 % | 0 % |
| s2 | pbo_v2_beta1 | 1200 | 2.091 | 16.159 | 1000.000 | 0 % | 0 % |
| s2 | sim_design_composite_v2_beta1 | 1200 | 1.857 | 13.227 | 1000.000 | 0 % | 0 % |

**Logged model diagnostics at the final checkpoint (mean over seeds; computed by pmpbo, not re-derived)**

| task | method | slope Û | slope ĝĥ | slope â | corr â | corr Û | corr ĝĥ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100 | ours_v2_beta1 | 1.13 | 0.44 | 0.98 | 0.77 | 0.82 | 0.73 |
| RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.73 | 0.28 | 0.62 | 0.75 | 0.84 | 0.68 |
| RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100 | pbo_v2_beta1 | 0.36 | – | – | – | 0.89 | – |
| RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 1.02 | 0.23 | 0.86 | 0.71 | 0.79 | 0.58 |
| RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100 | ours_v2_beta1 | 0.56 | 0.52 | 0.57 | 0.85 | 0.86 | 0.69 |
| RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.54 | 0.48 | 0.54 | 0.83 | 0.86 | 0.65 |
| RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100 | pbo_v2_beta1 | 0.35 | – | – | – | 0.84 | – |
| RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.66 | 0.39 | 0.69 | 0.85 | 0.85 | 0.49 |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1 | 0.45 | 0.29 | 0.44 | 0.84 | 0.88 | 0.75 |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.42 | 0.28 | 0.41 | 0.83 | 0.85 | 0.72 |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v2_beta1 | 0.27 | – | – | – | 0.88 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.56 | 0.08 | 0.56 | 0.83 | 0.87 | 0.30 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | 0.41 | 0.42 | 0.41 | 0.82 | 0.83 | 0.60 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.48 | 0.48 | 0.49 | 0.85 | 0.86 | 0.64 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v2_beta1 | 0.28 | – | – | – | 0.81 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.58 | 0.29 | 0.59 | 0.83 | 0.84 | 0.51 |
| RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100 | ours_v2_beta1 | 0.30 | 0.24 | 0.28 | 0.82 | 0.85 | 0.71 |
| RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.24 | 0.23 | 0.22 | 0.79 | 0.83 | 0.77 |
| RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100 | pbo_v2_beta1 | 0.20 | – | – | – | 0.84 | – |
| RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.40 | 0.05 | 0.39 | 0.86 | 0.88 | 0.31 |
| RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100 | ours_v2_beta1 | 0.34 | 0.38 | 0.33 | 0.80 | 0.81 | 0.64 |
| RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.41 | 0.33 | 0.42 | 0.83 | 0.84 | 0.58 |
| RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100 | pbo_v2_beta1 | 0.19 | – | – | – | 0.85 | – |
| RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.40 | 0.40 | 0.40 | 0.81 | 0.82 | 0.60 |
| RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100 | ours_v2_beta1 | 0.25 | 0.26 | 0.23 | 0.78 | 0.80 | 0.76 |
| RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.20 | 0.24 | 0.19 | 0.75 | 0.77 | 0.76 |
| RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100 | pbo_v2_beta1 | 0.14 | – | – | – | 0.84 | – |
| RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.32 | 0.13 | 0.31 | 0.83 | 0.85 | 0.47 |
| RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100 | ours_v2_beta1 | 0.25 | 0.45 | 0.25 | 0.82 | 0.79 | 0.63 |
| RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.26 | 0.43 | 0.26 | 0.80 | 0.79 | 0.74 |
| RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100 | pbo_v2_beta1 | 0.15 | – | – | – | 0.74 | – |
| RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.28 | 0.33 | 0.28 | 0.85 | 0.83 | 0.61 |
| RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100 | ours_v2_beta1 | 0.73 | 0.41 | 0.47 | 0.59 | 0.85 | 0.74 |
| RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100 | ours_v2_beta1_exacth | 1.17 | 0.46 | 0.77 | 0.51 | 0.79 | 0.58 |
| RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100 | pbo_v2_beta1 | 0.49 | – | – | – | 0.76 | – |
| RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.75 | 0.41 | 0.43 | 0.56 | 0.83 | 0.65 |
| RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100 | ours_v2_beta1 | 0.71 | 0.48 | 0.52 | 0.58 | 0.80 | 0.77 |
| RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.61 | 0.52 | 0.33 | 0.63 | 0.87 | 0.82 |
| RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100 | pbo_v2_beta1 | 0.37 | – | – | – | 0.71 | – |
| RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.70 | 0.43 | 0.47 | 0.58 | 0.84 | 0.75 |
| RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100 | ours_v2_beta1 | 0.59 | 0.44 | 0.28 | 0.59 | 0.83 | 0.79 |
| RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.59 | 0.39 | 0.28 | 0.48 | 0.82 | 0.74 |
| RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100 | pbo_v2_beta1 | 0.56 | – | – | – | 0.68 | – |
| RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.54 | 0.34 | 0.21 | 0.40 | 0.82 | 0.70 |
| RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100 | ours_v2_beta1 | 0.47 | 0.30 | 0.42 | 0.71 | 0.83 | 0.79 |
| RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.48 | 0.41 | 0.35 | 0.71 | 0.91 | 0.92 |
| RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100 | pbo_v2_beta1 | 0.30 | – | – | – | 0.72 | – |
| RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.54 | 0.32 | 0.38 | 0.58 | 0.83 | 0.75 |

**Recommendations: cube corners and frozen recommendations**

| task | method | runs | final rec on exact vertex | final-rec coords exactly 0/1 | x* coords on bound | compared designs on vertex | frozen over 2nd half | never changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 16 % | 1/5 | 0 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0/10 | 20 % | 1/5 | 0 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 22 % | 1/5 | 0 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0/10 | 14 % | 1/5 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 23 % | 2/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0/10 | 34 % | 2/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 30 % | 2/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0/10 | 33 % | 2/7 | 0 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 38 % | 2/5 | 0 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0/10 | 34 % | 2/5 | 0 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 38 % | 2/5 | 0 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0/10 | 38 % | 2/5 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 36 % | 2/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0/10 | 34 % | 2/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 33 % | 2/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0/10 | 34 % | 2/7 | 0 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 54 % | 3/5 | 0 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0/10 | 56 % | 3/5 | 0 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 52 % | 3/5 | 0 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0/10 | 56 % | 3/5 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 60 % | 4/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0/10 | 56 % | 4/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 57 % | 4/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0/10 | 51 % | 4/7 | 0 % | 0 % | 0 % |
| RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 74 % | 4/5 | 0 % | 0 % | 0 % |
| RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0/10 | 78 % | 4/5 | 0 % | 0 % | 0 % |
| RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 78 % | 4/5 | 0 % | 0 % | 0 % |
| RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0/10 | 72 % | 4/5 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 60 % | 5/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0/10 | 63 % | 5/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 64 % | 5/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0/10 | 60 % | 5/7 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 2 % | 0/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0/10 | 0 % | 0/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 2 % | 0/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0/10 | 0 % | 0/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 10 % | 0/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0/10 | 15 % | 0/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 12 % | 0/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0/10 | 18 % | 0/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 18 % | 1/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0/10 | 18 % | 1/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 25 % | 1/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0/10 | 28 % | 1/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 52 % | 2/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100 | ours_v2_beta1_exacth | 10 | 0/10 | 60 % | 2/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 62 % | 2/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 10 | 0/10 | 55 % | 2/4 | 0 % | 0 % | 0 % |

**Methods sharing a prefix of identical comparisons (same seed); expected when they share a code path and schedule**

| task | method 1 | method 2 | seeds | mean identical prefix (comparisons) | fully identical | identical recommendations |
| --- | --- | --- | --- | --- | --- | --- |
| RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 16.9 | 1 | 1 |
| RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 13.0 | 1 | 1 |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 22.1 | 2 | 2 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 13.8 | 1 | 1 |
| RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 7.6 | 0 | 0 |
| RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 13.0 | 1 | 1 |
| RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 22.5 | 2 | 2 |
| RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 20.1 | 1 | 1 |
| RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 3.0 | 0 | 0 |
| RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 21.3 | 2 | 2 |
| RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100 | ours_v2_beta1_exacth | sim_design_composite_v2_beta1 | 10 | 1.0 | 0 | 0 |
| RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 3.2 | 0 | 0 |
| RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100 | ours_v2_beta1_exacth | sim_design_composite_v2_beta1 | 10 | 1.0 | 0 | 0 |
| RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 3.3 | 0 | 0 |
| RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100 | ours_v2_beta1_exacth | sim_design_composite_v2_beta1 | 10 | 1.0 | 0 | 0 |

## F. Determinism (reruns) — PASS

- **INFO** determinism: 3/3 randomly chosen logs reproduced bit-identically with a snapshot of /pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521_suite (content hash bdad7f6e3f9c); candidates: 480 of 480 logs
- **PASS** rerun of RE37_chebyshev_bump_lam0.838_dnat_7082cd__ours_v2_beta1__b100__s3.json: 124 queries and 10 checkpoint regrets bit-identical (threads 1)
- **PASS** rerun of RE34_chebyshev_bump_lam2.12_dnat_7d8137__pbo_v2_beta1__b100__s1.json: 100 queries and 10 checkpoint regrets bit-identical (threads 1)
- **PASS** rerun of RE37_chebyshev_bump_lam0.931_dnat_d6f250__ours_v2_beta1_exacth__b100__s8.json: 100 queries and 10 checkpoint regrets bit-identical (threads 1)

## G. Statistics (independent recomputation) — PASS

- **NA** no project summary given (--diff-summary FILE): the audit's tables were not diffed against the project's
- **INFO** statistics written to reports/suite/suite_da_stats.csv (one row per task × method × checkpoint, and per method pair)
- **PASS** independent statistics computed per task for 12 task(s); nothing is pooled across tasks; paired differences use the seed intersection

**RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.03279**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0087 ± 0.0022 | 0.27 | 0.0053 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0142 ± 0.0061 | 0.43 | 0.0080 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0133 ± 0.0057 | 0.41 | 0.0073 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0156 ± 0.0049 | 0.47 | 0.0116 |

**RE34/chebyshev/bump[0,1,2,3]/lam=2.12/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | -0.0055 ± 0.0059 | -0.17 | 6/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | -0.0046 ± 0.0066 | -0.14 | 6/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0069 ± 0.0057 | -0.21 | 6/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | +0.0008 ± 0.0078 | +0.03 | 3/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | -0.0014 ± 0.0087 | -0.04 | 6/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0022 ± 0.0025 | -0.07 | 6/10 |

**RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.01254**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0107 ± 0.0025 | 0.86 | 0.0078 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0064 ± 0.0013 | 0.51 | 0.0065 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0112 ± 0.0029 | 0.89 | 0.0105 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0114 ± 0.0036 | 0.90 | 0.0055 |

**RE41/chebyshev/bump[0,1,2,3]/lam=4.27/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | +0.0043 ± 0.0028 | +0.34 | 3/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | -0.0004 ± 0.0038 | -0.03 | 4/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0006 ± 0.0042 | -0.05 | 3/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | -0.0047 ± 0.0034 | -0.38 | 6/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | -0.0049 ± 0.0038 | -0.39 | 6/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0002 ± 0.0039 | -0.02 | 6/10 |

**RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.03279**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0091 ± 0.0057 | 0.28 | 0.0032 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0165 ± 0.0077 | 0.50 | 0.0066 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0033 ± 0.0007 | 0.10 | 0.0028 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0054 ± 0.0026 | 0.17 | 0.0024 |

**RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | -0.0074 ± 0.0104 | -0.23 | 8/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | +0.0058 ± 0.0052 | +0.18 | 3/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0037 ± 0.0063 | +0.11 | 2/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | +0.0132 ± 0.0082 | +0.40 | 2/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | +0.0111 ± 0.0082 | +0.34 | 2/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0022 ± 0.0028 | -0.07 | 4/10 |

**RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.01254**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0156 ± 0.0043 | 1.24 | 0.0100 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0083 ± 0.0017 | 0.66 | 0.0076 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0108 ± 0.0030 | 0.86 | 0.0074 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0076 ± 0.0011 | 0.60 | 0.0065 |

**RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | +0.0073 ± 0.0038 | +0.58 | 4/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | +0.0048 ± 0.0054 | +0.38 | 3/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0080 ± 0.0039 | +0.64 | 3/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | -0.0026 ± 0.0039 | -0.20 | 6/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | +0.0007 ± 0.0019 | +0.06 | 5/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0033 ± 0.0036 | +0.26 | 6/10 |

**RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.03279**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0066 ± 0.0034 | 0.20 | 0.0023 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0055 ± 0.0023 | 0.17 | 0.0023 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0070 ± 0.0038 | 0.21 | 0.0013 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0034 ± 0.0011 | 0.10 | 0.0014 |

**RE34/chebyshev/bump[0,1]/lam=3.86/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | +0.0010 ± 0.0047 | +0.03 | 4/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | -0.0004 ± 0.0059 | -0.01 | 4/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0032 ± 0.0036 | +0.10 | 4/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | -0.0014 ± 0.0042 | -0.04 | 5/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | +0.0021 ± 0.0023 | +0.06 | 6/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0035 ± 0.0043 | +0.11 | 6/10 |

**RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.01254**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0074 ± 0.0017 | 0.59 | 0.0061 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0058 ± 0.0017 | 0.46 | 0.0044 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0149 ± 0.0052 | 1.19 | 0.0087 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0078 ± 0.0018 | 0.62 | 0.0047 |

**RE41/chebyshev/bump[0,1]/lam=6.63/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | +0.0016 ± 0.0025 | +0.13 | 4/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | -0.0075 ± 0.0053 | -0.60 | 6/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0004 ± 0.0022 | -0.03 | 5/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | -0.0091 ± 0.0052 | -0.73 | 5/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | -0.0020 ± 0.0022 | -0.16 | 6/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0071 ± 0.0053 | +0.57 | 5/10 |

**RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.03279**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0114 ± 0.0081 | 0.35 | 0.0005 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0070 ± 0.0059 | 0.21 | 0.0008 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0161 ± 0.0105 | 0.49 | 0.0004 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0131 ± 0.0073 | 0.40 | 0.0032 |

**RE34/chebyshev/bump[0]/lam=5.08/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | +0.0044 ± 0.0105 | +0.13 | 4/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | -0.0047 ± 0.0088 | -0.14 | 3/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0016 ± 0.0023 | -0.05 | 5/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | -0.0091 ± 0.0078 | -0.28 | 5/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | -0.0060 ± 0.0101 | -0.18 | 7/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0030 ± 0.0089 | +0.09 | 7/10 |

**RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.01254**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0093 ± 0.0021 | 0.74 | 0.0114 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0096 ± 0.0048 | 0.77 | 0.0043 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0132 ± 0.0028 | 1.05 | 0.0128 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0078 ± 0.0026 | 0.62 | 0.0039 |

**RE41/chebyshev/bump[0]/lam=5.76/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | -0.0003 ± 0.0056 | -0.02 | 3/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | -0.0039 ± 0.0033 | -0.31 | 7/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0015 ± 0.0020 | +0.12 | 4/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | -0.0036 ± 0.0055 | -0.29 | 8/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | +0.0018 ± 0.0055 | +0.15 | 6/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0054 ± 0.0027 | +0.43 | 2/10 |

**RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0075 ± 0.0030 | 0.45 | 0.0045 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0055 ± 0.0009 | 0.33 | 0.0059 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0071 ± 0.0033 | 0.43 | 0.0033 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0028 ± 0.0007 | 0.17 | 0.0020 |

**RE37/chebyshev/bump[1,2,3,0]/lam=0.931/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | +0.0020 ± 0.0028 | +0.12 | 6/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | +0.0004 ± 0.0012 | +0.02 | 4/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0047 ± 0.0031 | +0.28 | 2/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | -0.0016 ± 0.0033 | -0.10 | 4/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | +0.0027 ± 0.0011 | +0.16 | 2/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0043 ± 0.0036 | +0.26 | 3/10 |

**RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0039 ± 0.0007 | 0.24 | 0.0036 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0034 ± 0.0006 | 0.20 | 0.0031 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0039 ± 0.0011 | 0.24 | 0.0026 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0050 ± 0.0022 | 0.30 | 0.0022 |

**RE37/chebyshev/bump[1,2,3]/lam=0.838/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | +0.0005 ± 0.0006 | +0.03 | 3/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | +0.0000 ± 0.0013 | +0.00 | 3/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0011 ± 0.0022 | -0.06 | 3/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | -0.0005 ± 0.0014 | -0.03 | 4/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | -0.0016 ± 0.0023 | -0.10 | 5/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0011 ± 0.0026 | -0.07 | 5/10 |

**RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0029 ± 0.0009 | 0.18 | 0.0020 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0062 ± 0.0014 | 0.38 | 0.0057 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0066 ± 0.0015 | 0.40 | 0.0056 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0073 ± 0.0019 | 0.44 | 0.0071 |

**RE37/chebyshev/bump[1,2]/lam=0.754/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | -0.0033 ± 0.0021 | -0.20 | 7/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | -0.0037 ± 0.0015 | -0.22 | 9/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0044 ± 0.0024 | -0.27 | 7/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | -0.0003 ± 0.0021 | -0.02 | 4/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | -0.0010 ± 0.0025 | -0.06 | 6/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0007 ± 0.0028 | -0.04 | 6/10 |

**RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0028 ± 0.0007 | 0.17 | 0.0022 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0016 ± 0.0003 | 0.10 | 0.0016 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0037 ± 0.0014 | 0.22 | 0.0017 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0012 ± 0.0003 | 0.07 | 0.0012 |

**RE37/chebyshev/bump[1]/lam=0.809/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | +0.0012 ± 0.0008 | +0.07 | 3/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | -0.0009 ± 0.0012 | -0.05 | 4/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0016 ± 0.0009 | +0.10 | 3/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | -0.0021 ± 0.0014 | -0.13 | 6/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | +0.0004 ± 0.0004 | +0.03 | 4/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0025 ± 0.0015 | +0.15 | 2/10 |

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
