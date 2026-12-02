# Audit report — /pscratch/sd/i/istewart/prefbo_runs/v2_E5_heldback

Generated 2026-11-30 15:26 by `audit/audit.py` (audit seed 20261130). Logs: 280 runs, 4 task(s). Code dir: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521` (snapshot bdad7f6e3f9c). Wall time 20 s.

## Verdict: **WARN**

| check | status | FAIL | CANNOT AUDIT | WARN | not checkable |
| --- | --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | WARN | 0 | 0 | 11 | 4 |
| B. Simulated human (calibration, orientation, dependence, query quality) | WARN | 0 | 0 | 17 | 0 |
| C. Information access and budgets | WARN | 0 | 0 | 5 | 1 |
| D. Completeness, balance, mixtures | WARN | 0 | 0 | 1 | 0 |
| E. Model health | WARN | 0 | 0 | 4 | 3 |
| F. Determinism (reruns) | NA | 0 | 0 | 0 | 1 |
| G. Statistics (independent recomputation) | WARN | 0 | 0 | 1 | 1 |
| H. Metamorphic tests on the code | NA | 0 | 0 | 0 | 1 |

## A. Ground truth (U, regret, optimum, reference levels) — WARN

- **WARN** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150: boundary optimum — 8/10 coordinates of x* on a bound; best cube corner has regret 0.3 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150: trivial design nearly optimal — a cube vertex has regret 0.33 s (< 1 s): a method can score well on this task without learning anything
- **WARN** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150: 7 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0055, centre 0.4129, BOPE floor 0.1813)
  - bope (0.1910, n = 10): best of 97 random, best corner; ours_v2_beta1 (0.0077, n = 10): best corner; ours_v2_beta1_exacth (0.0098, n = 10): best corner; pbo_eubo (0.0272, n = 10): best corner; pbo_v2_beta1 (0.0081, n = 10): best corner; sim_design_composite_v2_beta1 (0.0062, n = 10): best corner; sim_design_composite_v2_beta1_exacth (0.0059, n = 10): best corner
- **WARN** RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150: boundary optimum — 12/20 coordinates of x* on a bound; best cube corner has regret 0.1 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150: trivial design nearly optimal — a cube vertex has regret 0.06 s (< 1 s): a method can score well on this task without learning anything
- **WARN** RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150: 7 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0010, centre 0.4504, BOPE floor 0.2188)
  - bope (0.2370, n = 10): best of 117 random, best corner; ours_v2_beta1 (0.0218, n = 10): best corner; ours_v2_beta1_exacth (0.0267, n = 10): best corner; pbo_eubo (0.0495, n = 10): best corner; pbo_v2_beta1 (0.0243, n = 10): best corner; sim_design_composite_v2_beta1 (0.0162, n = 10): best corner; sim_design_composite_v2_beta1_exacth (0.0298, n = 10): best corner
- **WARN** RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150: boundary optimum — 33/50 coordinates of x* on a bound; best cube corner has regret 0.0 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150: trivial design nearly optimal — a cube vertex has regret 0.00 s (< 1 s): a method can score well on this task without learning anything
- **WARN** RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150: 7 method(s) do not beat a trivial reference level in mean final regret (best corner 6.0e-05, centre 0.4663, BOPE floor 0.2348)
  - bope (0.2240, n = 10): best of 177 random, best corner; ours_v2_beta1 (0.0441, n = 10): best corner; ours_v2_beta1_exacth (0.0566, n = 10): best corner; pbo_eubo (0.1131, n = 10): best corner; pbo_v2_beta1 (0.0724, n = 10): best corner; sim_design_composite_v2_beta1 (0.0551, n = 10): best corner; sim_design_composite_v2_beta1_exacth (0.0680, n = 10): best corner
- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.3/b150: boundary optimum — 3/4 coordinates of x* on a bound; best cube corner has regret 1.5 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.3/b150: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0249, centre 0.3264, BOPE floor 0.0948)
  - bope (0.0995, n = 10): best corner
- **NA** the lift matrix is not in the logs (field to add: `lift_matrix`)
- **NA** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **INFO** recomputed: U at 4200 recommendations (max |diff| 3.3e-16), 4200 regrets (max 2.8e-16), 10136 simulation outputs (max 3.3e-16), 0 oracle values (max 0.0e+00)
- **PASS** RE37: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00)
- **PASS** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150: logged c_a equals the audit's recomputation (0.3412275861)
- **PASS** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.1e-16)
- **PASS** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.1e-16)
- **PASS** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150: the code's lift matrix (4 x 10) satisfies its written definition (disjoint supports, variable j in group j, group sizes within one, rows sum to one, weight ratio ≤ 3)
- **PASS** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = 1.11e-16)
- **PASS** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150: logged u_opt agrees with the audit's own optimum (audit − log = 1.67e-16 = 1.0e-14 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150: reference levels written in the logs (`refs`: BOPE floor 0.18134, best corner 0.00547) agree with the audit's (0.18134, 0.00547) (lifted: floor is set-valued; logged 0.1813, audit's representative 0.1813)
- **PASS** RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150: logged c_a equals the audit's recomputation (0.3412275861)
- **PASS** RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.4e-16)
- **PASS** RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.7e-16)
- **PASS** RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150: the code's lift matrix (4 x 20) satisfies its written definition (disjoint supports, variable j in group j, group sizes within one, rows sum to one, weight ratio ≤ 3)
- **PASS** RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = 2.22e-16)
- **PASS** RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150: logged u_opt agrees with the audit's own optimum (audit − log = 2.22e-16 = 1.4e-14 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150: reference levels written in the logs (`refs`: BOPE floor 0.22906, best corner 0.00016) agree with the audit's (0.21881, 0.00101) (lifted: floor is set-valued; logged 0.2291, audit's representative 0.2188) (best corner is a search bound at this dimension: logged 0.0001635, audit 0.00101; the log has the better vertex)
- **PASS** RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150: logged c_a equals the audit's recomputation (0.3412275861)
- **PASS** RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.7e-16)
- **PASS** RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.1e-16)
- **PASS** RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150: the code's lift matrix (4 x 50) satisfies its written definition (disjoint supports, variable j in group j, group sizes within one, rows sum to one, weight ratio ≤ 3)
- **PASS** RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = 1.11e-16)
- **PASS** RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150: logged u_opt agrees with the audit's own optimum (audit − log = 1.67e-16 = 1.0e-14 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150: reference levels written in the logs (`refs`: BOPE floor 0.23476, best corner 1e-05) agree with the audit's (0.23476, 0.00006) (lifted: floor is set-valued; logged 0.2348, audit's representative 0.2348) (best corner is a search bound at this dimension: logged 8.233e-06, audit 6.02e-05; the log has the better vertex)
- **PASS** RE37/chebyshev/held_back/lam=1/native/err=0.3/b150: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/held_back/lam=1/native/err=0.3/b150: logged c_a equals the audit's recomputation (0.3412275861)
- **PASS** RE37/chebyshev/held_back/lam=1/native/err=0.3/b150: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/held_back/lam=1/native/err=0.3/b150: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.7e-16)
- **PASS** RE37/chebyshev/held_back/lam=1/native/err=0.3/b150: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE37/chebyshev/held_back/lam=1/native/err=0.3/b150: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.1e-16)
- **PASS** RE37/chebyshev/held_back/lam=1/native/err=0.3/b150: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = 1.11e-16)
- **PASS** RE37/chebyshev/held_back/lam=1/native/err=0.3/b150: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE37/chebyshev/held_back/lam=1/native/err=0.3/b150: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE37/chebyshev/held_back/lam=1/native/err=0.3/b150: logged u_opt agrees with the audit's own optimum (audit − log = 1.67e-16 = 1.0e-14 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/held_back/lam=1/native/err=0.3/b150: reference levels written in the logs (`refs`: BOPE floor 0.09484, best corner 0.02494) agree with the audit's (0.09484, 0.02494)

**Reference levels per task (regret in U units and in noise scales s; all from the audit's own optimum)**

| task | s | sd(U)/s | BT error, random pairs | x* coords on bound | BOPE floor | best corner | centre |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | 0.01644 | 5.3 | 7.3 % | 8/10 | 0.1813 (11.0 s) (set-valued argmax; group-constant representative) | 0.0055 (0.3 s) | 0.4129 (25 s) |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | 0.01644 | 5.0 | 7.7 % | 12/20 | 0.2188 (13.3 s) (set-valued argmax; group-constant representative) | 0.0010 (0.1 s) (upper bound) | 0.4504 (27 s) |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | 0.01644 | 4.8 | 8.2 % | 33/50 | 0.2348 (14.3 s) (set-valued argmax; group-constant representative) | 6.0e-05 (0.0 s) (upper bound) | 0.4663 (28 s) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | 0.01644 | 6.4 | 6.0 % | 3/4 | 0.0948 (5.8 s) | 0.0249 (1.5 s) | 0.3264 (20 s) |

**Methods against the reference levels (design count N = N_S + 2 N_D; 'seeds below' = seeds whose final regret is below the level)**

| task | method | seeds | mean final regret | N | E[best of N random] | seeds below best corner | seeds below BOPE floor | levels NOT beaten in mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | bope | 10 | 0.1910 | 97 | 0.1844 | 0/10 | 2/10 | best of 97 random, best corner |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | ours_v2_beta1 | 10 | 0.0077 | 337 | 0.1490 | 3/10 | 10/10 | best corner |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0098 | 291 | 0.1529 | 3/10 | 10/10 | best corner |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | pbo_eubo | 10 | 0.0272 | 300 | 0.1521 | 1/10 | 10/10 | best corner |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0081 | 300 | 0.1521 | 5/10 | 10/10 | best corner |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0.0062 | 352 | 0.1479 | 6/10 | 10/10 | best corner |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0059 | 300 | 0.1521 | 6/10 | 10/10 | best corner |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | bope | 10 | 0.2370 | 117 | 0.2147 | 0/10 | 3/10 | best of 117 random, best corner |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | ours_v2_beta1 | 10 | 0.0218 | 339 | 0.1866 | 0/10 | 10/10 | best corner |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0267 | 281 | 0.1912 | 0/10 | 10/10 | best corner |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | pbo_eubo | 10 | 0.0495 | 300 | 0.1896 | 0/10 | 10/10 | best corner |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0243 | 300 | 0.1896 | 0/10 | 10/10 | best corner |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0.0162 | 362 | 0.1850 | 0/10 | 10/10 | best corner |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0298 | 300 | 0.1896 | 0/10 | 10/10 | best corner |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | bope | 10 | 0.2240 | 177 | 0.2165 | 0/10 | 6/10 | best of 177 random, best corner |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | ours_v2_beta1 | 10 | 0.0441 | 380 | 0.1971 | 0/10 | 10/10 | best corner |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0566 | 276 | 0.2050 | 0/10 | 10/10 | best corner |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | pbo_eubo | 10 | 0.1131 | 300 | 0.2030 | 0/10 | 10/10 | best corner |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0724 | 300 | 0.2030 | 0/10 | 10/10 | best corner |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0.0551 | 405 | 0.1956 | 0/10 | 10/10 | best corner |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0680 | 300 | 0.2030 | 0/10 | 10/10 | best corner |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | bope | 10 | 0.0995 | 85 | 0.1017 | 0/10 | 2/10 | best corner |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | ours_v2_beta1 | 10 | 0.0009 | 340 | 0.0669 | 10/10 | 10/10 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0004 | 292 | 0.0700 | 10/10 | 10/10 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | pbo_eubo | 10 | 0.0101 | 300 | 0.0695 | 7/10 | 10/10 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0028 | 300 | 0.0695 | 9/10 | 10/10 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0.0003 | 335 | 0.0672 | 10/10 | 10/10 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0002 | 300 | 0.0695 | 10/10 | 10/10 | – |

## B. Simulated human (calibration, orientation, dependence, query quality) — WARN

- **WARN** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150: ours_v2_beta1 [D] 28 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150: ours_v2_beta1_exacth [D] 0.1 % near-duplicate pairs (max-norm distance < 0.001); PairwiseGP merges points closer than 1e-4
- **WARN** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150: ours_v2_beta1_exacth [D] 24 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150: pbo_v2_beta1 [D] 25 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150: sim_design_composite_v2_beta1 [D] 29 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150: sim_design_composite_v2_beta1_exacth [D] 28 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.3/b150: ours_v2_beta1 [D] 30 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.3/b150: ours_v2_beta1_exacth [D] 28 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.3/b150: pbo_eubo [D] 21 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.3/b150: pbo_v2_beta1 [D] 3.6 % near-duplicate pairs (max-norm distance < 0.001); PairwiseGP merges points closer than 1e-4
- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.3/b150: pbo_v2_beta1 [D] 35 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.3/b150: sim_design_composite_v2_beta1 [D] 26 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.3/b150: sim_design_composite_v2_beta1_exacth [D] 29 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150: for 4 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 87 % (median |gap| 15.4 s); ours_v2_beta1 [O] 94 % (median |gap| 8.9 s); ours_v2_beta1_exacth [O] 77 % (median |gap| 9.0 s); pbo_eubo [D] 77 % (median |gap| 17.0 s)
- **WARN** RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150: for 4 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 89 % (median |gap| 15.5 s); ours_v2_beta1 [O] 78 % (median |gap| 7.5 s); ours_v2_beta1_exacth [O] 72 % (median |gap| 5.2 s); pbo_eubo [D] 76 % (median |gap| 15.6 s)
- **WARN** RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150: for 4 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 85 % (median |gap| 13.9 s); ours_v2_beta1 [O] 72 % (median |gap| 4.1 s); ours_v2_beta1_exacth [O] 75 % (median |gap| 4.6 s); pbo_eubo [D] 62 % (median |gap| 8.5 s)
- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.3/b150: for 4 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 86 % (median |gap| 14.0 s); ours_v2_beta1 [O] 71 % (median |gap| 3.9 s); ours_v2_beta1_exacth [O] 70 % (median |gap| 3.7 s); pbo_eubo [D] 90 % (median |gap| 28.2 s)
- PASS × 38 (e.g. RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150: bope [O] n = 1500: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.31, agreement 0.963 vs expected 0.961, scale multiplier 1.11))
- **PASS** all O-comparisons pooled (n = 6734, 1500 independent human draws (seed × comparison index) shared across runs): cluster-robust z = -0.63, p = 0.526 (naive z assuming independent runs: -0.74)
- **PASS** all D-comparisons pooled (n = 35266, 1500 independent human draws (seed × comparison index) shared across runs): cluster-robust z = +0.09, p = 0.925 (naive z assuming independent runs: +0.35)

**Simulated human: calibration, orientation, dependence (per task, method, query type)**

| task | method | type | n | observed P(first) | expected | z | agreement with true order (obs / exp) | fitted 1/s multiplier | dependence on a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | bope | O | 1500 | 0.508 | 0.507 | +0.31 (z) | 0.963 / 0.961 | 1.11 (p=0.48) | weight of a: 0.00 (should be 0; LR p = 0.86; logL(g) − logL(g + a) = +406.8) |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | ours_v2_beta1 | D | 1388 | 0.519 | 0.508 | +1.01 (z) | 0.691 / 0.683 | 1.18 (p=0.071) | weight of a: 1.12 (should be 1; LR p = 0.014; logL(U) − logL(g∘h only) = +534.1) |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | ours_v2_beta1 | O | 112 | 0.562 | 0.567 | -0.46 (MC) | 0.982 / 0.981 | 2.51 (p=0.28) | weight of a: 0.01 (should be 0; LR p = 0.95; logL(g) − logL(g + a) = +61.4) |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | ours_v2_beta1_exacth | D | 1453 | 0.498 | 0.497 | +0.11 (z) | 0.702 / 0.704 | 0.97 (p=0.75) | weight of a: 0.98 (should be 1; LR p = 0.68; logL(U) − logL(g∘h only) = +499.4) |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | ours_v2_beta1_exacth | O | 47 | 0.404 | 0.390 | +0.50 (MC) | 0.957 / 0.940 | 1.38 (p=0.56) | weight of a: -0.07 (should be 0; LR p = 0.44; logL(g) − logL(g + a) = +47.9) |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | pbo_eubo | D | 1500 | 0.506 | 0.513 | -1.25 (z) | 0.930 / 0.936 | 0.91 (p=0.34) | weight of a: 1.01 (should be 1; LR p = 0.85; logL(U) − logL(g∘h only) = +762.4) |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 0.482 | 0.493 | -1.02 (z) | 0.703 / 0.708 | 0.95 (p=0.49) | weight of a: 0.98 (should be 1; LR p = 0.72; logL(U) − logL(g∘h only) = +494.2) |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 0.513 | 0.507 | +0.65 (z) | 0.733 / 0.740 | 1.06 (p=0.49) | weight of a: 1.00 (should be 1; LR p = 0.95; logL(U) − logL(g∘h only) = +1195.2) |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 0.502 | 0.509 | -0.61 (z) | 0.707 / 0.709 | 0.89 (p=0.12) | weight of a: 0.94 (should be 1; LR p = 0.18; logL(U) − logL(g∘h only) = +528.7) |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | bope | O | 1500 | 0.496 | 0.497 | -0.40 (z) | 0.972 / 0.969 | 1.45 (p=0.02) | weight of a: 0.04 (should be 0; LR p = 0.15; logL(g) − logL(g + a) = +344.3) |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | ours_v2_beta1 | D | 1370 | 0.493 | 0.489 | +0.33 (z) | 0.734 / 0.740 | 1.03 (p=0.7) | weight of a: 1.00 (should be 1; LR p = 0.95; logL(U) − logL(g∘h only) = +541.0) |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | ours_v2_beta1 | O | 130 | 0.538 | 0.564 | -1.53 (MC) | 0.938 / 0.946 | 1.00 (p=1) | weight of a: 0.00 (should be 0; LR p = 0.98; logL(g) − logL(g + a) = +87.3) |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | ours_v2_beta1_exacth | D | 1404 | 0.489 | 0.485 | +0.42 (z) | 0.723 / 0.731 | 0.97 (p=0.7) | weight of a: 1.05 (should be 1; LR p = 0.34; logL(U) − logL(g∘h only) = +537.6) |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | ours_v2_beta1_exacth | O | 96 | 0.542 | 0.586 | -2.04 (MC) | 0.948 / 0.937 | 1.79 (p=0.096) | weight of a: 0.16 (should be 0; LR p = 0.03; logL(g) − logL(g + a) = +79.8) |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | pbo_eubo | D | 1500 | 0.507 | 0.506 | +0.21 (z) | 0.938 / 0.934 | 1.03 (p=0.73) | weight of a: 0.97 (should be 1; LR p = 0.76; logL(U) − logL(g∘h only) = +525.0) |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 0.496 | 0.494 | +0.18 (z) | 0.752 / 0.744 | 1.00 (p=0.97) | weight of a: 0.95 (should be 1; LR p = 0.3; logL(U) − logL(g∘h only) = +466.5) |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 0.491 | 0.485 | +0.59 (z) | 0.759 / 0.757 | 0.99 (p=0.88) | weight of a: 0.96 (should be 1; LR p = 0.28; logL(U) − logL(g∘h only) = +595.0) |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 0.508 | 0.506 | +0.21 (z) | 0.766 / 0.773 | 0.99 (p=0.86) | weight of a: 1.00 (should be 1; LR p = 0.93; logL(U) − logL(g∘h only) = +587.4) |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | bope | O | 1500 | 0.484 | 0.493 | -2.11 (z) | 0.961 / 0.960 | 0.98 (p=0.84) | weight of a: 0.01 (should be 0; LR p = 0.78; logL(g) − logL(g + a) = +297.6) |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | ours_v2_beta1 | D | 1365 | 0.500 | 0.506 | -0.52 (z) | 0.773 / 0.771 | 1.02 (p=0.72) | weight of a: 1.02 (should be 1; LR p = 0.75; logL(U) − logL(g∘h only) = +501.9) |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | ours_v2_beta1 | O | 135 | 0.615 | 0.636 | -1.07 (MC) | 0.933 / 0.928 | 0.96 (p=0.85) | weight of a: 0.11 (should be 0; LR p = 0.072; logL(g) − logL(g + a) = +83.4) |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | ours_v2_beta1_exacth | D | 1382 | 0.483 | 0.485 | -0.24 (z) | 0.751 / 0.760 | 0.96 (p=0.56) | weight of a: 0.97 (should be 1; LR p = 0.63; logL(U) − logL(g∘h only) = +383.0) |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | ours_v2_beta1_exacth | O | 118 | 0.602 | 0.552 | +2.52 (MC) | 0.932 / 0.938 | 1.07 (p=0.74) | weight of a: -0.08 (should be 0; LR p = 0.19; logL(g) − logL(g + a) = +137.5) |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | pbo_eubo | D | 1500 | 0.484 | 0.490 | -0.84 (z) | 0.881 / 0.882 | 1.00 (p=0.97) | weight of a: 1.07 (should be 1; LR p = 0.41; logL(U) − logL(g∘h only) = +824.5) |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 0.483 | 0.487 | -0.48 (z) | 0.763 / 0.773 | 0.92 (p=0.21) | weight of a: 0.95 (should be 1; LR p = 0.38; logL(U) − logL(g∘h only) = +478.4) |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 0.493 | 0.491 | +0.17 (z) | 0.763 / 0.776 | 0.97 (p=0.62) | weight of a: 0.97 (should be 1; LR p = 0.56; logL(U) − logL(g∘h only) = +507.8) |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 0.491 | 0.486 | +0.51 (z) | 0.771 / 0.777 | 1.01 (p=0.85) | weight of a: 1.02 (should be 1; LR p = 0.62; logL(U) − logL(g∘h only) = +555.8) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | bope | O | 1500 | 0.497 | 0.493 | +0.92 (z) | 0.956 / 0.950 | 1.11 (p=0.49) | weight of a: 0.02 (should be 0; LR p = 0.46; logL(g) − logL(g + a) = +226.4) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | ours_v2_beta1 | D | 1444 | 0.503 | 0.502 | +0.10 (z) | 0.639 / 0.638 | 1.10 (p=0.37) | weight of a: 1.02 (should be 1; LR p = 0.25; logL(U) − logL(g∘h only) = +1139.7) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | ours_v2_beta1 | O | 56 | 0.643 | 0.642 | +0.01 (MC) | 0.946 / 0.940 | 0.79 (p=0.35) | weight of a: 0.15 (should be 0; LR p = 0.034; logL(g) − logL(g + a) = +117.5) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | ours_v2_beta1_exacth | D | 1460 | 0.490 | 0.492 | -0.19 (z) | 0.622 / 0.642 | 0.96 (p=0.68) | weight of a: 1.02 (should be 1; LR p = 0.35; logL(U) − logL(g∘h only) = +1167.6) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | ours_v2_beta1_exacth | O | 40 | 0.550 | 0.504 | +1.18 (MC) | 0.950 / 0.911 | 2.18 (p=0.15) | weight of a: -0.06 (should be 0; LR p = 0.47; logL(g) − logL(g + a) = +298.1) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | pbo_eubo | D | 1500 | 0.504 | 0.498 | +1.64 (z) | 0.974 / 0.974 | 1.11 (p=0.52) | weight of a: 1.00 (should be 1; LR p = 0.89; logL(U) − logL(g∘h only) = +1313.0) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 0.495 | 0.491 | +0.32 (z) | 0.651 / 0.649 | 0.95 (p=0.63) | weight of a: 0.97 (should be 1; LR p = 0.1; logL(U) − logL(g∘h only) = +1345.1) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 0.501 | 0.499 | +0.16 (z) | 0.627 / 0.623 | 1.07 (p=0.59) | weight of a: 0.98 (should be 1; LR p = 0.49; logL(U) − logL(g∘h only) = +913.1) |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 0.495 | 0.490 | +0.43 (z) | 0.646 / 0.639 | 1.03 (p=0.82) | weight of a: 0.97 (should be 1; LR p = 0.12; logL(U) − logL(g∘h only) = +1208.1) |

**Query quality**

| task | method | type | n | foregone (|gap| > 3 s) | median |gap| / s | near-duplicate | repeated pair | comparison designs on a cube vertex |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | bope | O | 1500 | 87 % | 15.4 | 0.0 % | 0 % | – |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | ours_v2_beta1 | D | 1388 | 18 % | 0.3 | 0.0 % | 28 % | 1 % |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | ours_v2_beta1 | O | 112 | 94 % | 8.9 | 0.0 % | 4 % | – |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | ours_v2_beta1_exacth | D | 1453 | 21 % | 0.5 | 0.1 % | 24 % | 1 % |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | ours_v2_beta1_exacth | O | 47 | 77 % | 9.0 | 0.0 % | 0 % | – |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | pbo_eubo | D | 1500 | 77 % | 17.0 | 0.0 % | 4 % | 14 % |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 20 % | 0.6 | 0.0 % | 25 % | 1 % |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 30 % | 0.7 | 0.0 % | 29 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 20 % | 0.6 | 0.0 % | 28 % | 1 % |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | bope | O | 1500 | 89 % | 15.5 | 0.0 % | 0 % | – |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | ours_v2_beta1 | D | 1370 | 25 % | 0.8 | 0.0 % | 9 % | 1 % |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | ours_v2_beta1 | O | 130 | 78 % | 7.5 | 0.0 % | 2 % | – |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | ours_v2_beta1_exacth | D | 1404 | 23 % | 0.7 | 0.0 % | 11 % | 1 % |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | ours_v2_beta1_exacth | O | 96 | 72 % | 5.2 | 0.0 % | 0 % | – |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | pbo_eubo | D | 1500 | 76 % | 15.6 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 23 % | 0.9 | 0.0 % | 10 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 29 % | 1.0 | 0.0 % | 14 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 33 % | 1.2 | 0.0 % | 16 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | bope | O | 1500 | 85 % | 13.9 | 0.0 % | 0 % | – |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | ours_v2_beta1 | D | 1365 | 28 % | 1.2 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | ours_v2_beta1 | O | 135 | 72 % | 4.1 | 0.0 % | 0 % | – |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | ours_v2_beta1_exacth | D | 1382 | 24 % | 1.1 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | ours_v2_beta1_exacth | O | 118 | 75 % | 4.6 | 0.0 % | 0 % | – |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | pbo_eubo | D | 1500 | 62 % | 8.5 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 27 % | 1.2 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 28 % | 1.3 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 26 % | 1.2 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | bope | O | 1500 | 86 % | 14.0 | 0.0 % | 0 % | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | ours_v2_beta1 | D | 1444 | 13 % | 0.2 | 0.0 % | 30 % | 1 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | ours_v2_beta1 | O | 56 | 71 % | 3.9 | 0.0 % | 0 % | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | ours_v2_beta1_exacth | D | 1460 | 14 % | 0.2 | 0.0 % | 28 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | ours_v2_beta1_exacth | O | 40 | 70 % | 3.7 | 0.0 % | 18 % | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | pbo_eubo | D | 1500 | 90 % | 28.2 | 0.0 % | 21 % | 51 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 14 % | 0.2 | 3.6 % | 35 % | 8 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 13 % | 0.2 | 0.0 % | 26 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 14 % | 0.2 | 0.0 % | 29 % | 0 % |

**Binned reliability, all O-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 2760 | 0.001 | 0.001 | +1.95 |
| [0.02, 0.10) | 178 | 0.053 | 0.028 | -1.48 |
| [0.10, 0.30) | 154 | 0.192 | 0.156 | -1.16 |
| [0.30, 0.50) | 232 | 0.415 | 0.384 | -0.98 |
| [0.50, 0.70) | 248 | 0.579 | 0.581 | +0.04 |
| [0.70, 0.90) | 149 | 0.810 | 0.812 | +0.06 |
| [0.90, 0.98) | 193 | 0.951 | 0.974 | +1.49 |
| [0.98, 1.00) | 2820 | 0.999 | 0.999 | -0.15 |

**Binned reliability, all D-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 5116 | 0.002 | 0.002 | -0.47 |
| [0.02, 0.10) | 1357 | 0.056 | 0.043 | -1.99 |
| [0.10, 0.30) | 2668 | 0.203 | 0.205 | +0.22 |
| [0.30, 0.50) | 8665 | 0.433 | 0.441 | +1.54 |
| [0.50, 0.70) | 8498 | 0.567 | 0.569 | +0.34 |
| [0.70, 0.90) | 2782 | 0.797 | 0.777 | -2.60 |
| [0.90, 0.98) | 1457 | 0.945 | 0.949 | +0.61 |
| [0.98, 1.00) | 4723 | 0.998 | 0.998 | +0.61 |

## C. Information access and budgets — WARN

- **WARN** exact_h runs present ({'ours_v2_beta1_exacth': 40, 'sim_design_composite_v2_beta1_exacth': 40}): these read the TRUE h(x) at any design without a simulation being counted (N_S = 0 in the log). They are diagnostics with unlimited simulator access, not methods at the protocol's budget; never rank them with the others
- **WARN** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150: simulation counts differ across simulator-based methods (mean N_S: {'bope': '97.0', 'ours_v2_beta1': '59.0', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '51.6', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150: simulation counts differ across simulator-based methods (mean N_S: {'bope': '117.0', 'ours_v2_beta1': '65.1', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '62.3', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150: simulation counts differ across simulator-based methods (mean N_S: {'bope': '177.0', 'ours_v2_beta1': '107.5', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '105.2', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.3/b150: simulation counts differ across simulator-based methods (mean N_S: {'bope': '85.0', 'ours_v2_beta1': '51.7', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '35.2', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **NA** λ-invariance of methods without design comparisons: no such method was run independently at two values of λ in this directory
- **PASS** per-run information access, counts and budgets: 0 violation(s) in 280 runs
- **PASS** initial designs identical across methods (and λ) for the same problem/dimension/seed: 40/40 (problem, seed) cells consistent

**Query counts per task and method (mean [min–max] over seeds)**

| task | method | runs | N_S | N_O | N_D |
| --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | bope | 10 | 97.0 [97–97] | 150.0 [150–150] | 0.0 [0–0] |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | ours_v2_beta1 | 10 | 59.0 [37–97] | 11.2 [2–80] | 138.8 [70–148] |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 4.7 [3–9] | 145.3 [141–147] |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | pbo_eubo | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 51.6 [33–97] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | bope | 10 | 117.0 [117–117] | 150.0 [150–150] | 0.0 [0–0] |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | ours_v2_beta1 | 10 | 65.1 [50–101] | 13.0 [3–58] | 137.0 [92–147] |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 9.6 [4–27] | 140.4 [123–146] |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | pbo_eubo | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 62.3 [49–117] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | bope | 10 | 177.0 [177–177] | 150.0 [150–150] | 0.0 [0–0] |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | ours_v2_beta1 | 10 | 107.5 [102–116] | 13.5 [3–30] | 136.5 [120–147] |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 11.8 [3–20] | 138.2 [130–147] |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | pbo_eubo | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 105.2 [102–108] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | bope | 10 | 85.0 [85–85] | 150.0 [150–150] | 0.0 [0–0] |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | ours_v2_beta1 | 10 | 51.7 [24–85] | 5.6 [1–30] | 144.4 [120–149] |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 4.0 [0–27] | 146.0 [123–150] |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | pbo_eubo | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 35.2 [21–85] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |

## D. Completeness, balance, mixtures — WARN

- **WARN** mixed engines in one directory: {'pilot': ['bope', 'pbo_eubo'], 'v2': ['ours_v2_beta1', 'ours_v2_beta1_exacth', 'pbo_v2_beta1', 'sim_design_composite_v2_beta1', 'sim_design_composite_v2_beta1_exacth']}
- **PASS** 280/280 logs have the full checkpoint sequence
- **PASS** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150: 7 methods, identical seed set (10 seeds) for all
- **PASS** RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150: 7 methods, identical seed set (10 seeds) for all
- **PASS** RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150: 7 methods, identical seed set (10 seeds) for all
- **PASS** RE37/chebyshev/held_back/lam=1/native/err=0.3/b150: 7 methods, identical seed set (10 seeds) for all
- **PASS** all 280 runs of the task list (lines for this directory) have a log
- **PASS** library versions: 1 distinct set(s)
- **PASS** one thread count (1) for all runs
- **PASS** one code version for all logs: 584c521550c7dbea (written over 43 min)

**Seeds present per task and method**

| task | method | n | seeds | missing vs union |
| --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |

## E. Model health — WARN

- **WARN** RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150: amplitude shrinkage at the final checkpoint for 2 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.41; pbo_v2_beta1: slope_U = 0.42
- **WARN** RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150: amplitude shrinkage at the final checkpoint for 1 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.44
- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.3/b150: amplitude shrinkage at the final checkpoint for 6 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.31; ours_v2_beta1: slope_U = 0.45, slope_gh = 0.36, slope_a = 0.47; ours_v2_beta1_exacth: slope_U = 0.49, slope_gh = 0.41; pbo_v2_beta1: slope_U = 0.23; sim_design_composite_v2_beta1: slope_U = 0.40, slope_gh = 0.27, slope_a = 0.40; sim_design_composite_v2_beta1_exacth: slope_U = 0.37, slope_gh = 0.29, slope_a = 0.36
- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.3/b150: ours_v2_beta1_exacth and sim_design_composite_v2_beta1_exacth have identical comparison sequences in 3/10 seeds and identical recommendations at every checkpoint in 3/10 — the two settings do not differ in effect
- **NA** hyperparameter bounds/priors are not logged: pile-up at the directory-wide extreme is used as a proxy for 'at bound'
- **NA** identical-queries-across-λ: only one λ per method in this directory
- **NA** fields absent from the logs that would make model-health checks direct: `hyperparameters` (kernel hyperparameters after every fit, with their bounds/priors); `fit_log` (per-fit convergence flag, iterations, gradient norm); `env` (OMP/MKL thread env, hostname, device)
- **INFO** identical-trajectory test across methods done for every method pair with common seeds
- **PASS** non-finite values: 0 log(s) affected

**Fit status (as logged)**

| method | runs | non-converged fits / run | per human comparison | fit exceptions | other events |
| --- | --- | --- | --- | --- | --- |
| bope | 40 | 0.0 | 0.00 | 0 | – |
| ours_v2_beta1 | 40 | 2.6 | 0.02 | 0 | – |
| ours_v2_beta1_exacth | 40 | 2.5 | 0.02 | 0 | – |
| pbo_eubo | 40 | 2.9 | 0.02 | 0 | – |
| pbo_v2_beta1 | 40 | 0.2 | 0.00 | 0 | – |
| sim_design_composite_v2_beta1 | 40 | 3.8 | 0.03 | 0 | – |
| sim_design_composite_v2_beta1_exacth | 40 | 3.5 | 0.02 | 0 | – |

**Logged hyperparameters (checkpoint diagnostics); pile-up = share within 1 % of the directory-wide min / max**

| hyperparameter | method | n values | min | median | max | at min | at max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ls_a | ours_v2_beta1 | 12600 | 0.054 | 2.331 | 13.218 | 0 % | 0 % |
| ls_a | ours_v2_beta1_exacth | 12600 | 0.025 | 2.094 | 21.350 | 0 % | 0 % |
| ls_a | pbo_v2_beta1 | 12600 | 0.063 | 2.446 | 10.701 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_beta1 | 12600 | 0.103 | 2.484 | 12.357 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_beta1_exacth | 12600 | 0.181 | 2.486 | 19.234 | 0 % | 0 % |
| rho | ours_v2_beta1 | 600 | 0.458 | 2.986 | 111.478 | 0 % | 0 % |
| rho | ours_v2_beta1_exacth | 600 | 0.284 | 2.089 | 135.545 | 0 % | 0 % |
| rho | sim_design_composite_v2_beta1 | 600 | 0.418 | 2.718 | 99.238 | 0 % | 0 % |
| rho | sim_design_composite_v2_beta1_exacth | 600 | 0.332 | 2.323 | 25.788 | 0 % | 0 % |
| s2 | ours_v2_beta1 | 600 | 2.627 | 18.601 | 838.414 | 0 % | 0 % |
| s2 | ours_v2_beta1_exacth | 600 | 1.697 | 21.318 | 1000.000 | 0 % | 1 % |
| s2 | pbo_v2_beta1 | 600 | 3.679 | 24.093 | 1000.000 | 0 % | 0 % |
| s2 | sim_design_composite_v2_beta1 | 600 | 2.149 | 15.522 | 1000.000 | 0 % | 1 % |
| s2 | sim_design_composite_v2_beta1_exacth | 600 | 2.197 | 15.226 | 1000.000 | 0 % | 0 % |

**Logged model diagnostics at the final checkpoint (mean over seeds; computed by pmpbo, not re-derived)**

| task | method | slope Û | slope ĝĥ | slope â | corr â | corr Û | corr ĝĥ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | bope | – | 0.41 | – | – | 0.30 | 0.69 |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | ours_v2_beta1 | 1.31 | 0.77 | 1.41 | 0.86 | 0.85 | 0.77 |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | ours_v2_beta1_exacth | 1.03 | 0.89 | 1.01 | 0.86 | 0.86 | 0.85 |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | pbo_eubo | – | – | – | – | 0.46 | – |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | pbo_v2_beta1 | 0.42 | – | – | – | 0.75 | – |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | sim_design_composite_v2_beta1 | 1.01 | 0.66 | 1.03 | 0.84 | 0.84 | 0.76 |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 0.81 | 0.52 | 0.82 | 0.88 | 0.90 | 0.79 |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | bope | – | 0.44 | – | – | 0.19 | 0.58 |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | ours_v2_beta1 | 1.56 | 0.87 | 1.66 | 0.84 | 0.82 | 0.83 |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | ours_v2_beta1_exacth | 1.36 | 0.97 | 1.39 | 0.86 | 0.86 | 0.90 |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | pbo_eubo | – | – | – | – | 0.27 | – |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | pbo_v2_beta1 | 0.58 | – | – | – | 0.78 | – |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | sim_design_composite_v2_beta1 | 1.10 | 0.76 | 1.13 | 0.85 | 0.85 | 0.79 |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 1.18 | 0.83 | 1.16 | 0.82 | 0.83 | 0.82 |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | bope | – | 0.79 | – | – | 0.19 | 0.82 |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | ours_v2_beta1 | 0.75 | 0.85 | 0.74 | 0.83 | 0.83 | 0.93 |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | ours_v2_beta1_exacth | 0.54 | 1.03 | 0.50 | 0.62 | 0.60 | 0.89 |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | pbo_eubo | – | – | – | – | 0.14 | – |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | pbo_v2_beta1 | 0.55 | – | – | – | 0.85 | – |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | 0.78 | 0.56 | 0.79 | 0.85 | 0.82 | 0.72 |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 0.88 | 0.51 | 0.88 | 0.86 | 0.86 | 0.78 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | bope | – | 0.31 | – | – | 0.49 | 0.70 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | ours_v2_beta1 | 0.45 | 0.36 | 0.47 | 0.76 | 0.82 | 0.82 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | ours_v2_beta1_exacth | 0.49 | 0.41 | 0.50 | 0.81 | 0.87 | 0.86 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | pbo_eubo | – | – | – | – | 0.59 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | pbo_v2_beta1 | 0.23 | – | – | – | 0.76 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | sim_design_composite_v2_beta1 | 0.40 | 0.27 | 0.40 | 0.85 | 0.89 | 0.79 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 0.37 | 0.29 | 0.36 | 0.87 | 0.91 | 0.85 |

**Recommendations: cube corners and frozen recommendations**

| task | method | runs | final rec on exact vertex | final-rec coords exactly 0/1 | x* coords on bound | compared designs on vertex | frozen over 2nd half | never changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | bope | 10 | 0/10 | 55 % | 8/10 | – | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | ours_v2_beta1 | 10 | 0/10 | 76 % | 8/10 | 1 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0/10 | 78 % | 8/10 | 1 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | pbo_eubo | 10 | 2/10 | 82 % | 8/10 | 14 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | pbo_v2_beta1 | 10 | 1/10 | 76 % | 8/10 | 1 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0/10 | 73 % | 8/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0/10 | 79 % | 8/10 | 1 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | bope | 10 | 0/10 | 64 % | 12/20 | – | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | ours_v2_beta1 | 10 | 0/10 | 79 % | 12/20 | 1 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0/10 | 76 % | 12/20 | 1 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | pbo_eubo | 10 | 0/10 | 55 % | 12/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | pbo_v2_beta1 | 10 | 0/10 | 73 % | 12/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0/10 | 76 % | 12/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0/10 | 73 % | 12/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | bope | 10 | 0/10 | 65 % | 33/50 | – | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | ours_v2_beta1 | 10 | 0/10 | 55 % | 33/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0/10 | 55 % | 33/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | pbo_eubo | 10 | 0/10 | 40 % | 33/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | pbo_v2_beta1 | 10 | 0/10 | 46 % | 33/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0/10 | 48 % | 33/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0/10 | 54 % | 33/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | bope | 10 | 0/10 | 57 % | 3/4 | – | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | ours_v2_beta1 | 10 | 0/10 | 72 % | 3/4 | 1 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0/10 | 75 % | 3/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | pbo_eubo | 10 | 3/10 | 80 % | 3/4 | 51 % | 30 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | pbo_v2_beta1 | 10 | 1/10 | 78 % | 3/4 | 8 % | 10 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0/10 | 75 % | 3/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0/10 | 75 % | 3/4 | 0 % | 0 % | 0 % |

**Methods sharing a prefix of identical comparisons (same seed); expected when they share a code path and schedule**

| task | method 1 | method 2 | seeds | mean identical prefix (comparisons) | fully identical | identical recommendations |
| --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | sim_design_composite_v2_beta1_exacth | 10 | 1.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 10.8 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | ours_v2_beta1_exacth | sim_design_composite_v2_beta1 | 10 | 1.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | ours_v2_beta1_exacth | sim_design_composite_v2_beta1_exacth | 10 | 51.9 | 3 | 3 |
| RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 | sim_design_composite_v2_beta1 | sim_design_composite_v2_beta1_exacth | 10 | 1.0 | 0 | 0 |

## F. Determinism (reruns) — NA

- **NA** determinism not checked in this invocation (use --rerun K --code-dir DIR)

## G. Statistics (independent recomputation) — WARN

- **WARN** 4 different tasks in this directory share λ = 1 (RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150; RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150; RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150; RE37/chebyshev/held_back/lam=1/native/err=0.3/b150): a summary or figure keyed by (λ, method) would overwrite or pool runs of different tasks — check the project's summary with --diff-summary
- **NA** no project summary given (--diff-summary FILE): the audit's tables were not diffed against the project's
- **INFO** statistics written to reports/v2E/v2_E5_heldback_stats.csv (one row per task × method × checkpoint, and per method pair)
- **PASS** independent statistics computed per task for 4 task(s); nothing is pooled across tasks; paired differences use the seed intersection

**RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @50 | @100 | final @150 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1887 ± 0.0148 | 0.2005 ± 0.0182 | 0.1910 ± 0.0141 | 11.61 | 0.1983 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0146 ± 0.0021 | 0.0077 ± 0.0019 | 0.0077 ± 0.0016 | 0.47 | 0.0066 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0286 ± 0.0066 | 0.0127 ± 0.0024 | 0.0098 ± 0.0028 | 0.60 | 0.0073 |
| pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0415 ± 0.0095 | 0.0347 ± 0.0073 | 0.0272 ± 0.0070 | 1.65 | 0.0173 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0266 ± 0.0085 | 0.0077 ± 0.0021 | 0.0081 ± 0.0023 | 0.49 | 0.0054 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0292 ± 0.0057 | 0.0071 ± 0.0021 | 0.0062 ± 0.0015 | 0.38 | 0.0047 |
| sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0237 ± 0.0087 | 0.0062 ± 0.0015 | 0.0059 ± 0.0016 | 0.36 | 0.0045 |

**RE37/chebyshev/held_back/lam=1/lift10/err=0.3/b150 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.1833 ± 0.0133 | +11.15 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.1812 ± 0.0148 | +11.02 | 0/10 |
| bope − pbo_eubo | 10 | +0.1638 ± 0.0139 | +9.96 | 0/10 |
| bope − pbo_v2_beta1 | 10 | +0.1829 ± 0.0150 | +11.12 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.1848 ± 0.0135 | +11.24 | 0/10 |
| bope − sim_design_composite_v2_beta1_exacth | 10 | +0.1851 ± 0.0133 | +11.25 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | -0.0022 ± 0.0024 | -0.13 | 4/10 |
| ours_v2_beta1 − pbo_eubo | 10 | -0.0195 ± 0.0076 | -1.19 | 8/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | -0.0005 ± 0.0025 | -0.03 | 5/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0015 ± 0.0013 | +0.09 | 4/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0017 ± 0.0022 | +0.11 | 3/10 |
| ours_v2_beta1_exacth − pbo_eubo | 10 | -0.0174 ± 0.0076 | -1.06 | 8/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | +0.0017 ± 0.0028 | +0.10 | 6/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | +0.0036 ± 0.0022 | +0.22 | 2/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 10 | +0.0039 ± 0.0032 | +0.24 | 3/10 |
| pbo_eubo − pbo_v2_beta1 | 10 | +0.0191 ± 0.0085 | +1.16 | 2/10 |
| pbo_eubo − sim_design_composite_v2_beta1 | 10 | +0.0210 ± 0.0071 | +1.28 | 2/10 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 10 | +0.0213 ± 0.0065 | +1.29 | 1/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0019 ± 0.0028 | +0.12 | 5/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0022 ± 0.0031 | +0.13 | 5/10 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0003 ± 0.0015 | +0.02 | 4/10 |

**RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @50 | @100 | final @150 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.2561 ± 0.0196 | 0.2367 ± 0.0147 | 0.2370 ± 0.0131 | 14.41 | 0.2418 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0488 ± 0.0122 | 0.0214 ± 0.0049 | 0.0218 ± 0.0050 | 1.33 | 0.0186 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0763 ± 0.0160 | 0.0228 ± 0.0052 | 0.0267 ± 0.0067 | 1.63 | 0.0220 |
| pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0791 ± 0.0147 | 0.0555 ± 0.0073 | 0.0495 ± 0.0071 | 3.01 | 0.0469 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0708 ± 0.0146 | 0.0281 ± 0.0090 | 0.0243 ± 0.0077 | 1.48 | 0.0154 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0407 ± 0.0084 | 0.0213 ± 0.0043 | 0.0162 ± 0.0042 | 0.99 | 0.0095 |
| sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0409 ± 0.0092 | 0.0240 ± 0.0040 | 0.0298 ± 0.0089 | 1.81 | 0.0239 |

**RE37/chebyshev/held_back/lam=1/lift20/err=0.3/b150 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.2152 ± 0.0164 | +13.08 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.2102 ± 0.0133 | +12.78 | 0/10 |
| bope − pbo_eubo | 10 | +0.1875 ± 0.0177 | +11.40 | 0/10 |
| bope − pbo_v2_beta1 | 10 | +0.2127 ± 0.0162 | +12.93 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.2207 ± 0.0147 | +13.42 | 0/10 |
| bope − sim_design_composite_v2_beta1_exacth | 10 | +0.2072 ± 0.0159 | +12.60 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | -0.0050 ± 0.0085 | -0.30 | 5/10 |
| ours_v2_beta1 − pbo_eubo | 10 | -0.0277 ± 0.0087 | -1.68 | 8/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | -0.0025 ± 0.0092 | -0.15 | 5/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0056 ± 0.0045 | +0.34 | 3/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0080 ± 0.0094 | -0.49 | 5/10 |
| ours_v2_beta1_exacth − pbo_eubo | 10 | -0.0227 ± 0.0076 | -1.38 | 8/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | +0.0024 ± 0.0121 | +0.15 | 6/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | +0.0105 ± 0.0073 | +0.64 | 3/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 10 | -0.0030 ± 0.0063 | -0.18 | 7/10 |
| pbo_eubo − pbo_v2_beta1 | 10 | +0.0252 ± 0.0122 | +1.53 | 3/10 |
| pbo_eubo − sim_design_composite_v2_beta1 | 10 | +0.0332 ± 0.0076 | +2.02 | 2/10 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 10 | +0.0197 ± 0.0085 | +1.20 | 3/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0081 ± 0.0073 | +0.49 | 5/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0055 ± 0.0124 | -0.33 | 6/10 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0135 ± 0.0074 | -0.82 | 7/10 |

**RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @50 | @100 | final @150 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.2408 ± 0.0173 | 0.2249 ± 0.0120 | 0.2240 ± 0.0140 | 13.62 | 0.2234 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1470 ± 0.0190 | 0.0538 ± 0.0055 | 0.0441 ± 0.0053 | 2.68 | 0.0440 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1554 ± 0.0109 | 0.0735 ± 0.0158 | 0.0566 ± 0.0143 | 3.44 | 0.0430 |
| pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1434 ± 0.0209 | 0.1262 ± 0.0185 | 0.1131 ± 0.0145 | 6.87 | 0.0977 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1444 ± 0.0132 | 0.0778 ± 0.0095 | 0.0724 ± 0.0104 | 4.40 | 0.0629 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1127 ± 0.0110 | 0.0562 ± 0.0034 | 0.0551 ± 0.0059 | 3.35 | 0.0577 |
| sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1495 ± 0.0143 | 0.0793 ± 0.0107 | 0.0680 ± 0.0117 | 4.14 | 0.0650 |

**RE37/chebyshev/held_back/lam=1/lift50/err=0.3/b150 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.1799 ± 0.0167 | +10.94 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.1675 ± 0.0141 | +10.18 | 0/10 |
| bope − pbo_eubo | 10 | +0.1110 ± 0.0204 | +6.75 | 0/10 |
| bope − pbo_v2_beta1 | 10 | +0.1517 ± 0.0199 | +9.22 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.1689 ± 0.0148 | +10.27 | 0/10 |
| bope − sim_design_composite_v2_beta1_exacth | 10 | +0.1560 ± 0.0195 | +9.49 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | -0.0125 ± 0.0170 | -0.76 | 6/10 |
| ours_v2_beta1 − pbo_eubo | 10 | -0.0690 ± 0.0143 | -4.19 | 10/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | -0.0283 ± 0.0129 | -1.72 | 8/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0110 ± 0.0070 | -0.67 | 7/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0239 ± 0.0108 | -1.45 | 8/10 |
| ours_v2_beta1_exacth − pbo_eubo | 10 | -0.0565 ± 0.0238 | -3.43 | 9/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | -0.0158 ± 0.0181 | -0.96 | 9/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | +0.0014 ± 0.0132 | +0.09 | 8/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 10 | -0.0114 ± 0.0184 | -0.70 | 9/10 |
| pbo_eubo − pbo_v2_beta1 | 10 | +0.0407 ± 0.0157 | +2.47 | 2/10 |
| pbo_eubo − sim_design_composite_v2_beta1 | 10 | +0.0579 ± 0.0134 | +3.52 | 0/10 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 10 | +0.0450 ± 0.0200 | +2.74 | 2/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0172 ± 0.0107 | +1.05 | 4/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0044 ± 0.0161 | +0.26 | 6/10 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0129 ± 0.0111 | -0.78 | 7/10 |

**RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @50 | @100 | final @150 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0987 ± 0.0020 | 0.0990 ± 0.0015 | 0.0995 ± 0.0015 | 6.05 | 0.1008 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0020 ± 0.0006 | 0.0011 ± 0.0005 | 0.0009 ± 0.0005 | 0.06 | 0.0003 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0012 ± 0.0008 | 0.0005 ± 0.0001 | 0.0004 ± 0.0001 | 0.02 | 0.0002 |
| pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0146 ± 0.0042 | 0.0101 ± 0.0037 | 0.0101 ± 0.0037 | 0.62 | 0.0025 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0068 ± 0.0041 | 0.0043 ± 0.0027 | 0.0028 ± 0.0025 | 0.17 | 0.0002 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0010 ± 0.0007 | 0.0005 ± 0.0002 | 0.0003 ± 0.0001 | 0.02 | 0.0002 |
| sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0018 ± 0.0012 | 0.0013 ± 0.0011 | 0.0002 ± 0.0001 | 0.01 | 0.0001 |

**RE37/chebyshev/held_back/lam=1/native/err=0.3/b150 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.0986 ± 0.0015 | +6.00 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.0992 ± 0.0014 | +6.03 | 0/10 |
| bope − pbo_eubo | 10 | +0.0894 ± 0.0038 | +5.44 | 0/10 |
| bope − pbo_v2_beta1 | 10 | +0.0967 ± 0.0027 | +5.88 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.0993 ± 0.0015 | +6.04 | 0/10 |
| bope − sim_design_composite_v2_beta1_exacth | 10 | +0.0994 ± 0.0015 | +6.04 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | +0.0006 ± 0.0005 | +0.03 | 3/10 |
| ours_v2_beta1 − pbo_eubo | 10 | -0.0092 ± 0.0037 | -0.56 | 8/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | -0.0019 ± 0.0021 | -0.12 | 7/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0006 ± 0.0005 | +0.04 | 4/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0008 ± 0.0005 | +0.05 | 3/10 |
| ours_v2_beta1_exacth − pbo_eubo | 10 | -0.0098 ± 0.0036 | -0.60 | 10/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | -0.0025 ± 0.0025 | -0.15 | 6/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | +0.0001 ± 0.0002 | +0.01 | 6/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 10 | +0.0002 ± 0.0001 | +0.01 | 2/10 |
| pbo_eubo − pbo_v2_beta1 | 10 | +0.0073 ± 0.0050 | +0.45 | 2/10 |
| pbo_eubo − sim_design_composite_v2_beta1 | 10 | +0.0099 ± 0.0037 | +0.60 | 2/10 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 10 | +0.0100 ± 0.0037 | +0.61 | 0/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0025 ± 0.0025 | +0.15 | 5/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0027 ± 0.0025 | +0.16 | 4/10 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0001 ± 0.0001 | +0.01 | 3/10 |

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
