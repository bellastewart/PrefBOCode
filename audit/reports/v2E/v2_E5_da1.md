# Audit report — /pscratch/sd/i/istewart/prefbo_runs/v2_E5_da1

Generated 2026-11-30 15:25 by `audit/audit.py` (audit seed 20261130). Logs: 280 runs, 4 task(s). Code dir: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521` (snapshot bdad7f6e3f9c). Wall time 25 s.

## Verdict: **WARN**

| check | status | FAIL | CANNOT AUDIT | WARN | not checkable |
| --- | --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | WARN | 0 | 0 | 8 | 4 |
| B. Simulated human (calibration, orientation, dependence, query quality) | WARN | 0 | 0 | 13 | 0 |
| C. Information access and budgets | WARN | 0 | 0 | 5 | 1 |
| D. Completeness, balance, mixtures | WARN | 0 | 0 | 1 | 0 |
| E. Model health | WARN | 0 | 0 | 5 | 3 |
| F. Determinism (reruns) | NA | 0 | 0 | 0 | 1 |
| G. Statistics (independent recomputation) | WARN | 0 | 0 | 1 | 1 |
| H. Metamorphic tests on the code | NA | 0 | 0 | 0 | 1 |

## A. Ground truth (U, regret, optimum, reference levels) — WARN

- **WARN** RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150: boundary optimum — 6/10 coordinates of x* on a bound; best cube corner has regret 6.3 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1033, centre 0.1406, BOPE floor 0.4852)
  - bope (0.4707, n = 10): centre, best of 97 random, best corner
- **WARN** RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150: boundary optimum — 14/20 coordinates of x* on a bound; best cube corner has regret 6.2 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1015, centre 0.1424, BOPE floor 0.4871)
  - bope (0.3984, n = 10): centre, best of 117 random, best corner
- **WARN** RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150: boundary optimum — 36/50 coordinates of x* on a bound; best cube corner has regret 6.1 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1005, centre 0.1431, BOPE floor 0.4877)
  - bope (0.4547, n = 10): centre, best of 177 random, best corner
- **WARN** RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150: boundary optimum — 2/4 coordinates of x* on a bound; best cube corner has regret 14.3 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.2347, centre 0.0991, BOPE floor 0.4437)
  - bope (0.4157, n = 10): centre, best of 85 random, best corner
- **NA** the lift matrix is not in the logs (field to add: `lift_matrix`)
- **NA** RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **INFO** recomputed: U at 4200 recommendations (max |diff| 2.2e-16), 4200 regrets (max 2.2e-16), 10049 simulation outputs (max 3.3e-16), 0 oracle values (max 0.0e+00)
- **PASS** RE37: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150: logged c_a equals the audit's recomputation (0.5575350567)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 2.2e-16)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.1e-16)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150: the code's lift matrix (4 x 10) satisfies its written definition (disjoint supports, variable j in group j, group sizes within one, rows sum to one, weight ratio ≤ 3)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = 0.00e+00)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150: logged u_opt agrees with the audit's own optimum (audit − log = 5.55e-17 = 3.4e-15 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150: reference levels written in the logs (`refs`: BOPE floor 0.48524, best corner 0.10325) agree with the audit's (0.48524, 0.10325) (lifted: floor is set-valued; logged 0.4852, audit's representative 0.4852)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150: logged c_a equals the audit's recomputation (0.5575350567)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 2.2e-16)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.1e-16)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150: the code's lift matrix (4 x 20) satisfies its written definition (disjoint supports, variable j in group j, group sizes within one, rows sum to one, weight ratio ≤ 3)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = 0.00e+00)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150: logged u_opt agrees with the audit's own optimum (audit − log = 0.00e+00 = 0.0e+00 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150: reference levels written in the logs (`refs`: BOPE floor 0.52019, best corner 0.10155) agree with the audit's (0.48707, 0.10154) (lifted: floor is set-valued; logged 0.5202, audit's representative 0.4871) (best corner is a search bound at this dimension: logged 0.1015, audit 0.1015; the audit found a better vertex)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150: logged c_a equals the audit's recomputation (0.5575350567)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 2.2e-16)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.1e-16)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150: the code's lift matrix (4 x 50) satisfies its written definition (disjoint supports, variable j in group j, group sizes within one, rows sum to one, weight ratio ≤ 3)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = -2.78e-17)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150: logged u_opt agrees with the audit's own optimum (audit − log = 0.00e+00 = 0.0e+00 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150: reference levels written in the logs (`refs`: BOPE floor 0.48773, best corner 0.10053) agree with the audit's (0.48773, 0.10049) (lifted: floor is set-valued; logged 0.4877, audit's representative 0.4877) (best corner is a search bound at this dimension: logged 0.1005, audit 0.1005; the audit found a better vertex)
- **PASS** RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150: logged c_a equals the audit's recomputation (0.5575350567)
- **PASS** RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 2.2e-16)
- **PASS** RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.1e-16)
- **PASS** RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = 0.00e+00)
- **PASS** RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150: logged u_opt agrees with the audit's own optimum (audit − log = 2.78e-17 = 1.7e-15 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150: reference levels written in the logs (`refs`: BOPE floor 0.4437, best corner 0.23467) agree with the audit's (0.44370, 0.23467)

**Reference levels per task (regret in U units and in noise scales s; all from the audit's own optimum)**

| task | s | sd(U)/s | BT error, random pairs | x* coords on bound | BOPE floor | best corner | centre |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | 0.01644 | 9.1 | 5.7 % | 6/10 | 0.4852 (29.5 s) (set-valued argmax; group-constant representative) | 0.1033 (6.3 s) | 0.1406 (9 s) |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | 0.01644 | 9.1 | 6.2 % | 14/20 | 0.4871 (29.6 s) (set-valued argmax; group-constant representative) | 0.1015 (6.2 s) (upper bound) | 0.1424 (9 s) |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | 0.01644 | 9.2 | 6.9 % | 36/50 | 0.4877 (29.7 s) (set-valued argmax; group-constant representative) | 0.1005 (6.1 s) (upper bound) | 0.1431 (9 s) |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | 0.01644 | 9.6 | 5.3 % | 2/4 | 0.4437 (27.0 s) | 0.2347 (14.3 s) | 0.0991 (6 s) |

**Methods against the reference levels (design count N = N_S + 2 N_D; 'seeds below' = seeds whose final regret is below the level)**

| task | method | seeds | mean final regret | N | E[best of N random] | seeds below best corner | seeds below BOPE floor | levels NOT beaten in mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | bope | 10 | 0.4707 | 97 | 0.0637 | 0/10 | 3/10 | centre, best of 97 random, best corner |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1 | 10 | 0.0080 | 318 | 0.0499 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0059 | 292 | 0.0508 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | pbo_eubo | 10 | 0.0236 | 300 | 0.0505 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0075 | 300 | 0.0505 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0.0050 | 355 | 0.0488 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0141 | 300 | 0.0505 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | bope | 10 | 0.3984 | 117 | 0.0714 | 1/10 | 6/10 | centre, best of 117 random, best corner |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | 10 | 0.0181 | 351 | 0.0622 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0223 | 287 | 0.0637 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | pbo_eubo | 10 | 0.0509 | 300 | 0.0634 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0272 | 300 | 0.0634 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0.0243 | 360 | 0.0620 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0254 | 300 | 0.0634 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | bope | 10 | 0.4547 | 177 | 0.0775 | 0/10 | 3/10 | centre, best of 177 random, best corner |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | 10 | 0.0518 | 392 | 0.0733 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0526 | 291 | 0.0748 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | pbo_eubo | 10 | 0.0741 | 300 | 0.0747 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0660 | 300 | 0.0747 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0.0581 | 405 | 0.0731 | 8/10 | 10/10 | – |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0409 | 300 | 0.0747 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | bope | 10 | 0.4157 | 85 | 0.0400 | 0/10 | 6/10 | centre, best of 85 random, best corner |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | ours_v2_beta1 | 10 | 0.0031 | 352 | 0.0241 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0059 | 289 | 0.0258 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | pbo_eubo | 10 | 0.0127 | 300 | 0.0255 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0011 | 300 | 0.0255 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0.0027 | 340 | 0.0244 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0018 | 300 | 0.0255 | 10/10 | 10/10 | – |

## B. Simulated human (calibration, orientation, dependence, query quality) — WARN

- **WARN** RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150: ours_v2_beta1_exacth [D] 22 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150: pbo_v2_beta1 [D] 21 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150: sim_design_composite_v2_beta1 [D] 25 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150: sim_design_composite_v2_beta1_exacth [D] 22 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150: ours_v2_beta1 [D] 33 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150: ours_v2_beta1_exacth [D] 41 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150: pbo_v2_beta1 [D] 33 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150: sim_design_composite_v2_beta1 [D] 33 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150: sim_design_composite_v2_beta1_exacth [D] 34 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150: for 4 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 87 % (median |gap| 15.4 s); ours_v2_beta1 [O] 97 % (median |gap| 8.3 s); ours_v2_beta1_exacth [O] 74 % (median |gap| 8.0 s); pbo_eubo [D] 62 % (median |gap| 6.5 s)
- **WARN** RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 89 % (median |gap| 15.5 s); ours_v2_beta1 [O] 73 % (median |gap| 4.9 s); ours_v2_beta1_exacth [O] 55 % (median |gap| 3.4 s)
- **WARN** RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 85 % (median |gap| 13.9 s); ours_v2_beta1 [O] 56 % (median |gap| 3.4 s); ours_v2_beta1_exacth [O] 53 % (median |gap| 3.1 s)
- **WARN** RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150: for 4 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 86 % (median |gap| 14.0 s); ours_v2_beta1 [O] 89 % (median |gap| 7.5 s); ours_v2_beta1_exacth [O] 93 % (median |gap| 10.6 s); pbo_eubo [D] 82 % (median |gap| 17.8 s)
- PASS × 38 (e.g. RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150: bope [O] n = 1500: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.31, agreement 0.963 vs expected 0.961, scale multiplier 1.11))
- **PASS** all O-comparisons pooled (n = 6483, 1500 independent human draws (seed × comparison index) shared across runs): cluster-robust z = -0.53, p = 0.596 (naive z assuming independent runs: -0.61)
- **PASS** all D-comparisons pooled (n = 35517, 1500 independent human draws (seed × comparison index) shared across runs): cluster-robust z = +0.20, p = 0.842 (naive z assuming independent runs: +0.79)

**Simulated human: calibration, orientation, dependence (per task, method, query type)**

| task | method | type | n | observed P(first) | expected | z | agreement with true order (obs / exp) | fitted 1/s multiplier | dependence on a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | bope | O | 1500 | 0.508 | 0.507 | +0.31 (z) | 0.963 / 0.961 | 1.11 (p=0.48) | weight of a: -0.01 (should be 0; LR p = 0.36; logL(g) − logL(g + a) = +6914.9) |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1 | D | 1383 | 0.513 | 0.509 | +0.29 (z) | 0.670 / 0.681 | 0.86 (p=0.073) | weight of a: 1.05 (should be 1; LR p = 0.53; logL(U) − logL(g∘h only) = +329.9) |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1 | O | 117 | 0.487 | 0.481 | +0.86 (MC) | 0.983 / 0.992 | 0.83 (p=0.6) | weight of a: -0.17 (should be 0; LR p = 0.028; logL(g) − logL(g + a) = +185.6) |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1_exacth | D | 1458 | 0.508 | 0.509 | -0.13 (z) | 0.657 / 0.663 | 1.09 (p=0.32) | weight of a: 0.90 (should be 1; LR p = 0.12; logL(U) − logL(g∘h only) = +321.6) |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1_exacth | O | 42 | 0.476 | 0.482 | -0.19 (MC) | 0.952 / 0.948 | 0.94 (p=0.9) | weight of a: -0.01 (should be 0; LR p = 0.87; logL(g) − logL(g + a) = +140.2) |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | pbo_eubo | D | 1500 | 0.490 | 0.493 | -0.48 (z) | 0.885 / 0.885 | 1.04 (p=0.63) | weight of a: 0.98 (should be 1; LR p = 0.87; logL(U) − logL(g∘h only) = +129.9) |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 0.489 | 0.494 | -0.49 (z) | 0.677 / 0.685 | 0.96 (p=0.59) | weight of a: 1.09 (should be 1; LR p = 0.27; logL(U) − logL(g∘h only) = +313.3) |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 0.497 | 0.496 | +0.09 (z) | 0.687 / 0.677 | 1.04 (p=0.61) | weight of a: 0.98 (should be 1; LR p = 0.77; logL(U) − logL(g∘h only) = +443.4) |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 0.509 | 0.509 | +0.07 (z) | 0.698 / 0.692 | 1.03 (p=0.71) | weight of a: 1.03 (should be 1; LR p = 0.57; logL(U) − logL(g∘h only) = +448.6) |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | bope | O | 1500 | 0.496 | 0.497 | -0.40 (z) | 0.972 / 0.969 | 1.45 (p=0.02) | weight of a: -0.00 (should be 0; LR p = 0.78; logL(g) − logL(g + a) = +6379.8) |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | D | 1448 | 0.506 | 0.496 | +0.93 (z) | 0.670 / 0.677 | 1.00 (p=0.96) | weight of a: 0.99 (should be 1; LR p = 0.93; logL(U) − logL(g∘h only) = +375.7) |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | O | 52 | 0.500 | 0.510 | -0.33 (MC) | 0.981 / 0.934 | 4.06 (p=0.041) | weight of a: 0.01 (should be 0; LR p = 0.86; logL(g) − logL(g + a) = +294.8) |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1_exacth | D | 1435 | 0.500 | 0.495 | +0.44 (z) | 0.673 / 0.689 | 0.98 (p=0.76) | weight of a: 1.12 (should be 1; LR p = 0.09; logL(U) − logL(g∘h only) = +423.7) |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1_exacth | O | 65 | 0.446 | 0.507 | -1.77 (MC) | 0.877 / 0.895 | 1.12 (p=0.71) | weight of a: -0.01 (should be 0; LR p = 0.86; logL(g) − logL(g + a) = +219.4) |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | pbo_eubo | D | 1500 | 0.489 | 0.491 | -0.23 (z) | 0.848 / 0.851 | 1.03 (p=0.62) | weight of a: 1.05 (should be 1; LR p = 0.62; logL(U) − logL(g∘h only) = +178.9) |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 0.499 | 0.505 | -0.58 (z) | 0.703 / 0.692 | 1.06 (p=0.45) | weight of a: 1.18 (should be 1; LR p = 0.072; logL(U) − logL(g∘h only) = +276.7) |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 0.520 | 0.500 | +1.84 (z) | 0.709 / 0.707 | 0.98 (p=0.77) | weight of a: 0.99 (should be 1; LR p = 0.9; logL(U) − logL(g∘h only) = +389.6) |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 0.502 | 0.497 | +0.43 (z) | 0.687 / 0.684 | 0.92 (p=0.29) | weight of a: 0.88 (should be 1; LR p = 0.06; logL(U) − logL(g∘h only) = +353.1) |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | bope | O | 1500 | 0.484 | 0.493 | -2.11 (z) | 0.961 / 0.960 | 0.98 (p=0.84) | weight of a: 0.01 (should be 0; LR p = 0.65; logL(g) − logL(g + a) = +8357.1) |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | D | 1436 | 0.492 | 0.492 | -0.01 (z) | 0.682 / 0.666 | 1.14 (p=0.14) | weight of a: 0.94 (should be 1; LR p = 0.46; logL(U) − logL(g∘h only) = +283.9) |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | O | 64 | 0.609 | 0.572 | +1.09 (MC) | 0.891 / 0.892 | 0.93 (p=0.76) | weight of a: 0.02 (should be 0; LR p = 0.65; logL(g) − logL(g + a) = +299.4) |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1_exacth | D | 1455 | 0.488 | 0.485 | +0.24 (z) | 0.656 / 0.666 | 0.95 (p=0.59) | weight of a: 1.04 (should be 1; LR p = 0.64; logL(U) − logL(g∘h only) = +281.4) |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1_exacth | O | 45 | 0.489 | 0.421 | +1.54 (MC) | 0.889 / 0.878 | 0.86 (p=0.58) | weight of a: 0.02 (should be 0; LR p = 0.56; logL(g) − logL(g + a) = +300.3) |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | pbo_eubo | D | 1500 | 0.482 | 0.483 | -0.05 (z) | 0.771 / 0.781 | 0.90 (p=0.11) | weight of a: 0.84 (should be 1; LR p = 0.055; logL(U) − logL(g∘h only) = +191.0) |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 0.491 | 0.502 | -0.95 (z) | 0.665 / 0.667 | 0.97 (p=0.74) | weight of a: 0.99 (should be 1; LR p = 0.91; logL(U) − logL(g∘h only) = +241.8) |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 0.498 | 0.495 | +0.28 (z) | 0.683 / 0.679 | 1.04 (p=0.64) | weight of a: 1.18 (should be 1; LR p = 0.033; logL(U) − logL(g∘h only) = +422.9) |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 0.525 | 0.509 | +1.48 (z) | 0.665 / 0.672 | 1.07 (p=0.4) | weight of a: 1.03 (should be 1; LR p = 0.67; logL(U) − logL(g∘h only) = +324.9) |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | bope | O | 1500 | 0.497 | 0.493 | +0.92 (z) | 0.956 / 0.950 | 1.11 (p=0.49) | weight of a: -0.00 (should be 0; LR p = 0.83; logL(g) − logL(g + a) = +8402.6) |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | ours_v2_beta1 | D | 1456 | 0.504 | 0.506 | -0.15 (z) | 0.633 / 0.631 | 1.07 (p=0.55) | weight of a: 0.90 (should be 1; LR p = 0.011; logL(U) − logL(g∘h only) = +500.0) |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | ours_v2_beta1 | O | 44 | 0.432 | 0.453 | -0.91 (MC) | 0.977 / 0.965 | 0.91 (p=0.88) | weight of a: -0.07 (should be 0; LR p = 0.87; logL(g) − logL(g + a) = +37.8) |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | ours_v2_beta1_exacth | D | 1446 | 0.499 | 0.497 | +0.10 (z) | 0.637 / 0.653 | 0.84 (p=0.1) | weight of a: 1.01 (should be 1; LR p = 0.76; logL(U) − logL(g∘h only) = +1144.1) |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | ours_v2_beta1_exacth | O | 54 | 0.519 | 0.539 | -1.27 (MC) | 0.981 / 0.979 | 4.40 (p=0.27) | weight of a: 0.08 (should be 0; LR p = 0.55; logL(g) − logL(g + a) = +456.3) |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | pbo_eubo | D | 1500 | 0.482 | 0.485 | -0.66 (z) | 0.941 / 0.944 | 1.12 (p=0.36) | weight of a: 0.94 (should be 1; LR p = 0.38; logL(U) − logL(g∘h only) = +299.5) |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 0.519 | 0.509 | +0.80 (z) | 0.631 / 0.628 | 1.05 (p=0.7) | weight of a: 1.00 (should be 1; LR p = 0.92; logL(U) − logL(g∘h only) = +512.6) |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 0.503 | 0.504 | -0.04 (z) | 0.621 / 0.637 | 0.96 (p=0.66) | weight of a: 0.96 (should be 1; LR p = 0.38; logL(U) − logL(g∘h only) = +505.1) |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 0.507 | 0.508 | -0.11 (z) | 0.635 / 0.630 | 1.15 (p=0.21) | weight of a: 0.99 (should be 1; LR p = 0.82; logL(U) − logL(g∘h only) = +508.8) |

**Query quality**

| task | method | type | n | foregone (|gap| > 3 s) | median |gap| / s | near-duplicate | repeated pair | comparison designs on a cube vertex |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | bope | O | 1500 | 87 % | 15.4 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1 | D | 1383 | 15 % | 0.5 | 0.0 % | 19 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1 | O | 117 | 97 % | 8.3 | 0.0 % | 20 % | – |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1_exacth | D | 1458 | 14 % | 0.4 | 0.0 % | 22 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1_exacth | O | 42 | 74 % | 8.0 | 0.0 % | 2 % | – |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | pbo_eubo | D | 1500 | 62 % | 6.5 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 16 % | 0.5 | 0.0 % | 21 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 14 % | 0.5 | 0.0 % | 25 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 20 % | 0.4 | 0.0 % | 22 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | bope | O | 1500 | 89 % | 15.5 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | D | 1448 | 13 % | 0.5 | 0.0 % | 13 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | O | 52 | 73 % | 4.9 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1_exacth | D | 1435 | 16 % | 0.5 | 0.0 % | 8 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1_exacth | O | 65 | 55 % | 3.4 | 0.0 % | 3 % | – |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | pbo_eubo | D | 1500 | 45 % | 2.5 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 14 % | 0.6 | 0.0 % | 9 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 19 % | 0.6 | 0.0 % | 11 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 15 % | 0.5 | 0.0 % | 10 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | bope | O | 1500 | 85 % | 13.9 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | D | 1436 | 14 % | 0.4 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | O | 64 | 56 % | 3.4 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1_exacth | D | 1455 | 12 % | 0.4 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1_exacth | O | 45 | 53 % | 3.1 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | pbo_eubo | D | 1500 | 28 % | 1.2 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 13 % | 0.4 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 14 % | 0.5 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 14 % | 0.4 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | bope | O | 1500 | 86 % | 14.0 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | ours_v2_beta1 | D | 1456 | 12 % | 0.2 | 0.0 % | 33 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | ours_v2_beta1 | O | 44 | 89 % | 7.5 | 0.0 % | 16 % | – |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | ours_v2_beta1_exacth | D | 1446 | 16 % | 0.3 | 0.0 % | 41 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | ours_v2_beta1_exacth | O | 54 | 93 % | 10.6 | 0.0 % | 19 % | – |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | pbo_eubo | D | 1500 | 82 % | 17.8 | 0.0 % | 0 % | 17 % |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 12 % | 0.2 | 0.0 % | 33 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 12 % | 0.2 | 0.0 % | 33 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 12 % | 0.2 | 0.0 % | 34 % | 0 % |

**Binned reliability, all O-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 2722 | 0.000 | 0.001 | +1.53 |
| [0.02, 0.10) | 159 | 0.052 | 0.031 | -1.18 |
| [0.10, 0.30) | 148 | 0.192 | 0.169 | -0.72 |
| [0.30, 0.50) | 222 | 0.415 | 0.378 | -1.11 |
| [0.50, 0.70) | 245 | 0.581 | 0.596 | +0.47 |
| [0.70, 0.90) | 134 | 0.811 | 0.806 | -0.16 |
| [0.90, 0.98) | 152 | 0.948 | 0.967 | +1.07 |
| [0.98, 1.00) | 2701 | 1.000 | 0.999 | -0.72 |

**Binned reliability, all D-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 3366 | 0.002 | 0.001 | -1.05 |
| [0.02, 0.10) | 1003 | 0.056 | 0.055 | -0.12 |
| [0.10, 0.30) | 2507 | 0.213 | 0.197 | -1.93 |
| [0.30, 0.50) | 10916 | 0.430 | 0.440 | +2.23 |
| [0.50, 0.70) | 10984 | 0.570 | 0.574 | +0.67 |
| [0.70, 0.90) | 2449 | 0.789 | 0.771 | -2.16 |
| [0.90, 0.98) | 1009 | 0.945 | 0.943 | -0.32 |
| [0.98, 1.00) | 3283 | 0.998 | 0.998 | +0.41 |

## C. Information access and budgets — WARN

- **WARN** exact_h runs present ({'ours_v2_beta1_exacth': 40, 'sim_design_composite_v2_beta1_exacth': 40}): these read the TRUE h(x) at any design without a simulation being counted (N_S = 0 in the log). They are diagnostics with unlimited simulator access, not methods at the protocol's budget; never rank them with the others
- **WARN** RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150: simulation counts differ across simulator-based methods (mean N_S: {'bope': '97.0', 'ours_v2_beta1': '41.3', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '54.9', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150: simulation counts differ across simulator-based methods (mean N_S: {'bope': '117.0', 'ours_v2_beta1': '61.6', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '60.4', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150: simulation counts differ across simulator-based methods (mean N_S: {'bope': '177.0', 'ours_v2_beta1': '105.1', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '105.4', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150: simulation counts differ across simulator-based methods (mean N_S: {'bope': '85.0', 'ours_v2_beta1': '60.5', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '39.7', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **NA** λ-invariance of methods without design comparisons: no such method was run independently at two values of λ in this directory
- **PASS** per-run information access, counts and budgets: 0 violation(s) in 280 runs
- **PASS** initial designs identical across methods (and λ) for the same problem/dimension/seed: 40/40 (problem, seed) cells consistent

**Query counts per task and method (mean [min–max] over seeds)**

| task | method | runs | N_S | N_O | N_D |
| --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | bope | 10 | 97.0 [97–97] | 150.0 [150–150] | 0.0 [0–0] |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1 | 10 | 41.3 [32–53] | 11.7 [2–80] | 138.3 [70–148] |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 4.2 [2–10] | 145.8 [140–148] |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | pbo_eubo | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 54.9 [34–97] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | bope | 10 | 117.0 [117–117] | 150.0 [150–150] | 0.0 [0–0] |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | 10 | 61.6 [48–84] | 5.2 [1–16] | 144.8 [134–149] |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 6.5 [1–19] | 143.5 [131–149] |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | pbo_eubo | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 60.4 [49–68] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | bope | 10 | 177.0 [177–177] | 150.0 [150–150] | 0.0 [0–0] |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | 10 | 105.1 [102–113] | 6.4 [1–22] | 143.6 [128–149] |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 4.5 [3–7] | 145.5 [143–147] |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | pbo_eubo | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 105.4 [102–113] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | bope | 10 | 85.0 [85–85] | 150.0 [150–150] | 0.0 [0–0] |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | ours_v2_beta1 | 10 | 60.5 [36–85] | 4.4 [1–29] | 145.6 [121–149] |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 5.4 [0–39] | 144.6 [111–150] |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | pbo_eubo | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 39.7 [20–73] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |

## D. Completeness, balance, mixtures — WARN

- **WARN** mixed engines in one directory: {'pilot': ['bope', 'pbo_eubo'], 'v2': ['ours_v2_beta1', 'ours_v2_beta1_exacth', 'pbo_v2_beta1', 'sim_design_composite_v2_beta1', 'sim_design_composite_v2_beta1_exacth']}
- **PASS** 280/280 logs have the full checkpoint sequence
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150: 7 methods, identical seed set (10 seeds) for all
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150: 7 methods, identical seed set (10 seeds) for all
- **PASS** RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150: 7 methods, identical seed set (10 seeds) for all
- **PASS** RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150: 7 methods, identical seed set (10 seeds) for all
- **PASS** all 280 runs of the task list (lines for this directory) have a log
- **PASS** library versions: 1 distinct set(s)
- **PASS** one thread count (1) for all runs
- **PASS** one code version for all logs: 584c521550c7dbea (written over 51 min)

**Seeds present per task and method**

| task | method | n | seeds | missing vs union |
| --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |

## E. Model health — WARN

- **WARN** RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150: amplitude shrinkage at the final checkpoint for 6 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.41; ours_v2_beta1: slope_U = 0.39, slope_gh = 0.36, slope_a = 0.39; ours_v2_beta1_exacth: slope_U = 0.30, slope_gh = 0.40, slope_a = 0.30; pbo_v2_beta1: slope_U = 0.25; sim_design_composite_v2_beta1: slope_U = 0.39, slope_gh = 0.37, slope_a = 0.37; sim_design_composite_v2_beta1_exacth: slope_U = 0.43, slope_gh = 0.39, slope_a = 0.42
- **WARN** RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150: amplitude shrinkage at the final checkpoint for 4 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.44; ours_v2_beta1: slope_U = 0.29, slope_a = 0.28; pbo_v2_beta1: slope_U = 0.34; sim_design_composite_v2_beta1_exacth: slope_U = 0.46, slope_a = 0.45
- **WARN** RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150: amplitude shrinkage at the final checkpoint for 5 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.26, slope_a = 0.27; ours_v2_beta1_exacth: slope_U = 0.32, slope_a = 0.32; pbo_v2_beta1: slope_U = 0.18; sim_design_composite_v2_beta1: slope_U = 0.38, slope_gh = 0.33, slope_a = 0.38; sim_design_composite_v2_beta1_exacth: slope_U = 0.28, slope_a = 0.28
- **WARN** RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150: amplitude shrinkage at the final checkpoint for 6 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.31; ours_v2_beta1: slope_U = 0.37, slope_gh = 0.32, slope_a = 0.36; ours_v2_beta1_exacth: slope_gh = 0.49; pbo_v2_beta1: slope_U = 0.23; sim_design_composite_v2_beta1: slope_U = 0.27, slope_gh = 0.18, slope_a = 0.21; sim_design_composite_v2_beta1_exacth: slope_U = 0.47, slope_gh = 0.35, slope_a = 0.40
- **WARN** RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150: ours_v2_beta1_exacth and sim_design_composite_v2_beta1_exacth have identical comparison sequences in 2/10 seeds and identical recommendations at every checkpoint in 2/10 — the two settings do not differ in effect
- **NA** hyperparameter bounds/priors are not logged: pile-up at the directory-wide extreme is used as a proxy for 'at bound'
- **NA** identical-queries-across-λ: only one λ per method in this directory
- **NA** fields absent from the logs that would make model-health checks direct: `hyperparameters` (kernel hyperparameters after every fit, with their bounds/priors); `fit_log` (per-fit convergence flag, iterations, gradient norm); `env` (OMP/MKL thread env, hostname, device)
- **INFO** identical-trajectory test across methods done for every method pair with common seeds
- **PASS** non-finite values: 0 log(s) affected

**Fit status (as logged)**

| method | runs | non-converged fits / run | per human comparison | fit exceptions | other events |
| --- | --- | --- | --- | --- | --- |
| bope | 40 | 0.0 | 0.00 | 0 | – |
| ours_v2_beta1 | 40 | 6.7 | 0.04 | 0 | – |
| ours_v2_beta1_exacth | 40 | 4.9 | 0.03 | 0 | – |
| pbo_eubo | 40 | 5.6 | 0.04 | 0 | – |
| pbo_v2_beta1 | 40 | 1.1 | 0.01 | 0 | – |
| sim_design_composite_v2_beta1 | 40 | 8.8 | 0.06 | 0 | – |
| sim_design_composite_v2_beta1_exacth | 40 | 4.4 | 0.03 | 0 | – |

**Logged hyperparameters (checkpoint diagnostics); pile-up = share within 1 % of the directory-wide min / max**

| hyperparameter | method | n values | min | median | max | at min | at max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ls_a | ours_v2_beta1 | 12600 | 0.078 | 2.226 | 17.113 | 0 % | 0 % |
| ls_a | ours_v2_beta1_exacth | 12600 | 0.051 | 2.250 | 23.601 | 0 % | 0 % |
| ls_a | pbo_v2_beta1 | 12600 | 0.049 | 2.255 | 8.708 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_beta1 | 12600 | 0.026 | 2.332 | 14.081 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_beta1_exacth | 12600 | 0.050 | 2.291 | 10.841 | 0 % | 0 % |
| rho | ours_v2_beta1 | 600 | 0.407 | 1.776 | 35.546 | 0 % | 0 % |
| rho | ours_v2_beta1_exacth | 600 | 0.350 | 1.750 | 83.947 | 0 % | 0 % |
| rho | sim_design_composite_v2_beta1 | 600 | 0.325 | 1.741 | 273.338 | 0 % | 0 % |
| rho | sim_design_composite_v2_beta1_exacth | 600 | 0.335 | 1.831 | 45.054 | 0 % | 0 % |
| s2 | ours_v2_beta1 | 600 | 1.586 | 14.059 | 387.671 | 0 % | 0 % |
| s2 | ours_v2_beta1_exacth | 600 | 1.597 | 14.825 | 963.840 | 0 % | 0 % |
| s2 | pbo_v2_beta1 | 600 | 3.498 | 14.682 | 609.465 | 0 % | 0 % |
| s2 | sim_design_composite_v2_beta1 | 600 | 1.158 | 13.835 | 933.611 | 0 % | 0 % |
| s2 | sim_design_composite_v2_beta1_exacth | 600 | 3.075 | 16.322 | 417.554 | 0 % | 0 % |

**Logged model diagnostics at the final checkpoint (mean over seeds; computed by pmpbo, not re-derived)**

| task | method | slope Û | slope ĝĥ | slope â | corr â | corr Û | corr ĝĥ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | bope | – | 0.41 | – | – | 7.3e-04 | 0.69 |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1 | 0.39 | 0.36 | 0.39 | 0.79 | 0.77 | 0.86 |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1_exacth | 0.30 | 0.40 | 0.30 | 0.78 | 0.75 | 0.84 |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | pbo_eubo | – | – | – | – | 0.43 | – |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | pbo_v2_beta1 | 0.25 | – | – | – | 0.78 | – |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1 | 0.39 | 0.37 | 0.37 | 0.84 | 0.83 | 0.79 |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 0.43 | 0.39 | 0.42 | 0.83 | 0.83 | 0.78 |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | bope | – | 0.44 | – | – | -0.09 | 0.58 |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | 0.29 | 0.54 | 0.28 | 0.66 | 0.61 | 0.68 |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1_exacth | 0.54 | 0.50 | 0.53 | 0.79 | 0.79 | 0.82 |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | pbo_eubo | – | – | – | – | 0.33 | – |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | pbo_v2_beta1 | 0.34 | – | – | – | 0.80 | – |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1 | 0.80 | 0.61 | 0.75 | 0.77 | 0.77 | 0.64 |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 0.46 | 0.53 | 0.45 | 0.81 | 0.80 | 0.90 |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | bope | – | 0.79 | – | – | -0.07 | 0.82 |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | 0.26 | 0.54 | 0.27 | 0.64 | 0.58 | 0.76 |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1_exacth | 0.32 | 0.52 | 0.32 | 0.73 | 0.68 | 0.83 |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | pbo_eubo | – | – | – | – | 0.38 | – |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | pbo_v2_beta1 | 0.18 | – | – | – | 0.56 | – |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | 0.38 | 0.33 | 0.38 | 0.71 | 0.70 | 0.61 |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 0.28 | 0.79 | 0.28 | 0.60 | 0.57 | 0.80 |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | bope | – | 0.31 | – | – | 0.03 | 0.70 |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | ours_v2_beta1 | 0.37 | 0.32 | 0.36 | 0.81 | 0.85 | 0.81 |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | ours_v2_beta1_exacth | 0.66 | 0.49 | 0.57 | 0.85 | 0.87 | 0.73 |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | pbo_eubo | – | – | – | – | 0.57 | – |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | pbo_v2_beta1 | 0.23 | – | – | – | 0.83 | – |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1 | 0.27 | 0.18 | 0.21 | 0.72 | 0.79 | 0.66 |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 0.47 | 0.35 | 0.40 | 0.83 | 0.87 | 0.79 |

**Recommendations: cube corners and frozen recommendations**

| task | method | runs | final rec on exact vertex | final-rec coords exactly 0/1 | x* coords on bound | compared designs on vertex | frozen over 2nd half | never changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | bope | 10 | 0/10 | 55 % | 6/10 | – | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1 | 10 | 0/10 | 59 % | 6/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0/10 | 66 % | 6/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | pbo_eubo | 10 | 0/10 | 50 % | 6/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | pbo_v2_beta1 | 10 | 0/10 | 67 % | 6/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0/10 | 67 % | 6/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0/10 | 63 % | 6/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | bope | 10 | 0/10 | 64 % | 14/20 | – | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | 10 | 0/10 | 70 % | 14/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0/10 | 64 % | 14/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | pbo_eubo | 10 | 0/10 | 20 % | 14/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | pbo_v2_beta1 | 10 | 0/10 | 67 % | 14/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0/10 | 66 % | 14/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0/10 | 64 % | 14/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | bope | 10 | 0/10 | 65 % | 36/50 | – | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | 10 | 0/10 | 40 % | 36/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0/10 | 40 % | 36/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | pbo_eubo | 10 | 0/10 | 11 % | 36/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | pbo_v2_beta1 | 10 | 0/10 | 30 % | 36/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0/10 | 46 % | 36/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0/10 | 47 % | 36/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | bope | 10 | 0/10 | 57 % | 2/4 | – | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | ours_v2_beta1 | 10 | 0/10 | 62 % | 2/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0/10 | 57 % | 2/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | pbo_eubo | 10 | 0/10 | 65 % | 2/4 | 17 % | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | pbo_v2_beta1 | 10 | 0/10 | 62 % | 2/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0/10 | 57 % | 2/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0/10 | 55 % | 2/4 | 0 % | 0 % | 0 % |

**Methods sharing a prefix of identical comparisons (same seed); expected when they share a code path and schedule**

| task | method 1 | method 2 | seeds | mean identical prefix (comparisons) | fully identical | identical recommendations |
| --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | sim_design_composite_v2_beta1_exacth | 10 | 1.0 | 0 | 0 |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 15.5 | 0 | 0 |
| RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 | ours_v2_beta1_exacth | sim_design_composite_v2_beta1_exacth | 10 | 44.6 | 2 | 2 |

## F. Determinism (reruns) — NA

- **NA** determinism not checked in this invocation (use --rerun K --code-dir DIR)

## G. Statistics (independent recomputation) — WARN

- **WARN** 4 different tasks in this directory share λ = 2 (RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150; RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150; RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150; RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150): a summary or figure keyed by (λ, method) would overwrite or pool runs of different tasks — check the project's summary with --diff-summary
- **NA** no project summary given (--diff-summary FILE): the audit's tables were not diffed against the project's
- **INFO** statistics written to reports/v2E/v2_E5_da1_stats.csv (one row per task × method × checkpoint, and per method pair)
- **PASS** independent statistics computed per task for 4 task(s); nothing is pooled across tasks; paired differences use the seed intersection

**RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @50 | @100 | final @150 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.4412 ± 0.0365 | 0.4673 ± 0.0368 | 0.4707 ± 0.0363 | 28.62 | 0.5219 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0171 ± 0.0049 | 0.0105 ± 0.0032 | 0.0080 ± 0.0021 | 0.49 | 0.0062 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0110 ± 0.0022 | 0.0062 ± 0.0014 | 0.0059 ± 0.0013 | 0.36 | 0.0045 |
| pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0324 ± 0.0053 | 0.0263 ± 0.0045 | 0.0236 ± 0.0049 | 1.44 | 0.0222 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0136 ± 0.0042 | 0.0105 ± 0.0020 | 0.0075 ± 0.0012 | 0.46 | 0.0079 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0155 ± 0.0043 | 0.0068 ± 0.0017 | 0.0050 ± 0.0012 | 0.31 | 0.0034 |
| sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0123 ± 0.0034 | 0.0165 ± 0.0082 | 0.0141 ± 0.0084 | 0.86 | 0.0073 |

**RE37/chebyshev/bump[1]/lam=2/lift10/err=0.3/b150 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.4627 ± 0.0357 | +28.13 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.4648 ± 0.0364 | +28.26 | 0/10 |
| bope − pbo_eubo | 10 | +0.4470 ± 0.0371 | +27.18 | 0/10 |
| bope − pbo_v2_beta1 | 10 | +0.4632 ± 0.0356 | +28.16 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.4656 ± 0.0360 | +28.32 | 0/10 |
| bope − sim_design_composite_v2_beta1_exacth | 10 | +0.4565 ± 0.0354 | +27.76 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | +0.0021 ± 0.0027 | +0.13 | 4/10 |
| ours_v2_beta1 − pbo_eubo | 10 | -0.0156 ± 0.0058 | -0.95 | 9/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | +0.0005 ± 0.0019 | +0.03 | 4/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0030 ± 0.0018 | +0.18 | 2/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0061 ± 0.0068 | -0.37 | 6/10 |
| ours_v2_beta1_exacth − pbo_eubo | 10 | -0.0178 ± 0.0049 | -1.08 | 9/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | -0.0016 ± 0.0020 | -0.10 | 7/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | +0.0008 ± 0.0018 | +0.05 | 5/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 10 | -0.0083 ± 0.0088 | -0.50 | 5/10 |
| pbo_eubo − pbo_v2_beta1 | 10 | +0.0161 ± 0.0054 | +0.98 | 1/10 |
| pbo_eubo − sim_design_composite_v2_beta1 | 10 | +0.0186 ± 0.0045 | +1.13 | 1/10 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 10 | +0.0095 ± 0.0117 | +0.58 | 1/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0025 ± 0.0018 | +0.15 | 3/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0066 ± 0.0078 | -0.40 | 4/10 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0091 ± 0.0085 | -0.55 | 7/10 |

**RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @50 | @100 | final @150 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.4164 ± 0.0437 | 0.4010 ± 0.0560 | 0.3984 ± 0.0548 | 24.23 | 0.4297 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0365 ± 0.0056 | 0.0215 ± 0.0057 | 0.0181 ± 0.0039 | 1.10 | 0.0173 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0310 ± 0.0048 | 0.0181 ± 0.0037 | 0.0223 ± 0.0050 | 1.35 | 0.0196 |
| pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0615 ± 0.0060 | 0.0560 ± 0.0066 | 0.0509 ± 0.0068 | 3.10 | 0.0471 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0528 ± 0.0059 | 0.0277 ± 0.0049 | 0.0272 ± 0.0038 | 1.65 | 0.0311 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0352 ± 0.0054 | 0.0237 ± 0.0030 | 0.0243 ± 0.0050 | 1.48 | 0.0207 |
| sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0304 ± 0.0060 | 0.0246 ± 0.0039 | 0.0254 ± 0.0043 | 1.54 | 0.0302 |

**RE37/chebyshev/bump[1]/lam=2/lift20/err=0.3/b150 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.3803 ± 0.0571 | +23.13 | 1/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.3762 ± 0.0530 | +22.87 | 0/10 |
| bope − pbo_eubo | 10 | +0.3475 ± 0.0551 | +21.13 | 1/10 |
| bope − pbo_v2_beta1 | 10 | +0.3712 ± 0.0538 | +22.57 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.3741 ± 0.0554 | +22.75 | 0/10 |
| bope − sim_design_composite_v2_beta1_exacth | 10 | +0.3730 ± 0.0551 | +22.68 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | -0.0042 ± 0.0075 | -0.25 | 5/10 |
| ours_v2_beta1 − pbo_eubo | 10 | -0.0328 ± 0.0076 | -2.00 | 9/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | -0.0091 ± 0.0052 | -0.55 | 9/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0062 ± 0.0071 | -0.38 | 7/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0073 ± 0.0050 | -0.44 | 7/10 |
| ours_v2_beta1_exacth − pbo_eubo | 10 | -0.0287 ± 0.0081 | -1.74 | 8/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | -0.0049 ± 0.0064 | -0.30 | 6/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | -0.0020 ± 0.0078 | -0.12 | 4/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 10 | -0.0031 ± 0.0058 | -0.19 | 6/10 |
| pbo_eubo − pbo_v2_beta1 | 10 | +0.0237 ± 0.0093 | +1.44 | 3/10 |
| pbo_eubo − sim_design_composite_v2_beta1 | 10 | +0.0267 ± 0.0084 | +1.62 | 2/10 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 10 | +0.0255 ± 0.0081 | +1.55 | 2/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0029 ± 0.0049 | +0.18 | 5/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0018 ± 0.0033 | +0.11 | 5/10 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0011 ± 0.0051 | -0.07 | 4/10 |

**RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @50 | @100 | final @150 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.3958 ± 0.0557 | 0.4555 ± 0.0501 | 0.4547 ± 0.0494 | 27.65 | 0.5354 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0607 ± 0.0041 | 0.0484 ± 0.0055 | 0.0518 ± 0.0051 | 3.15 | 0.0555 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0672 ± 0.0048 | 0.0543 ± 0.0063 | 0.0526 ± 0.0058 | 3.20 | 0.0598 |
| pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0817 ± 0.0034 | 0.0785 ± 0.0033 | 0.0741 ± 0.0032 | 4.51 | 0.0731 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0829 ± 0.0028 | 0.0728 ± 0.0050 | 0.0660 ± 0.0041 | 4.02 | 0.0680 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0797 ± 0.0027 | 0.0683 ± 0.0071 | 0.0581 ± 0.0099 | 3.53 | 0.0583 |
| sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0590 ± 0.0061 | 0.0427 ± 0.0080 | 0.0409 ± 0.0068 | 2.49 | 0.0441 |

**RE37/chebyshev/bump[1]/lam=2/lift50/err=0.3/b150 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.4029 ± 0.0487 | +24.50 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.4021 ± 0.0481 | +24.45 | 0/10 |
| bope − pbo_eubo | 10 | +0.3806 ± 0.0492 | +23.14 | 0/10 |
| bope − pbo_v2_beta1 | 10 | +0.3887 ± 0.0515 | +23.63 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.3966 ± 0.0429 | +24.12 | 0/10 |
| bope − sim_design_composite_v2_beta1_exacth | 10 | +0.4138 ± 0.0510 | +25.16 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | -0.0008 ± 0.0062 | -0.05 | 5/10 |
| ours_v2_beta1 − pbo_eubo | 10 | -0.0223 ± 0.0048 | -1.35 | 9/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | -0.0142 ± 0.0050 | -0.86 | 9/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0063 ± 0.0119 | -0.38 | 6/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0109 ± 0.0073 | +0.66 | 5/10 |
| ours_v2_beta1_exacth − pbo_eubo | 10 | -0.0215 ± 0.0059 | -1.31 | 9/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | -0.0134 ± 0.0078 | -0.82 | 7/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | -0.0055 ± 0.0102 | -0.33 | 5/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 10 | +0.0117 ± 0.0077 | +0.71 | 2/10 |
| pbo_eubo − pbo_v2_beta1 | 10 | +0.0081 ± 0.0057 | +0.49 | 4/10 |
| pbo_eubo − sim_design_composite_v2_beta1 | 10 | +0.0160 ± 0.0103 | +0.97 | 2/10 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 10 | +0.0332 ± 0.0088 | +2.02 | 1/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0079 ± 0.0125 | +0.48 | 5/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0251 ± 0.0056 | +1.53 | 1/10 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0172 ± 0.0130 | +1.04 | 3/10 |

**RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @50 | @100 | final @150 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.4289 ± 0.0199 | 0.4193 ± 0.0221 | 0.4157 ± 0.0235 | 25.28 | 0.4082 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0059 ± 0.0021 | 0.0029 ± 0.0015 | 0.0031 ± 0.0016 | 0.19 | 0.0004 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0044 ± 0.0016 | 0.0059 ± 0.0028 | 0.0059 ± 0.0028 | 0.36 | 0.0013 |
| pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0222 ± 0.0096 | 0.0128 ± 0.0034 | 0.0127 ± 0.0034 | 0.77 | 0.0140 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0012 ± 0.0006 | 0.0009 ± 0.0002 | 0.0011 ± 0.0002 | 0.06 | 0.0010 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0049 ± 0.0018 | 0.0031 ± 0.0011 | 0.0027 ± 0.0011 | 0.16 | 0.0010 |
| sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0018 ± 0.0006 | 0.0022 ± 0.0007 | 0.0018 ± 0.0006 | 0.11 | 0.0011 |

**RE37/chebyshev/bump[1]/lam=2/native/err=0.3/b150 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.4126 ± 0.0238 | +25.09 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.4098 ± 0.0235 | +24.92 | 0/10 |
| bope − pbo_eubo | 10 | +0.4030 ± 0.0235 | +24.50 | 0/10 |
| bope − pbo_v2_beta1 | 10 | +0.4146 ± 0.0235 | +25.21 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.4130 ± 0.0241 | +25.12 | 0/10 |
| bope − sim_design_composite_v2_beta1_exacth | 10 | +0.4139 ± 0.0232 | +25.17 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | -0.0028 ± 0.0036 | -0.17 | 7/10 |
| ours_v2_beta1 − pbo_eubo | 10 | -0.0096 ± 0.0037 | -0.58 | 9/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | +0.0020 ± 0.0014 | +0.12 | 5/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0004 ± 0.0009 | +0.03 | 5/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0013 ± 0.0019 | +0.08 | 6/10 |
| ours_v2_beta1_exacth − pbo_eubo | 10 | -0.0068 ± 0.0039 | -0.42 | 9/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | +0.0048 ± 0.0028 | +0.29 | 3/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | +0.0032 ± 0.0032 | +0.19 | 3/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 10 | +0.0041 ± 0.0027 | +0.25 | 3/10 |
| pbo_eubo − pbo_v2_beta1 | 10 | +0.0116 ± 0.0033 | +0.71 | 1/10 |
| pbo_eubo − sim_design_composite_v2_beta1 | 10 | +0.0100 ± 0.0034 | +0.61 | 1/10 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 10 | +0.0110 ± 0.0031 | +0.67 | 2/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0016 ± 0.0010 | -0.10 | 5/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0007 ± 0.0007 | -0.04 | 6/10 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0009 ± 0.0015 | +0.06 | 6/10 |

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
