# Audit report — /pscratch/sd/i/istewart/prefbo_runs/v2_E2_dim_NS0

Generated 2026-11-30 15:24 by `audit/audit.py` (audit seed 20261130). Logs: 420 runs, 6 task(s). Code dir: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521` (snapshot bdad7f6e3f9c). Wall time 29 s.

## Verdict: **WARN**

| check | status | FAIL | CANNOT AUDIT | WARN | not checkable |
| --- | --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | WARN | 0 | 0 | 10 | 7 |
| B. Simulated human (calibration, orientation, dependence, query quality) | WARN | 0 | 0 | 6 | 0 |
| C. Information access and budgets | WARN | 0 | 0 | 7 | 1 |
| D. Completeness, balance, mixtures | WARN | 0 | 0 | 1 | 0 |
| E. Model health | WARN | 0 | 0 | 9 | 3 |
| F. Determinism (reruns) | NA | 0 | 0 | 0 | 1 |
| G. Statistics (independent recomputation) | WARN | 0 | 0 | 1 | 1 |
| H. Metamorphic tests on the code | NA | 0 | 0 | 0 | 1 |

## A. Ground truth (U, regret, optimum, reference levels) — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: boundary optimum — 6/10 coordinates of x* on a bound; best cube corner has regret 6.8 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1826, centre 0.1818, BOPE floor 0.4839)
  - bope (0.4888, n = 10): centre, best of 52 random, best corner
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0870, centre 0.1214, BOPE floor 0.1616)
  - bope (0.1873, n = 10): centre, best of 52 random, best corner
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: boundary optimum — 16/20 coordinates of x* on a bound; best cube corner has regret 5.9 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1587, centre 0.2224, BOPE floor 0.5245)
  - bope (0.5245, n = 10): centre, best of 72 random, best corner
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: boundary optimum — 11/20 coordinates of x* on a bound; best cube corner has regret 5.7 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0932, centre 0.1338, BOPE floor 0.1740)
  - bope (0.1882, n = 10): centre, best of 72 random, best corner
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: boundary optimum — 46/50 coordinates of x* on a bound; best cube corner has regret 5.1 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: 7 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1378, centre 0.2504, BOPE floor 0.5525)
  - bope (0.5533, n = 10): centre, best of 132 random, best corner; ours_v2_beta1 (0.1579, n = 10): best corner; ours_v2_beta1_exacth (0.1536, n = 10): best corner; pbo_eubo (0.1906, n = 10): best corner; pbo_v2_beta1 (0.1991, n = 10): best of 120 random, best corner; sim_design_composite_v2_beta1 (0.1780, n = 10): best corner; sim_design_composite_v2_beta1_exacth (0.1614, n = 10): best corner
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: 2 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0969, centre 0.1387, BOPE floor 0.1789)
  - bope (0.2174, n = 10): centre, best of 132 random, best corner; pbo_eubo (0.0967, n = 10): best of 120 random
- **NA** the lift matrix is not in the logs (field to add: `lift_matrix`)
- **NA** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **INFO** recomputed: U at 5040 recommendations (max |diff| 2.2e-16), 5040 regrets (max 2.2e-16), 12035 simulation outputs (max 1.6e-15), 0 oracle values (max 0.0e+00)
- PASS × 74 (e.g. RE33: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00))

**Reference levels per task (regret in U units and in noise scales s; all from the audit's own optimum)**

| task | s | sd(U)/s | BT error, random pairs | x* coords on bound | BOPE floor | best corner | centre |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | 0.02696 | 3.6 | 10.5 % | 6/10 | 0.4839 (17.9 s) (set-valued argmax; group-constant representative) | 0.1826 (6.8 s) | 0.1818 (7 s) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | 0.01644 | 6.1 | 6.4 % | 2/10 | 0.1616 (9.8 s) (set-valued argmax; group-constant representative) | 0.0870 (5.3 s) | 0.1214 (7 s) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | 0.02696 | 3.6 | 10.3 % | 16/20 | 0.5245 (19.5 s) (set-valued argmax; group-constant representative) | 0.1587 (5.9 s) (upper bound) | 0.2224 (8 s) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | 0.01644 | 5.5 | 7.1 % | 11/20 | 0.1740 (10.6 s) (set-valued argmax; group-constant representative) | 0.0932 (5.7 s) (upper bound) | 0.1338 (8 s) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | 0.02696 | 3.7 | 10.4 % | 46/50 | 0.5525 (20.5 s) (set-valued argmax; group-constant representative) | 0.1378 (5.1 s) (upper bound) | 0.2504 (9 s) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | 0.01644 | 5.0 | 7.7 % | 22/50 | 0.1789 (10.9 s) (set-valued argmax; group-constant representative) | 0.0969 (5.9 s) (upper bound) | 0.1387 (8 s) |

**Methods against the reference levels (design count N = N_S + 2 N_D; 'seeds below' = seeds whose final regret is below the level)**

| task | method | seeds | mean final regret | N | E[best of N random] | seeds below best corner | seeds below BOPE floor | levels NOT beaten in mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | 10 | 0.4888 | 52 | 0.1390 | 0/10 | 0/10 | centre, best of 52 random, best corner |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | 10 | 0.0552 | 137 | 0.1182 | 10/10 | 10/10 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1_exacth | 10 | 0.0520 | 111 | 0.1224 | 10/10 | 10/10 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | pbo_eubo | 10 | 0.0659 | 120 | 0.1208 | 10/10 | 10/10 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | pbo_v2_beta1 | 10 | 0.0674 | 120 | 0.1208 | 10/10 | 10/10 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0.0657 | 144 | 0.1173 | 10/10 | 10/10 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | 10 | 0.0627 | 120 | 0.1208 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | 10 | 0.1873 | 52 | 0.0640 | 0/10 | 3/10 | centre, best of 52 random, best corner |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | 10 | 0.0199 | 137 | 0.0491 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1_exacth | 10 | 0.0199 | 109 | 0.0522 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | pbo_eubo | 10 | 0.0395 | 120 | 0.0509 | 9/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | pbo_v2_beta1 | 10 | 0.0231 | 120 | 0.0509 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0.0168 | 148 | 0.0481 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | 10 | 0.0301 | 120 | 0.0509 | 10/10 | 10/10 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | 10 | 0.5245 | 72 | 0.1688 | 0/10 | 0/10 | centre, best of 72 random, best corner |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | 10 | 0.1084 | 153 | 0.1561 | 8/10 | 10/10 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1_exacth | 10 | 0.0778 | 106 | 0.1619 | 10/10 | 10/10 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | pbo_eubo | 10 | 0.1444 | 120 | 0.1599 | 7/10 | 10/10 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | pbo_v2_beta1 | 10 | 0.1326 | 120 | 0.1599 | 10/10 | 10/10 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0.1093 | 163 | 0.1551 | 8/10 | 10/10 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | 10 | 0.0982 | 120 | 0.1599 | 9/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | 10 | 0.1882 | 72 | 0.0853 | 0/10 | 2/10 | centre, best of 72 random, best corner |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | 10 | 0.0373 | 146 | 0.0766 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1_exacth | 10 | 0.0338 | 105 | 0.0804 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | pbo_eubo | 10 | 0.0623 | 120 | 0.0788 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | pbo_v2_beta1 | 10 | 0.0556 | 120 | 0.0788 | 9/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0.0462 | 164 | 0.0753 | 9/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | 10 | 0.0519 | 120 | 0.0788 | 10/10 | 10/10 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | bope | 10 | 0.5533 | 132 | 0.1921 | 0/10 | 1/10 | centre, best of 132 random, best corner |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | 10 | 0.1579 | 208 | 0.1864 | 3/10 | 10/10 | best corner |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1_exacth | 10 | 0.1536 | 105 | 0.1952 | 2/10 | 10/10 | best corner |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | pbo_eubo | 10 | 0.1906 | 120 | 0.1934 | 0/10 | 10/10 | best corner |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | pbo_v2_beta1 | 10 | 0.1991 | 120 | 0.1934 | 0/10 | 10/10 | best of 120 random, best corner |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0.1780 | 222 | 0.1857 | 2/10 | 10/10 | best corner |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | 10 | 0.1614 | 120 | 0.1934 | 3/10 | 10/10 | best corner |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | bope | 10 | 0.2174 | 132 | 0.0926 | 0/10 | 1/10 | centre, best of 132 random, best corner |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | 10 | 0.0763 | 201 | 0.0892 | 7/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1_exacth | 10 | 0.0726 | 100 | 0.0950 | 9/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | pbo_eubo | 10 | 0.0967 | 120 | 0.0934 | 6/10 | 10/10 | best of 120 random |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | pbo_v2_beta1 | 10 | 0.0894 | 120 | 0.0934 | 7/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0.0836 | 222 | 0.0885 | 7/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | 10 | 0.0853 | 120 | 0.0934 | 8/10 | 10/10 | – |

## B. Simulated human (calibration, orientation, dependence, query quality) — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 77 % (median |gap| 15.9 s); ours_v2_beta1 [O] 79 % (median |gap| 8.0 s); ours_v2_beta1_exacth [O] 86 % (median |gap| 7.9 s)
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 85 % (median |gap| 15.8 s); ours_v2_beta1 [O] 74 % (median |gap| 6.4 s); ours_v2_beta1_exacth [O] 91 % (median |gap| 8.1 s)
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 79 % (median |gap| 14.9 s); ours_v2_beta1 [O] 69 % (median |gap| 5.2 s); ours_v2_beta1_exacth [O] 85 % (median |gap| 6.5 s)
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 81 % (median |gap| 15.0 s); ours_v2_beta1 [O] 82 % (median |gap| 5.9 s); ours_v2_beta1_exacth [O] 84 % (median |gap| 6.2 s)
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 78 % (median |gap| 12.7 s); ours_v2_beta1 [O] 55 % (median |gap| 3.3 s); ours_v2_beta1_exacth [O] 71 % (median |gap| 4.0 s)
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 73 % (median |gap| 13.2 s); ours_v2_beta1 [O] 71 % (median |gap| 4.3 s); ours_v2_beta1_exacth [O] 64 % (median |gap| 3.6 s)
- PASS × 56 (e.g. RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: bope [O] n = 600: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -0.55, agreement 0.955 vs expected 0.952, scale multiplier 1.10))
- **PASS** all O-comparisons pooled (n = 4439, 600 independent human draws (seed × comparison index) shared across runs): cluster-robust z = -0.33, p = 0.739 (naive z assuming independent runs: -0.45)
- **PASS** all D-comparisons pooled (n = 20761, 600 independent human draws (seed × comparison index) shared across runs): cluster-robust z = -1.03, p = 0.302 (naive z assuming independent runs: -3.87)

**Simulated human: calibration, orientation, dependence (per task, method, query type)**

| task | method | type | n | observed P(first) | expected | z | agreement with true order (obs / exp) | fitted 1/s multiplier | dependence on a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | O | 600 | 0.517 | 0.521 | -0.55 (MC) | 0.955 / 0.952 | 1.10 (p=0.48) | weight of a: -0.02 (should be 0; LR p = 0.65; logL(g) − logL(g + a) = +400.6) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | D | 566 | 0.505 | 0.510 | -0.38 (z) | 0.852 / 0.849 | 0.97 (p=0.75) | weight of a: 0.94 (should be 1; LR p = 0.16; logL(U) − logL(g∘h only) = +461.8) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | O | 34 | 0.647 | 0.581 | +2.09 (MC) | 0.941 / 0.954 | 0.72 (p=0.5) | weight of a: -0.20 (should be 0; LR p = 0.37; logL(g) − logL(g + a) = +42.7) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1_exacth | D | 556 | 0.511 | 0.523 | -0.89 (z) | 0.858 / 0.841 | 1.11 (p=0.29) | weight of a: 0.99 (should be 1; LR p = 0.85; logL(U) − logL(g∘h only) = +421.3) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1_exacth | O | 44 | 0.386 | 0.384 | +0.12 (MC) | 0.909 / 0.966 | 0.73 (p=0.45) | weight of a: -0.12 (should be 0; LR p = 0.48; logL(g) − logL(g + a) = +30.4) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | pbo_eubo | D | 600 | 0.468 | 0.488 | -1.43 (z) | 0.853 / 0.835 | 1.02 (p=0.84) | weight of a: 1.10 (should be 1; LR p = 0.3; logL(U) − logL(g∘h only) = +164.0) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | pbo_v2_beta1 | D | 600 | 0.530 | 0.532 | -0.12 (z) | 0.848 / 0.839 | 1.10 (p=0.31) | weight of a: 1.04 (should be 1; LR p = 0.42; logL(U) − logL(g∘h only) = +432.8) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 600 | 0.508 | 0.504 | +0.34 (z) | 0.862 / 0.848 | 1.15 (p=0.12) | weight of a: 1.03 (should be 1; LR p = 0.55; logL(U) − logL(g∘h only) = +480.5) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | D | 600 | 0.517 | 0.520 | -0.26 (z) | 0.820 / 0.844 | 0.90 (p=0.22) | weight of a: 1.04 (should be 1; LR p = 0.26; logL(U) − logL(g∘h only) = +573.4) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | O | 600 | 0.497 | 0.494 | +0.44 (MC) | 0.967 / 0.964 | 1.27 (p=0.21) | weight of a: 0.01 (should be 0; LR p = 0.79; logL(g) − logL(g + a) = +178.8) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | D | 539 | 0.542 | 0.544 | -0.17 (z) | 0.852 / 0.833 | 1.04 (p=0.72) | weight of a: 0.94 (should be 1; LR p = 0.38; logL(U) − logL(g∘h only) = +161.5) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | O | 61 | 0.607 | 0.627 | -0.73 (MC) | 0.934 / 0.932 | 1.76 (p=0.22) | weight of a: 0.04 (should be 0; LR p = 0.71; logL(g) − logL(g + a) = +25.9) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1_exacth | D | 547 | 0.525 | 0.536 | -0.78 (z) | 0.854 / 0.830 | 1.14 (p=0.21) | weight of a: 1.06 (should be 1; LR p = 0.39; logL(U) − logL(g∘h only) = +191.7) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1_exacth | O | 53 | 0.547 | 0.558 | -0.61 (MC) | 0.981 / 0.975 | 1.05 (p=0.93) | weight of a: -0.17 (should be 0; LR p = 0.14; logL(g) − logL(g + a) = +26.8) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | pbo_eubo | D | 600 | 0.497 | 0.500 | -0.27 (z) | 0.887 / 0.860 | 1.18 (p=0.13) | weight of a: 1.24 (should be 1; LR p = 0.032; logL(U) − logL(g∘h only) = +126.6) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | pbo_v2_beta1 | D | 600 | 0.523 | 0.531 | -0.62 (z) | 0.847 / 0.858 | 0.97 (p=0.79) | weight of a: 1.00 (should be 1; LR p = 0.97; logL(U) − logL(g∘h only) = +213.0) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 600 | 0.523 | 0.526 | -0.21 (z) | 0.855 / 0.837 | 1.22 (p=0.061) | weight of a: 1.02 (should be 1; LR p = 0.76; logL(U) − logL(g∘h only) = +242.1) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | D | 600 | 0.505 | 0.516 | -0.79 (z) | 0.832 / 0.838 | 0.88 (p=0.18) | weight of a: 1.04 (should be 1; LR p = 0.56; logL(U) − logL(g∘h only) = +252.8) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | O | 600 | 0.487 | 0.493 | -0.81 (MC) | 0.958 / 0.953 | 1.27 (p=0.13) | weight of a: -0.05 (should be 0; LR p = 0.25; logL(g) − logL(g + a) = +417.9) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | D | 551 | 0.495 | 0.497 | -0.10 (z) | 0.831 / 0.849 | 0.98 (p=0.8) | weight of a: 1.05 (should be 1; LR p = 0.35; logL(U) − logL(g∘h only) = +444.0) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | O | 49 | 0.327 | 0.395 | -1.99 (MC) | 0.857 / 0.916 | 0.85 (p=0.62) | weight of a: 0.06 (should be 0; LR p = 0.51; logL(g) − logL(g + a) = +129.0) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1_exacth | D | 529 | 0.491 | 0.512 | -1.51 (z) | 0.843 / 0.852 | 0.94 (p=0.56) | weight of a: 0.88 (should be 1; LR p = 0.02; logL(U) − logL(g∘h only) = +358.0) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1_exacth | O | 71 | 0.535 | 0.536 | -0.02 (MC) | 0.972 / 0.962 | 1.54 (p=0.38) | weight of a: -0.14 (should be 0; LR p = 0.63; logL(g) − logL(g + a) = +156.0) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | pbo_eubo | D | 600 | 0.470 | 0.494 | -1.70 (z) | 0.830 / 0.822 | 1.11 (p=0.27) | weight of a: 1.17 (should be 1; LR p = 0.071; logL(U) − logL(g∘h only) = +197.9) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | pbo_v2_beta1 | D | 600 | 0.545 | 0.563 | -1.37 (z) | 0.842 / 0.847 | 0.97 (p=0.76) | weight of a: 0.89 (should be 1; LR p = 0.039; logL(U) − logL(g∘h only) = +359.8) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 600 | 0.542 | 0.554 | -0.91 (z) | 0.853 / 0.842 | 1.00 (p=0.98) | weight of a: 0.94 (should be 1; LR p = 0.16; logL(U) − logL(g∘h only) = +443.5) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | D | 600 | 0.503 | 0.519 | -1.17 (z) | 0.840 / 0.844 | 1.04 (p=0.7) | weight of a: 0.95 (should be 1; LR p = 0.22; logL(U) − logL(g∘h only) = +414.3) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | O | 600 | 0.507 | 0.504 | +0.34 (MC) | 0.953 / 0.949 | 1.44 (p=0.051) | weight of a: -0.02 (should be 0; LR p = 0.75; logL(g) − logL(g + a) = +222.8) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | D | 502 | 0.488 | 0.513 | -1.70 (z) | 0.849 / 0.844 | 1.01 (p=0.95) | weight of a: 0.98 (should be 1; LR p = 0.81; logL(U) − logL(g∘h only) = +158.1) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | O | 98 | 0.663 | 0.647 | +0.93 (MC) | 0.980 / 0.962 | 2.11 (p=0.074) | weight of a: -0.03 (should be 0; LR p = 0.76; logL(g) − logL(g + a) = +59.7) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1_exacth | D | 525 | 0.482 | 0.488 | -0.44 (z) | 0.846 / 0.844 | 1.05 (p=0.61) | weight of a: 0.95 (should be 1; LR p = 0.48; logL(U) − logL(g∘h only) = +181.2) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1_exacth | O | 75 | 0.493 | 0.533 | -1.92 (MC) | 0.960 / 0.959 | 1.06 (p=0.87) | weight of a: 0.09 (should be 0; LR p = 0.54; logL(g) − logL(g + a) = +19.4) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | pbo_eubo | D | 600 | 0.468 | 0.497 | -2.13 (z) | 0.857 / 0.842 | 1.09 (p=0.38) | weight of a: 1.03 (should be 1; LR p = 0.73; logL(U) − logL(g∘h only) = +102.7) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | pbo_v2_beta1 | D | 600 | 0.520 | 0.528 | -0.65 (z) | 0.873 / 0.859 | 1.14 (p=0.18) | weight of a: 1.04 (should be 1; LR p = 0.56; logL(U) − logL(g∘h only) = +274.0) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 600 | 0.555 | 0.536 | +1.40 (z) | 0.845 / 0.844 | 1.03 (p=0.73) | weight of a: 1.07 (should be 1; LR p = 0.2; logL(U) − logL(g∘h only) = +273.3) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | D | 600 | 0.535 | 0.546 | -0.84 (z) | 0.850 / 0.846 | 1.14 (p=0.18) | weight of a: 1.09 (should be 1; LR p = 0.13; logL(U) − logL(g∘h only) = +289.9) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | bope | O | 600 | 0.512 | 0.501 | +1.42 (MC) | 0.965 / 0.952 | 1.35 (p=0.06) | weight of a: -0.03 (should be 0; LR p = 0.48; logL(g) − logL(g + a) = +536.9) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | D | 529 | 0.561 | 0.571 | -0.64 (z) | 0.826 / 0.827 | 0.96 (p=0.71) | weight of a: 0.99 (should be 1; LR p = 0.86; logL(U) − logL(g∘h only) = +337.5) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | O | 71 | 0.380 | 0.411 | -0.93 (MC) | 0.873 / 0.894 | 0.84 (p=0.43) | weight of a: 0.10 (should be 0; LR p = 0.12; logL(g) − logL(g + a) = +134.2) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1_exacth | D | 527 | 0.526 | 0.536 | -0.73 (z) | 0.848 / 0.846 | 0.93 (p=0.46) | weight of a: 1.03 (should be 1; LR p = 0.69; logL(U) − logL(g∘h only) = +368.7) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1_exacth | O | 73 | 0.507 | 0.464 | +1.59 (MC) | 0.918 / 0.927 | 0.94 (p=0.8) | weight of a: 0.18 (should be 0; LR p = 0.055; logL(g) − logL(g + a) = +67.5) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | pbo_eubo | D | 600 | 0.482 | 0.498 | -0.99 (z) | 0.772 / 0.745 | 1.19 (p=0.092) | weight of a: 1.16 (should be 1; LR p = 0.15; logL(U) − logL(g∘h only) = +128.2) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | pbo_v2_beta1 | D | 600 | 0.562 | 0.562 | -0.05 (z) | 0.828 / 0.834 | 0.92 (p=0.38) | weight of a: 1.00 (should be 1; LR p = 0.99; logL(U) − logL(g∘h only) = +304.9) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 600 | 0.493 | 0.519 | -1.81 (z) | 0.805 / 0.821 | 0.92 (p=0.37) | weight of a: 1.03 (should be 1; LR p = 0.63; logL(U) − logL(g∘h only) = +382.7) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | D | 600 | 0.550 | 0.548 | +0.15 (z) | 0.845 / 0.823 | 1.07 (p=0.49) | weight of a: 1.01 (should be 1; LR p = 0.83; logL(U) − logL(g∘h only) = +361.4) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | bope | O | 600 | 0.480 | 0.499 | -2.12 (z) | 0.933 / 0.931 | 0.98 (p=0.88) | weight of a: 0.05 (should be 0; LR p = 0.12; logL(g) − logL(g + a) = +471.8) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | D | 489 | 0.538 | 0.531 | +0.46 (z) | 0.853 / 0.848 | 0.96 (p=0.72) | weight of a: 0.99 (should be 1; LR p = 0.9; logL(U) − logL(g∘h only) = +214.2) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | O | 111 | 0.550 | 0.530 | +0.93 (MC) | 0.964 / 0.933 | 1.46 (p=0.14) | weight of a: -0.00 (should be 0; LR p = 0.94; logL(g) − logL(g + a) = +67.8) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1_exacth | D | 501 | 0.513 | 0.529 | -1.04 (z) | 0.828 / 0.828 | 0.96 (p=0.71) | weight of a: 0.94 (should be 1; LR p = 0.45; logL(U) − logL(g∘h only) = +192.2) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1_exacth | O | 99 | 0.545 | 0.516 | +1.19 (MC) | 0.939 / 0.916 | 1.37 (p=0.2) | weight of a: 0.03 (should be 0; LR p = 0.52; logL(g) − logL(g + a) = +86.6) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | pbo_eubo | D | 600 | 0.492 | 0.506 | -0.89 (z) | 0.772 / 0.750 | 1.11 (p=0.28) | weight of a: 1.13 (should be 1; LR p = 0.2; logL(U) − logL(g∘h only) = +118.9) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | pbo_v2_beta1 | D | 600 | 0.585 | 0.578 | +0.56 (z) | 0.842 / 0.845 | 1.09 (p=0.38) | weight of a: 0.93 (should be 1; LR p = 0.32; logL(U) − logL(g∘h only) = +244.4) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 600 | 0.518 | 0.537 | -1.45 (z) | 0.832 / 0.848 | 1.08 (p=0.47) | weight of a: 1.16 (should be 1; LR p = 0.059; logL(U) − logL(g∘h only) = +299.5) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | D | 600 | 0.572 | 0.570 | +0.13 (z) | 0.877 / 0.856 | 1.21 (p=0.06) | weight of a: 1.15 (should be 1; LR p = 0.059; logL(U) − logL(g∘h only) = +320.1) |

**Query quality**

| task | method | type | n | foregone (|gap| > 3 s) | median |gap| / s | near-duplicate | repeated pair | comparison designs on a cube vertex |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | O | 600 | 77 % | 15.9 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | D | 566 | 40 % | 2.3 | 0.0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | O | 34 | 79 % | 8.0 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1_exacth | D | 556 | 37 % | 2.1 | 0.0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1_exacth | O | 44 | 86 % | 7.9 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | pbo_eubo | D | 600 | 38 % | 2.1 | 0.0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | pbo_v2_beta1 | D | 600 | 38 % | 2.1 | 0.0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 600 | 39 % | 2.2 | 0.0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | D | 600 | 39 % | 2.2 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | O | 600 | 85 % | 15.8 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | D | 539 | 37 % | 1.9 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | O | 61 | 74 % | 6.4 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1_exacth | D | 547 | 36 % | 2.0 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1_exacth | O | 53 | 91 % | 8.1 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | pbo_eubo | D | 600 | 48 % | 2.8 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | pbo_v2_beta1 | D | 600 | 44 % | 2.5 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 600 | 41 % | 2.2 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | D | 600 | 40 % | 2.1 | 0.0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | O | 600 | 79 % | 14.9 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | D | 551 | 40 % | 2.1 | 0.0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | O | 49 | 69 % | 5.2 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1_exacth | D | 529 | 46 % | 2.6 | 0.0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1_exacth | O | 71 | 85 % | 6.5 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | pbo_eubo | D | 600 | 34 % | 1.8 | 0.0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | pbo_v2_beta1 | D | 600 | 40 % | 2.2 | 0.0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 600 | 40 % | 2.2 | 0.0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | D | 600 | 38 % | 2.1 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | O | 600 | 81 % | 15.0 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | D | 502 | 39 % | 2.2 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | O | 98 | 82 % | 5.9 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1_exacth | D | 525 | 41 % | 2.3 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1_exacth | O | 75 | 84 % | 6.2 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | pbo_eubo | D | 600 | 41 % | 2.1 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | pbo_v2_beta1 | D | 600 | 44 % | 2.4 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 600 | 42 % | 2.2 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | D | 600 | 41 % | 2.2 | 0.0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | bope | O | 600 | 78 % | 12.7 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | D | 529 | 39 % | 2.0 | 0.0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | O | 71 | 55 % | 3.3 | 0.0 % | 4 % | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1_exacth | D | 527 | 44 % | 2.4 | 0.0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1_exacth | O | 73 | 71 % | 4.0 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | pbo_eubo | D | 600 | 18 % | 1.0 | 0.0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | pbo_v2_beta1 | D | 600 | 41 % | 2.1 | 0.0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 600 | 37 % | 1.9 | 0.0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | D | 600 | 37 % | 2.0 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | bope | O | 600 | 73 % | 13.2 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | D | 489 | 43 % | 2.2 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | O | 111 | 71 % | 4.3 | 0.0 % | 1 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1_exacth | D | 501 | 40 % | 1.8 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1_exacth | O | 99 | 64 % | 3.6 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | pbo_eubo | D | 600 | 17 % | 1.0 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | pbo_v2_beta1 | D | 600 | 43 % | 2.3 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 600 | 44 % | 2.3 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | D | 600 | 45 % | 2.5 | 0.0 % | 0 % | 0 % |

**Binned reliability, all O-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 1611 | 0.001 | 0.000 | -1.24 |
| [0.02, 0.10) | 203 | 0.052 | 0.044 | -0.51 |
| [0.10, 0.30) | 231 | 0.186 | 0.152 | -1.36 |
| [0.30, 0.50) | 136 | 0.390 | 0.382 | -0.19 |
| [0.50, 0.70) | 177 | 0.611 | 0.593 | -0.48 |
| [0.70, 0.90) | 212 | 0.811 | 0.840 | +1.08 |
| [0.90, 0.98) | 200 | 0.947 | 0.955 | +0.52 |
| [0.98, 1.00) | 1669 | 0.999 | 1.000 | +1.31 |

**Binned reliability, all D-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 2855 | 0.004 | 0.004 | +0.08 |
| [0.02, 0.10) | 1621 | 0.056 | 0.041 | -2.56 |
| [0.10, 0.30) | 2716 | 0.196 | 0.183 | -1.72 |
| [0.30, 0.50) | 2554 | 0.401 | 0.367 | -3.57 |
| [0.50, 0.70) | 2723 | 0.600 | 0.598 | -0.15 |
| [0.70, 0.90) | 2743 | 0.804 | 0.790 | -1.82 |
| [0.90, 0.98) | 1759 | 0.945 | 0.943 | -0.40 |
| [0.98, 1.00) | 3790 | 0.997 | 0.998 | +1.78 |

## C. Information access and budgets — WARN

- **WARN** exact_h runs present ({'ours_v2_beta1_exacth': 60, 'sim_design_composite_v2_beta1_exacth': 60}): these read the TRUE h(x) at any design without a simulation being counted (N_S = 0 in the log). They are diagnostics with unlimited simulator access, not methods at the protocol's budget; never rank them with the others
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'bope': '52.0', 'ours_v2_beta1': '24.1', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '24.4', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'bope': '52.0', 'ours_v2_beta1': '29.3', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '27.6', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'bope': '72.0', 'ours_v2_beta1': '42.7', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '43.1', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'bope': '72.0', 'ours_v2_beta1': '45.7', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '44.3', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'bope': '132.0', 'ours_v2_beta1': '102.3', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '102.2', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'bope': '132.0', 'ours_v2_beta1': '103.4', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '102.4', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **NA** λ-invariance of methods without design comparisons: no such method was run independently at two values of λ in this directory
- **PASS** per-run information access, counts and budgets: 0 violation(s) in 420 runs
- **PASS** initial designs identical across methods (and λ) for the same problem/dimension/seed: 60/60 (problem, seed) cells consistent

**Query counts per task and method (mean [min–max] over seeds)**

| task | method | runs | N_S | N_O | N_D |
| --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | 10 | 52.0 [52–52] | 60.0 [60–60] | 0.0 [0–0] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | 10 | 24.1 [23–25] | 3.4 [0–7] | 56.6 [53–60] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 4.4 [2–6] | 55.6 [54–58] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | pbo_eubo | 10 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 24.4 [22–27] | 0.0 [0–0] | 60.0 [60–60] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | 10 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | 10 | 52.0 [52–52] | 60.0 [60–60] | 0.0 [0–0] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | 10 | 29.3 [25–31] | 6.1 [3–9] | 53.9 [51–57] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 5.3 [2–8] | 54.7 [52–58] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | pbo_eubo | 10 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 27.6 [23–34] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | 10 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | 10 | 72.0 [72–72] | 60.0 [60–60] | 0.0 [0–0] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | 10 | 42.7 [42–44] | 4.9 [3–7] | 55.1 [53–57] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 7.1 [3–21] | 52.9 [39–57] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | pbo_eubo | 10 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 43.1 [42–46] | 0.0 [0–0] | 60.0 [60–60] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | 10 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | 10 | 72.0 [72–72] | 60.0 [60–60] | 0.0 [0–0] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | 10 | 45.7 [43–53] | 9.8 [4–17] | 50.2 [43–56] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 7.5 [4–13] | 52.5 [47–56] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | pbo_eubo | 10 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 44.3 [42–49] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | 10 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | bope | 10 | 132.0 [132–132] | 60.0 [60–60] | 0.0 [0–0] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | 10 | 102.3 [102–103] | 7.1 [3–13] | 52.9 [47–57] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 7.3 [2–21] | 52.7 [39–58] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | pbo_eubo | 10 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 102.2 [102–103] | 0.0 [0–0] | 60.0 [60–60] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | 10 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | bope | 10 | 132.0 [132–132] | 60.0 [60–60] | 0.0 [0–0] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | 10 | 103.4 [102–107] | 11.1 [3–18] | 48.9 [42–57] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 9.9 [1–21] | 50.1 [39–59] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | pbo_eubo | 10 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 102.4 [102–104] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | 10 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |

## D. Completeness, balance, mixtures — WARN

- **WARN** mixed engines in one directory: {'pilot': ['bope', 'pbo_eubo'], 'v2': ['ours_v2_beta1', 'ours_v2_beta1_exacth', 'pbo_v2_beta1', 'sim_design_composite_v2_beta1', 'sim_design_composite_v2_beta1_exacth']}
- **PASS** 420/420 logs have the full checkpoint sequence
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: 7 methods, identical seed set (10 seeds) for all
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: 7 methods, identical seed set (10 seeds) for all
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: 7 methods, identical seed set (10 seeds) for all
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: 7 methods, identical seed set (10 seeds) for all
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: 7 methods, identical seed set (10 seeds) for all
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: 7 methods, identical seed set (10 seeds) for all
- **PASS** all 420 runs of the task list (lines for this directory) have a log
- **PASS** library versions: 1 distinct set(s)
- **PASS** one thread count (1) for all runs
- **PASS** one code version for all logs: 584c521550c7dbea (written over 30 min)

**Seeds present per task and method**

| task | method | n | seeds | missing vs union |
| --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |

## E. Model health — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: amplitude shrinkage at the final checkpoint for 6 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.48; ours_v2_beta1: slope_U = 0.38, slope_gh = 0.28, slope_a = 0.35; ours_v2_beta1_exacth: slope_gh = 0.41, slope_a = 0.48; pbo_v2_beta1: slope_U = 0.45; sim_design_composite_v2_beta1: slope_gh = 0.36, slope_a = 0.46; sim_design_composite_v2_beta1_exacth: slope_U = 0.40, slope_gh = 0.27, slope_a = 0.37
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: amplitude shrinkage at the final checkpoint for 6 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.38; ours_v2_beta1: slope_U = 0.27, slope_gh = 0.39, slope_a = 0.20; ours_v2_beta1_exacth: slope_U = 0.33, slope_gh = 0.33, slope_a = 0.30; pbo_v2_beta1: slope_U = 0.26; sim_design_composite_v2_beta1: slope_U = 0.39, slope_gh = 0.37, slope_a = 0.36; sim_design_composite_v2_beta1_exacth: slope_U = 0.41, slope_gh = 0.36, slope_a = 0.39
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: amplitude shrinkage at the final checkpoint for 6 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.46; ours_v2_beta1: slope_U = 0.38, slope_gh = 0.36, slope_a = 0.36; ours_v2_beta1_exacth: slope_U = 0.33, slope_gh = 0.41, slope_a = 0.30; pbo_v2_beta1: slope_U = 0.27; sim_design_composite_v2_beta1: slope_U = 0.33, slope_gh = 0.25, slope_a = 0.30; sim_design_composite_v2_beta1_exacth: slope_U = 0.40, slope_gh = 0.37, slope_a = 0.37
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: amplitude shrinkage at the final checkpoint for 6 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.40; ours_v2_beta1: slope_U = 0.19, slope_gh = 0.47, slope_a = 0.11; ours_v2_beta1_exacth: slope_U = 0.22, slope_gh = 0.46, slope_a = 0.15; pbo_v2_beta1: slope_U = 0.20; sim_design_composite_v2_beta1: slope_U = 0.21, slope_gh = 0.43, slope_a = 0.14; sim_design_composite_v2_beta1_exacth: slope_U = 0.23, slope_gh = 0.42, slope_a = 0.18
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: amplitude shrinkage at the final checkpoint for 6 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.49; ours_v2_beta1: slope_U = 0.22, slope_gh = 0.37, slope_a = 0.23; ours_v2_beta1_exacth: slope_U = 0.24, slope_gh = 0.46, slope_a = 0.24; pbo_v2_beta1: slope_U = 0.18; sim_design_composite_v2_beta1: slope_U = 0.20, slope_gh = 0.06, slope_a = 0.20; sim_design_composite_v2_beta1_exacth: slope_U = 0.19, slope_gh = 0.33, slope_a = 0.18
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60: amplitude shrinkage at the final checkpoint for 5 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.16, slope_a = 0.12; ours_v2_beta1_exacth: slope_U = 0.15, slope_gh = 0.41, slope_a = 0.12; pbo_v2_beta1: slope_U = 0.16; sim_design_composite_v2_beta1: slope_U = 0.18, slope_gh = 0.32, slope_a = 0.16; sim_design_composite_v2_beta1_exacth: slope_U = 0.17, slope_gh = 0.23, slope_a = 0.16
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: bope — final recommendation is an exact cube vertex in 8/10 runs (true optimum is not a vertex: 6/10 coordinates on a bound); its regret is then the regret of a corner (best corner: 0.1826), not evidence of learning
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60: bope — final recommendation is an exact cube vertex in 10/10 runs (true optimum is not a vertex: 16/20 coordinates on a bound); its regret is then the regret of a corner (best corner: 0.1587), not evidence of learning
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 1/10 seeds and identical recommendations at every checkpoint in 1/10 — the two settings do not differ in effect
- **NA** hyperparameter bounds/priors are not logged: pile-up at the directory-wide extreme is used as a proxy for 'at bound'
- **NA** identical-queries-across-λ: only one λ per method in this directory
- **NA** fields absent from the logs that would make model-health checks direct: `hyperparameters` (kernel hyperparameters after every fit, with their bounds/priors); `fit_log` (per-fit convergence flag, iterations, gradient norm); `env` (OMP/MKL thread env, hostname, device)
- **INFO** identical-trajectory test across methods done for every method pair with common seeds
- **PASS** non-finite values: 0 log(s) affected

**Fit status (as logged)**

| method | runs | non-converged fits / run | per human comparison | fit exceptions | other events |
| --- | --- | --- | --- | --- | --- |
| bope | 60 | 0.0 | 0.00 | 0 | – |
| ours_v2_beta1 | 60 | 0.0 | 0.00 | 0 | – |
| ours_v2_beta1_exacth | 60 | 0.0 | 0.00 | 0 | – |
| pbo_eubo | 60 | 1.9 | 0.03 | 0 | – |
| pbo_v2_beta1 | 60 | 0.0 | 0.00 | 0 | – |
| sim_design_composite_v2_beta1 | 60 | 0.0 | 0.00 | 0 | – |
| sim_design_composite_v2_beta1_exacth | 60 | 0.0 | 0.00 | 0 | – |

**Logged hyperparameters (checkpoint diagnostics); pile-up = share within 1 % of the directory-wide min / max**

| hyperparameter | method | n values | min | median | max | at min | at max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ls_a | ours_v2_beta1 | 19200 | 0.051 | 1.649 | 3.781 | 0 % | 0 % |
| ls_a | ours_v2_beta1_exacth | 19200 | 0.089 | 1.624 | 4.739 | 0 % | 0 % |
| ls_a | pbo_v2_beta1 | 19200 | 0.147 | 1.915 | 3.488 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_beta1 | 19200 | 0.163 | 1.823 | 4.331 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_beta1_exacth | 19200 | 0.057 | 1.817 | 3.967 | 0 % | 0 % |
| rho | ours_v2_beta1 | 720 | 0.190 | 1.198 | 3.375 | 0 % | 0 % |
| rho | ours_v2_beta1_exacth | 720 | 0.243 | 1.150 | 6.063 | 0 % | 0 % |
| rho | sim_design_composite_v2_beta1 | 720 | 0.269 | 1.340 | 4.978 | 0 % | 0 % |
| rho | sim_design_composite_v2_beta1_exacth | 720 | 0.151 | 1.358 | 4.690 | 0 % | 0 % |
| s2 | ours_v2_beta1 | 720 | 1.963 | 6.817 | 45.918 | 0 % | 0 % |
| s2 | ours_v2_beta1_exacth | 720 | 1.678 | 7.176 | 49.520 | 0 % | 0 % |
| s2 | pbo_v2_beta1 | 720 | 2.928 | 6.378 | 121.462 | 0 % | 0 % |
| s2 | sim_design_composite_v2_beta1 | 720 | 1.714 | 5.381 | 74.224 | 0 % | 0 % |
| s2 | sim_design_composite_v2_beta1_exacth | 720 | 1.612 | 5.147 | 204.603 | 0 % | 0 % |

**Logged model diagnostics at the final checkpoint (mean over seeds; computed by pmpbo, not re-derived)**

| task | method | slope Û | slope ĝĥ | slope â | corr â | corr Û | corr ĝĥ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | – | 0.48 | – | – | 0.10 | 0.84 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | 0.38 | 0.28 | 0.35 | 0.63 | 0.66 | 0.86 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1_exacth | 0.53 | 0.41 | 0.48 | 0.68 | 0.72 | 0.92 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | pbo_eubo | – | – | – | – | 0.40 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | pbo_v2_beta1 | 0.45 | – | – | – | 0.68 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.54 | 0.36 | 0.46 | 0.63 | 0.67 | 0.76 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | 0.40 | 0.27 | 0.37 | 0.69 | 0.71 | 0.79 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | – | 0.38 | – | – | 0.51 | 0.69 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | 0.27 | 0.39 | 0.20 | 0.54 | 0.70 | 0.83 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1_exacth | 0.33 | 0.33 | 0.30 | 0.61 | 0.73 | 0.86 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | pbo_eubo | – | – | – | – | 0.34 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | pbo_v2_beta1 | 0.26 | – | – | – | 0.77 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.39 | 0.37 | 0.36 | 0.69 | 0.78 | 0.79 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | 0.41 | 0.36 | 0.39 | 0.67 | 0.78 | 0.86 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | – | 0.46 | – | – | 0.08 | 0.80 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | 0.38 | 0.36 | 0.36 | 0.72 | 0.72 | 0.85 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1_exacth | 0.33 | 0.41 | 0.30 | 0.63 | 0.64 | 0.93 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | pbo_eubo | – | – | – | – | 0.19 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | pbo_v2_beta1 | 0.27 | – | – | – | 0.66 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.33 | 0.25 | 0.30 | 0.60 | 0.59 | 0.61 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | 0.40 | 0.37 | 0.37 | 0.69 | 0.69 | 0.87 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | – | 0.40 | – | – | 0.34 | 0.57 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | 0.19 | 0.47 | 0.11 | 0.36 | 0.56 | 0.93 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1_exacth | 0.22 | 0.46 | 0.15 | 0.46 | 0.64 | 0.91 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | pbo_eubo | – | – | – | – | 0.25 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | pbo_v2_beta1 | 0.20 | – | – | – | 0.63 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.21 | 0.43 | 0.14 | 0.46 | 0.62 | 0.85 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | 0.23 | 0.42 | 0.18 | 0.55 | 0.65 | 0.81 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | bope | – | 0.49 | – | – | 0.06 | 0.79 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | 0.22 | 0.37 | 0.23 | 0.60 | 0.56 | 0.81 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1_exacth | 0.24 | 0.46 | 0.24 | 0.65 | 0.64 | 0.94 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | pbo_eubo | – | – | – | – | 0.23 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | pbo_v2_beta1 | 0.18 | – | – | – | 0.52 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.20 | 0.06 | 0.20 | 0.61 | 0.61 | 0.59 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | 0.19 | 0.33 | 0.18 | 0.53 | 0.51 | 0.59 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | bope | – | 0.70 | – | – | 0.33 | 0.83 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | 0.16 | 0.53 | 0.12 | 0.45 | 0.57 | 0.91 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1_exacth | 0.15 | 0.41 | 0.12 | 0.40 | 0.54 | 0.84 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | pbo_eubo | – | – | – | – | 0.18 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | pbo_v2_beta1 | 0.16 | – | – | – | 0.64 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.18 | 0.32 | 0.16 | 0.55 | 0.58 | 0.74 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | 0.17 | 0.23 | 0.16 | 0.60 | 0.62 | 0.87 |

**Recommendations: cube corners and frozen recommendations**

| task | method | runs | final rec on exact vertex | final-rec coords exactly 0/1 | x* coords on bound | compared designs on vertex | frozen over 2nd half | never changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | 10 | 8/10 | 98 % | 6/10 | – | 40 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | 10 | 0/10 | 36 % | 6/10 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1_exacth | 10 | 0/10 | 45 % | 6/10 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | pbo_eubo | 10 | 0/10 | 31 % | 6/10 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | pbo_v2_beta1 | 10 | 0/10 | 49 % | 6/10 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0/10 | 41 % | 6/10 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | 10 | 0/10 | 32 % | 6/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | bope | 10 | 0/10 | 62 % | 2/10 | – | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | 10 | 0/10 | 32 % | 2/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1_exacth | 10 | 0/10 | 41 % | 2/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | pbo_eubo | 10 | 0/10 | 37 % | 2/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | pbo_v2_beta1 | 10 | 0/10 | 42 % | 2/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0/10 | 31 % | 2/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | 10 | 0/10 | 33 % | 2/10 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | 10 | 10/10 | 100 % | 16/20 | – | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | 10 | 0/10 | 26 % | 16/20 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1_exacth | 10 | 0/10 | 36 % | 16/20 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | pbo_eubo | 10 | 0/10 | 24 % | 16/20 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | pbo_v2_beta1 | 10 | 0/10 | 22 % | 16/20 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0/10 | 34 % | 16/20 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | 10 | 0/10 | 38 % | 16/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | bope | 10 | 0/10 | 64 % | 11/20 | – | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1 | 10 | 0/10 | 35 % | 11/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | ours_v2_beta1_exacth | 10 | 0/10 | 28 % | 11/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | pbo_eubo | 10 | 0/10 | 28 % | 11/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | pbo_v2_beta1 | 10 | 0/10 | 18 % | 11/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0/10 | 26 % | 11/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | 10 | 0/10 | 25 % | 11/20 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | bope | 10 | 3/10 | 98 % | 46/50 | – | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | 10 | 0/10 | 9 % | 46/50 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1_exacth | 10 | 0/10 | 9 % | 46/50 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | pbo_eubo | 10 | 0/10 | 23 % | 46/50 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | pbo_v2_beta1 | 10 | 0/10 | 6 % | 46/50 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0/10 | 4 % | 46/50 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | 10 | 0/10 | 7 % | 46/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | bope | 10 | 0/10 | 59 % | 22/50 | – | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1 | 10 | 0/10 | 8 % | 22/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | ours_v2_beta1_exacth | 10 | 0/10 | 16 % | 22/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | pbo_eubo | 10 | 0/10 | 23 % | 22/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | pbo_v2_beta1 | 10 | 0/10 | 3 % | 22/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1 | 10 | 0/10 | 6 % | 22/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1_exacth | 10 | 0/10 | 4 % | 22/50 | 0 % | 0 % | 0 % |

**Methods sharing a prefix of identical comparisons (same seed); expected when they share a code path and schedule**

| task | method 1 | method 2 | seeds | mean identical prefix (comparisons) | fully identical | identical recommendations |
| --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 7.4 | 1 | 1 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1_exacth | sim_design_composite_v2_beta1_exacth | 10 | 1.4 | 0 | 0 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 1.0 | 0 | 0 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 | sim_design_composite_v2_beta1 | sim_design_composite_v2_beta1_exacth | 10 | 1.0 | 0 | 0 |

## F. Determinism (reruns) — NA

- **NA** determinism not checked in this invocation (use --rerun K --code-dir DIR)

## G. Statistics (independent recomputation) — WARN

- **WARN** 6 different tasks in this directory share λ = 1 (RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60; RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60; RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60; RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60; RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60; RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60): a summary or figure keyed by (λ, method) would overwrite or pool runs of different tasks — check the project's summary with --diff-summary
- **NA** no project summary given (--diff-summary FILE): the audit's tables were not diffed against the project's
- **INFO** statistics written to reports/v2E/v2_E2_dim_NS0_stats.csv (one row per task × method × checkpoint, and per method pair)
- **PASS** independent statistics computed per task for 6 task(s); nothing is pooled across tasks; paired differences use the seed intersection

**RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.02696**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.4485 ± 0.0218 | 0.4841 ± 0.0002 | 0.4888 ± 0.0038 | 18.13 | 0.4839 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1889 ± 0.0158 | 0.1007 ± 0.0157 | 0.0552 ± 0.0101 | 2.05 | 0.0585 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1703 ± 0.0197 | 0.0936 ± 0.0112 | 0.0520 ± 0.0115 | 1.93 | 0.0491 |
| pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1203 ± 0.0161 | 0.0797 ± 0.0134 | 0.0659 ± 0.0126 | 2.44 | 0.0507 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1544 ± 0.0103 | 0.0956 ± 0.0045 | 0.0674 ± 0.0108 | 2.50 | 0.0664 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1580 ± 0.0154 | 0.1113 ± 0.0118 | 0.0657 ± 0.0063 | 2.44 | 0.0670 |
| sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1563 ± 0.0080 | 0.1250 ± 0.0163 | 0.0627 ± 0.0156 | 2.33 | 0.0502 |

**RE33/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.4336 ± 0.0102 | +16.08 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.4368 ± 0.0121 | +16.20 | 0/10 |
| bope − pbo_eubo | 10 | +0.4229 ± 0.0139 | +15.68 | 0/10 |
| bope − pbo_v2_beta1 | 10 | +0.4214 ± 0.0129 | +15.63 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.4231 ± 0.0090 | +15.69 | 0/10 |
| bope − sim_design_composite_v2_beta1_exacth | 10 | +0.4261 ± 0.0175 | +15.80 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | +0.0031 ± 0.0168 | +0.12 | 3/10 |
| ours_v2_beta1 − pbo_eubo | 10 | -0.0107 ± 0.0181 | -0.40 | 6/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | -0.0123 ± 0.0131 | -0.46 | 6/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0105 ± 0.0115 | -0.39 | 4/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0075 ± 0.0166 | -0.28 | 6/10 |
| ours_v2_beta1_exacth − pbo_eubo | 10 | -0.0138 ± 0.0163 | -0.51 | 7/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | -0.0154 ± 0.0198 | -0.57 | 6/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | -0.0137 ± 0.0100 | -0.51 | 7/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 10 | -0.0107 ± 0.0237 | -0.40 | 5/10 |
| pbo_eubo − pbo_v2_beta1 | 10 | -0.0016 ± 0.0140 | -0.06 | 4/10 |
| pbo_eubo − sim_design_composite_v2_beta1 | 10 | +0.0002 ± 0.0128 | +0.01 | 5/10 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 10 | +0.0032 ± 0.0221 | +0.12 | 5/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0017 ± 0.0125 | +0.06 | 6/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0047 ± 0.0119 | +0.18 | 4/10 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0030 ± 0.0161 | +0.11 | 4/10 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1291 ± 0.0230 | 0.1686 ± 0.0141 | 0.1873 ± 0.0150 | 11.39 | 0.1704 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0391 ± 0.0055 | 0.0327 ± 0.0046 | 0.0199 ± 0.0057 | 1.21 | 0.0147 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0483 ± 0.0063 | 0.0272 ± 0.0034 | 0.0199 ± 0.0047 | 1.21 | 0.0145 |
| pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0653 ± 0.0143 | 0.0411 ± 0.0081 | 0.0395 ± 0.0088 | 2.40 | 0.0304 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0579 ± 0.0081 | 0.0410 ± 0.0078 | 0.0231 ± 0.0051 | 1.40 | 0.0181 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0477 ± 0.0055 | 0.0279 ± 0.0037 | 0.0168 ± 0.0046 | 1.02 | 0.0116 |
| sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0466 ± 0.0081 | 0.0408 ± 0.0055 | 0.0301 ± 0.0056 | 1.83 | 0.0295 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.1674 ± 0.0107 | +10.18 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.1674 ± 0.0172 | +10.18 | 0/10 |
| bope − pbo_eubo | 10 | +0.1478 ± 0.0166 | +8.99 | 0/10 |
| bope − pbo_v2_beta1 | 10 | +0.1642 ± 0.0161 | +9.99 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.1705 ± 0.0163 | +10.37 | 0/10 |
| bope − sim_design_composite_v2_beta1_exacth | 10 | +0.1572 ± 0.0135 | +9.56 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | -0.0000 ± 0.0079 | -0.00 | 5/10 |
| ours_v2_beta1 − pbo_eubo | 10 | -0.0196 ± 0.0101 | -1.19 | 8/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | -0.0032 ± 0.0081 | -0.20 | 5/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0031 ± 0.0073 | +0.19 | 2/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0103 ± 0.0049 | -0.62 | 6/10 |
| ours_v2_beta1_exacth − pbo_eubo | 10 | -0.0196 ± 0.0120 | -1.19 | 7/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | -0.0032 ± 0.0070 | -0.19 | 6/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | +0.0031 ± 0.0075 | +0.19 | 4/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 10 | -0.0102 ± 0.0090 | -0.62 | 7/10 |
| pbo_eubo − pbo_v2_beta1 | 10 | +0.0164 ± 0.0108 | +1.00 | 2/10 |
| pbo_eubo − sim_design_composite_v2_beta1 | 10 | +0.0227 ± 0.0099 | +1.38 | 2/10 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 10 | +0.0094 ± 0.0087 | +0.57 | 5/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0063 ± 0.0061 | +0.38 | 4/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0070 ± 0.0083 | -0.43 | 7/10 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0133 ± 0.0063 | -0.81 | 8/10 |

**RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.02696**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.5287 ± 0.0079 | 0.5234 ± 0.0031 | 0.5245 ± 0.0000 | 19.45 | 0.5245 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1775 ± 0.0139 | 0.1242 ± 0.0103 | 0.1084 ± 0.0143 | 4.02 | 0.0960 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.2198 ± 0.0335 | 0.1077 ± 0.0129 | 0.0778 ± 0.0074 | 2.89 | 0.0799 |
| pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1878 ± 0.0118 | 0.1564 ± 0.0116 | 0.1444 ± 0.0102 | 5.35 | 0.1465 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1851 ± 0.0065 | 0.1591 ± 0.0096 | 0.1326 ± 0.0069 | 4.92 | 0.1393 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1694 ± 0.0137 | 0.1265 ± 0.0112 | 0.1093 ± 0.0165 | 4.05 | 0.0939 |
| sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1781 ± 0.0083 | 0.1274 ± 0.0136 | 0.0982 ± 0.0152 | 3.64 | 0.1055 |

**RE33/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.4161 ± 0.0143 | +15.43 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.4467 ± 0.0074 | +16.57 | 0/10 |
| bope − pbo_eubo | 10 | +0.3801 ± 0.0102 | +14.10 | 0/10 |
| bope − pbo_v2_beta1 | 10 | +0.3919 ± 0.0069 | +14.53 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.4153 ± 0.0165 | +15.40 | 0/10 |
| bope − sim_design_composite_v2_beta1_exacth | 10 | +0.4263 ± 0.0152 | +15.81 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | +0.0306 ± 0.0156 | +1.13 | 4/10 |
| ours_v2_beta1 − pbo_eubo | 10 | -0.0360 ± 0.0189 | -1.33 | 7/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | -0.0242 ± 0.0143 | -0.90 | 7/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0008 ± 0.0150 | -0.03 | 5/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0102 ± 0.0233 | +0.38 | 5/10 |
| ours_v2_beta1_exacth − pbo_eubo | 10 | -0.0665 ± 0.0109 | -2.47 | 10/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | -0.0548 ± 0.0103 | -2.03 | 10/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | -0.0314 ± 0.0205 | -1.16 | 7/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 10 | -0.0204 ± 0.0160 | -0.76 | 7/10 |
| pbo_eubo − pbo_v2_beta1 | 10 | +0.0117 ± 0.0146 | +0.44 | 5/10 |
| pbo_eubo − sim_design_composite_v2_beta1 | 10 | +0.0351 ± 0.0192 | +1.30 | 3/10 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 10 | +0.0461 ± 0.0194 | +1.71 | 3/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0234 ± 0.0171 | +0.87 | 3/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0344 ± 0.0194 | +1.28 | 2/10 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0110 ± 0.0269 | +0.41 | 5/10 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1406 ± 0.0236 | 0.1832 ± 0.0129 | 0.1882 ± 0.0057 | 11.45 | 0.1883 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0610 ± 0.0042 | 0.0523 ± 0.0045 | 0.0373 ± 0.0044 | 2.27 | 0.0386 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0677 ± 0.0080 | 0.0588 ± 0.0079 | 0.0338 ± 0.0046 | 2.05 | 0.0322 |
| pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0842 ± 0.0094 | 0.0701 ± 0.0068 | 0.0623 ± 0.0063 | 3.79 | 0.0640 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0933 ± 0.0052 | 0.0794 ± 0.0079 | 0.0556 ± 0.0096 | 3.38 | 0.0580 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0919 ± 0.0103 | 0.0490 ± 0.0044 | 0.0462 ± 0.0073 | 2.81 | 0.0389 |
| sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0882 ± 0.0100 | 0.0698 ± 0.0099 | 0.0519 ± 0.0051 | 3.16 | 0.0499 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.1509 ± 0.0084 | +9.18 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.1545 ± 0.0087 | +9.39 | 0/10 |
| bope − pbo_eubo | 10 | +0.1259 ± 0.0076 | +7.66 | 0/10 |
| bope − pbo_v2_beta1 | 10 | +0.1326 ± 0.0120 | +8.06 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.1420 ± 0.0071 | +8.64 | 0/10 |
| bope − sim_design_composite_v2_beta1_exacth | 10 | +0.1363 ± 0.0088 | +8.29 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | +0.0035 ± 0.0078 | +0.21 | 3/10 |
| ours_v2_beta1 − pbo_eubo | 10 | -0.0250 ± 0.0091 | -1.52 | 7/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | -0.0183 ± 0.0103 | -1.11 | 8/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0089 ± 0.0091 | -0.54 | 6/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0146 ± 0.0075 | -0.89 | 6/10 |
| ours_v2_beta1_exacth − pbo_eubo | 10 | -0.0285 ± 0.0071 | -1.73 | 8/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | -0.0219 ± 0.0100 | -1.33 | 7/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | -0.0124 ± 0.0100 | -0.76 | 6/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 10 | -0.0181 ± 0.0057 | -1.10 | 9/10 |
| pbo_eubo − pbo_v2_beta1 | 10 | +0.0067 ± 0.0131 | +0.40 | 4/10 |
| pbo_eubo − sim_design_composite_v2_beta1 | 10 | +0.0161 ± 0.0084 | +0.98 | 2/10 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 10 | +0.0104 ± 0.0068 | +0.63 | 4/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0094 ± 0.0114 | +0.57 | 5/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0037 ± 0.0136 | +0.23 | 4/10 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0057 ± 0.0092 | -0.35 | 7/10 |

**RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.02696**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.5434 ± 0.0099 | 0.5566 ± 0.0059 | 0.5533 ± 0.0075 | 20.52 | 0.5540 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.2143 ± 0.0195 | 0.1630 ± 0.0053 | 0.1579 ± 0.0069 | 5.85 | 0.1583 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.2207 ± 0.0160 | 0.1780 ± 0.0080 | 0.1536 ± 0.0058 | 5.70 | 0.1540 |
| pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.2336 ± 0.0134 | 0.2038 ± 0.0123 | 0.1906 ± 0.0086 | 7.07 | 0.1860 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.2145 ± 0.0054 | 0.2057 ± 0.0063 | 0.1991 ± 0.0067 | 7.38 | 0.1996 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.2110 ± 0.0075 | 0.1918 ± 0.0113 | 0.1780 ± 0.0136 | 6.60 | 0.1838 |
| sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.2141 ± 0.0099 | 0.1794 ± 0.0107 | 0.1614 ± 0.0129 | 5.98 | 0.1683 |

**RE33/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.3954 ± 0.0075 | +14.66 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.3996 ± 0.0091 | +14.82 | 0/10 |
| bope − pbo_eubo | 10 | +0.3627 ± 0.0102 | +13.45 | 0/10 |
| bope − pbo_v2_beta1 | 10 | +0.3542 ± 0.0076 | +13.13 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.3753 ± 0.0161 | +13.92 | 0/10 |
| bope − sim_design_composite_v2_beta1_exacth | 10 | +0.3919 ± 0.0151 | +14.53 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | +0.0042 ± 0.0092 | +0.16 | 4/10 |
| ours_v2_beta1 − pbo_eubo | 10 | -0.0327 ± 0.0137 | -1.21 | 8/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | -0.0413 ± 0.0057 | -1.53 | 10/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0201 ± 0.0153 | -0.75 | 6/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0035 ± 0.0149 | -0.13 | 6/10 |
| ours_v2_beta1_exacth − pbo_eubo | 10 | -0.0370 ± 0.0111 | -1.37 | 8/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | -0.0455 ± 0.0085 | -1.69 | 10/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | -0.0244 ± 0.0152 | -0.90 | 7/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 10 | -0.0077 ± 0.0118 | -0.29 | 7/10 |
| pbo_eubo − pbo_v2_beta1 | 10 | -0.0085 ± 0.0108 | -0.32 | 5/10 |
| pbo_eubo − sim_design_composite_v2_beta1 | 10 | +0.0126 ± 0.0176 | +0.47 | 5/10 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 10 | +0.0292 ± 0.0152 | +1.08 | 3/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0211 ± 0.0154 | +0.78 | 4/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0377 ± 0.0109 | +1.40 | 1/10 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0166 ± 0.0185 | +0.62 | 4/10 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1734 ± 0.0222 | 0.2003 ± 0.0194 | 0.2174 ± 0.0176 | 13.22 | 0.2026 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0950 ± 0.0077 | 0.0779 ± 0.0077 | 0.0763 ± 0.0106 | 4.64 | 0.0844 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0983 ± 0.0132 | 0.0791 ± 0.0059 | 0.0726 ± 0.0063 | 4.42 | 0.0652 |
| pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1287 ± 0.0046 | 0.1129 ± 0.0053 | 0.0967 ± 0.0066 | 5.88 | 0.0954 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0968 ± 0.0048 | 0.0985 ± 0.0045 | 0.0894 ± 0.0054 | 5.44 | 0.0839 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0935 ± 0.0062 | 0.0874 ± 0.0064 | 0.0836 ± 0.0064 | 5.08 | 0.0851 |
| sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1042 ± 0.0078 | 0.0955 ± 0.0045 | 0.0853 ± 0.0052 | 5.19 | 0.0857 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.1411 ± 0.0223 | +8.58 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.1448 ± 0.0138 | +8.81 | 0/10 |
| bope − pbo_eubo | 10 | +0.1208 ± 0.0141 | +7.34 | 0/10 |
| bope − pbo_v2_beta1 | 10 | +0.1281 ± 0.0187 | +7.79 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.1339 ± 0.0141 | +8.14 | 0/10 |
| bope − sim_design_composite_v2_beta1_exacth | 10 | +0.1321 ± 0.0153 | +8.03 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | +0.0037 ± 0.0132 | +0.23 | 4/10 |
| ours_v2_beta1 − pbo_eubo | 10 | -0.0203 ± 0.0141 | -1.24 | 7/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | -0.0130 ± 0.0137 | -0.79 | 5/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0072 ± 0.0135 | -0.44 | 6/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0090 ± 0.0129 | -0.55 | 6/10 |
| ours_v2_beta1_exacth − pbo_eubo | 10 | -0.0240 ± 0.0062 | -1.46 | 9/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | -0.0168 ± 0.0085 | -1.02 | 7/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | -0.0110 ± 0.0067 | -0.67 | 7/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 10 | -0.0127 ± 0.0072 | -0.77 | 7/10 |
| pbo_eubo − pbo_v2_beta1 | 10 | +0.0073 ± 0.0085 | +0.44 | 4/10 |
| pbo_eubo − sim_design_composite_v2_beta1 | 10 | +0.0131 ± 0.0086 | +0.79 | 3/10 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 10 | +0.0113 ± 0.0087 | +0.69 | 5/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0058 ± 0.0097 | +0.35 | 5/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0040 ± 0.0072 | +0.24 | 3/10 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0018 ± 0.0055 | -0.11 | 5/10 |

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
