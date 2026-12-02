# Audit report — /pscratch/sd/i/istewart/prefbo_runs/v2_E5_da4

Generated 2026-11-30 15:26 by `audit/audit.py` (audit seed 20261130). Logs: 280 runs, 4 task(s). Code dir: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521` (snapshot bdad7f6e3f9c). Wall time 20 s.

## Verdict: **WARN**

| check | status | FAIL | CANNOT AUDIT | WARN | not checkable |
| --- | --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | WARN | 0 | 0 | 6 | 4 |
| B. Simulated human (calibration, orientation, dependence, query quality) | WARN | 0 | 0 | 11 | 0 |
| C. Information access and budgets | WARN | 0 | 0 | 5 | 1 |
| D. Completeness, balance, mixtures | WARN | 0 | 0 | 1 | 0 |
| E. Model health | WARN | 0 | 0 | 5 | 3 |
| F. Determinism (reruns) | NA | 0 | 0 | 0 | 1 |
| G. Statistics (independent recomputation) | WARN | 0 | 0 | 1 | 1 |
| H. Metamorphic tests on the code | NA | 0 | 0 | 0 | 1 |

## A. Ground truth (U, regret, optimum, reference levels) — WARN

- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0870, centre 0.1214, BOPE floor 0.1616)
  - bope (0.1841, n = 10): centre, best of 97 random, best corner
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150: boundary optimum — 11/20 coordinates of x* on a bound; best cube corner has regret 5.7 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0932, centre 0.1338, BOPE floor 0.1740)
  - bope (0.1891, n = 10): centre, best of 117 random, best corner
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0969, centre 0.1387, BOPE floor 0.1789)
  - bope (0.2191, n = 10): centre, best of 177 random, best corner
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150: near-deterministic human — sd(U)/s = 8.2, range(U)/s = 52, random pairs answered against the true order 4.7 % of the time; latent variance 68 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1406, centre 0.1084, BOPE floor 0.1486)
  - bope (0.1469, n = 10): centre, best of 85 random, best corner
- **NA** the lift matrix is not in the logs (field to add: `lift_matrix`)
- **NA** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **INFO** recomputed: U at 4200 recommendations (max |diff| 2.2e-16), 4200 regrets (max 2.2e-16), 9731 simulation outputs (max 3.3e-16), 0 oracle values (max 0.0e+00)
- **PASS** RE37: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150: logged c_a equals the audit's recomputation (1.115025149)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.1e-16)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.1e-16)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150: the code's lift matrix (4 x 10) satisfies its written definition (disjoint supports, variable j in group j, group sizes within one, rows sum to one, weight ratio ≤ 3)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = -2.78e-17)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150: logged u_opt agrees with the audit's own optimum (audit − log = 2.78e-17 = 1.7e-15 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150: reference levels written in the logs (`refs`: BOPE floor 0.16163, best corner 0.08704) agree with the audit's (0.16163, 0.08704) (lifted: floor is set-valued; logged 0.1616, audit's representative 0.1616)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150: logged c_a equals the audit's recomputation (1.115025149)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 2.2e-16)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.1e-16)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150: the code's lift matrix (4 x 20) satisfies its written definition (disjoint supports, variable j in group j, group sizes within one, rows sum to one, weight ratio ≤ 3)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = 0.00e+00)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150: logged u_opt agrees with the audit's own optimum (audit − log = 2.78e-17 = 1.7e-15 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150: reference levels written in the logs (`refs`: BOPE floor 0.17508, best corner 0.09284) agree with the audit's (0.17401, 0.09319) (lifted: floor is set-valued; logged 0.1751, audit's representative 0.1740) (best corner is a search bound at this dimension: logged 0.09284, audit 0.09319; the log has the better vertex)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150: logged c_a equals the audit's recomputation (1.115025149)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 2.2e-16)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.1e-16)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150: the code's lift matrix (4 x 50) satisfies its written definition (disjoint supports, variable j in group j, group sizes within one, rows sum to one, weight ratio ≤ 3)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = 0.00e+00)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150: logged u_opt agrees with the audit's own optimum (audit − log = 0.00e+00 = 0.0e+00 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150: reference levels written in the logs (`refs`: BOPE floor 0.17888, best corner 0.09688) agree with the audit's (0.17888, 0.09694) (lifted: floor is set-valued; logged 0.1789, audit's representative 0.1789) (best corner is a search bound at this dimension: logged 0.09688, audit 0.09694; the log has the better vertex)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150: logged c_a equals the audit's recomputation (1.115025149)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.1e-16)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.1e-16)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = -2.78e-17)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150: logged u_opt agrees with the audit's own optimum (audit − log = 2.78e-17 = 1.7e-15 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150: reference levels written in the logs (`refs`: BOPE floor 0.14857, best corner 0.14057) agree with the audit's (0.14857, 0.14057)

**Reference levels per task (regret in U units and in noise scales s; all from the audit's own optimum)**

| task | s | sd(U)/s | BT error, random pairs | x* coords on bound | BOPE floor | best corner | centre |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | 0.01644 | 6.1 | 6.4 % | 2/10 | 0.1616 (9.8 s) (set-valued argmax; group-constant representative) | 0.0870 (5.3 s) | 0.1214 (7 s) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | 0.01644 | 5.5 | 7.1 % | 11/20 | 0.1740 (10.6 s) (set-valued argmax; group-constant representative) | 0.0932 (5.7 s) (upper bound) | 0.1338 (8 s) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | 0.01644 | 5.0 | 7.7 % | 22/50 | 0.1789 (10.9 s) (set-valued argmax; group-constant representative) | 0.0969 (5.9 s) (upper bound) | 0.1387 (8 s) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | 0.01644 | 8.2 | 4.7 % | 1/4 | 0.1486 (9.0 s) | 0.1406 (8.5 s) | 0.1084 (7 s) |

**Methods against the reference levels (design count N = N_S + 2 N_D; 'seeds below' = seeds whose final regret is below the level)**

| task | method | seeds | mean final regret | N | E[best of N random] | seeds below best corner | seeds below BOPE floor | levels NOT beaten in mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | bope | 10 | 0.1841 | 97 | 0.0539 | 0/10 | 2/10 | centre, best of 97 random, best corner |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | ours_v2_beta1 | 10 | 0.0114 | 335 | 0.0389 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0081 | 288 | 0.0404 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | pbo_eubo | 10 | 0.0230 | 300 | 0.0400 | 9/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0146 | 300 | 0.0400 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0.0117 | 341 | 0.0387 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0161 | 300 | 0.0400 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | bope | 10 | 0.1891 | 117 | 0.0791 | 0/10 | 2/10 | centre, best of 117 random, best corner |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | ours_v2_beta1 | 10 | 0.0243 | 336 | 0.0679 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0251 | 279 | 0.0697 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | pbo_eubo | 10 | 0.0505 | 300 | 0.0690 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0225 | 300 | 0.0690 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0.0197 | 362 | 0.0672 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0198 | 300 | 0.0690 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | bope | 10 | 0.2191 | 177 | 0.0902 | 0/10 | 0/10 | centre, best of 177 random, best corner |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | ours_v2_beta1 | 10 | 0.0482 | 387 | 0.0846 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0468 | 278 | 0.0869 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | pbo_eubo | 10 | 0.0747 | 300 | 0.0863 | 9/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0734 | 300 | 0.0863 | 9/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0.0533 | 405 | 0.0844 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0561 | 300 | 0.0863 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | bope | 10 | 0.1469 | 85 | 0.0252 | 2/10 | 6/10 | centre, best of 85 random, best corner |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | ours_v2_beta1 | 10 | 0.0027 | 334 | 0.0130 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0100 | 278 | 0.0142 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | pbo_eubo | 10 | 0.0048 | 300 | 0.0137 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0028 | 300 | 0.0137 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0.0020 | 346 | 0.0128 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0043 | 300 | 0.0137 | 10/10 | 10/10 | – |

## B. Simulated human (calibration, orientation, dependence, query quality) — WARN

- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150: ours_v2_beta1_exacth [O] n = 107: calibration borderline (z = -3.3, Bonferroni p = 0.043)
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150: ours_v2_beta1 [D] 28 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150: ours_v2_beta1_exacth [D] 26 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150: pbo_v2_beta1 [D] 0.1 % near-duplicate pairs (max-norm distance < 0.001); PairwiseGP merges points closer than 1e-4
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150: pbo_v2_beta1 [D] 22 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150: sim_design_composite_v2_beta1 [D] 28 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150: sim_design_composite_v2_beta1_exacth [D] 29 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150: for 4 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 87 % (median |gap| 15.4 s); ours_v2_beta1 [O] 80 % (median |gap| 6.9 s); ours_v2_beta1_exacth [O] 85 % (median |gap| 8.0 s); pbo_eubo [D] 58 % (median |gap| 5.0 s)
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150: for 4 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 89 % (median |gap| 15.5 s); ours_v2_beta1 [O] 80 % (median |gap| 5.2 s); ours_v2_beta1_exacth [O] 73 % (median |gap| 5.1 s); pbo_eubo [D] 55 % (median |gap| 3.7 s)
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 85 % (median |gap| 13.9 s); ours_v2_beta1 [O] 58 % (median |gap| 3.3 s); ours_v2_beta1_exacth [O] 72 % (median |gap| 4.4 s)
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150: for 4 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 86 % (median |gap| 14.0 s); ours_v2_beta1 [O] 81 % (median |gap| 10.9 s); ours_v2_beta1_exacth [O] 93 % (median |gap| 7.9 s); pbo_eubo [D] 72 % (median |gap| 25.8 s)
- PASS × 37 (e.g. RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150: bope [O] n = 1500: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.31, agreement 0.963 vs expected 0.961, scale multiplier 1.11))
- **PASS** all O-comparisons pooled (n = 6647, 1500 independent human draws (seed × comparison index) shared across runs): cluster-robust z = -0.49, p = 0.622 (naive z assuming independent runs: -0.58)
- **PASS** all D-comparisons pooled (n = 35353, 1500 independent human draws (seed × comparison index) shared across runs): cluster-robust z = -0.15, p = 0.877 (naive z assuming independent runs: -0.58)

**Simulated human: calibration, orientation, dependence (per task, method, query type)**

| task | method | type | n | observed P(first) | expected | z | agreement with true order (obs / exp) | fitted 1/s multiplier | dependence on a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | bope | O | 1500 | 0.508 | 0.507 | +0.31 (z) | 0.963 / 0.961 | 1.11 (p=0.48) | weight of a: -0.01 (should be 0; LR p = 0.71; logL(g) − logL(g + a) = +397.8) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | ours_v2_beta1 | D | 1456 | 0.509 | 0.516 | -0.58 (z) | 0.683 / 0.686 | 1.03 (p=0.73) | weight of a: 1.08 (should be 1; LR p = 0.16; logL(U) − logL(g∘h only) = +261.0) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | ours_v2_beta1 | O | 44 | 0.568 | 0.587 | -0.65 (MC) | 0.977 / 0.951 | 2.27 (p=0.21) | weight of a: -0.02 (should be 0; LR p = 0.85; logL(g) − logL(g + a) = +21.9) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | ours_v2_beta1_exacth | D | 1438 | 0.501 | 0.503 | -0.14 (z) | 0.688 / 0.702 | 0.91 (p=0.24) | weight of a: 0.95 (should be 1; LR p = 0.37; logL(U) − logL(g∘h only) = +234.7) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | ours_v2_beta1_exacth | O | 62 | 0.548 | 0.536 | +0.65 (MC) | 1.000 / 0.970 | 20.00 (p=0.036) | weight of a: -0.05 (should be 0; LR p = 0.67; logL(g) − logL(g + a) = +17.5) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | pbo_eubo | D | 1500 | 0.503 | 0.512 | -1.33 (z) | 0.886 / 0.876 | 1.10 (p=0.25) | weight of a: 1.02 (should be 1; LR p = 0.83; logL(U) − logL(g∘h only) = +204.4) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 0.529 | 0.520 | +0.82 (z) | 0.709 / 0.708 | 0.90 (p=0.18) | weight of a: 1.05 (should be 1; LR p = 0.41; logL(U) − logL(g∘h only) = +278.6) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 0.500 | 0.502 | -0.18 (z) | 0.696 / 0.699 | 1.02 (p=0.82) | weight of a: 1.06 (should be 1; LR p = 0.33; logL(U) − logL(g∘h only) = +284.9) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 0.503 | 0.514 | -1.04 (z) | 0.702 / 0.720 | 0.93 (p=0.32) | weight of a: 1.02 (should be 1; LR p = 0.73; logL(U) − logL(g∘h only) = +291.9) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | bope | O | 1500 | 0.496 | 0.497 | -0.40 (z) | 0.972 / 0.969 | 1.45 (p=0.02) | weight of a: -0.04 (should be 0; LR p = 0.37; logL(g) − logL(g + a) = +418.5) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | ours_v2_beta1 | D | 1391 | 0.498 | 0.499 | -0.05 (z) | 0.716 / 0.711 | 1.03 (p=0.65) | weight of a: 0.94 (should be 1; LR p = 0.32; logL(U) − logL(g∘h only) = +227.5) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | ours_v2_beta1 | O | 109 | 0.560 | 0.558 | +0.09 (MC) | 0.972 / 0.956 | 1.06 (p=0.82) | weight of a: 0.02 (should be 0; LR p = 0.78; logL(g) − logL(g + a) = +59.6) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | ours_v2_beta1_exacth | D | 1393 | 0.496 | 0.498 | -0.22 (z) | 0.742 / 0.730 | 1.03 (p=0.71) | weight of a: 1.03 (should be 1; LR p = 0.66; logL(U) − logL(g∘h only) = +266.1) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | ours_v2_beta1_exacth | O | 107 | 0.495 | 0.564 | -3.30 (MC) | 0.935 / 0.936 | 0.85 (p=0.45) | weight of a: -0.17 (should be 0; LR p = 0.022; logL(g) − logL(g + a) = +86.2) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | pbo_eubo | D | 1500 | 0.500 | 0.500 | -0.06 (z) | 0.880 / 0.877 | 1.00 (p=0.98) | weight of a: 1.03 (should be 1; LR p = 0.69; logL(U) − logL(g∘h only) = +176.4) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 0.514 | 0.509 | +0.47 (z) | 0.741 / 0.736 | 1.04 (p=0.59) | weight of a: 1.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +292.5) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 0.521 | 0.525 | -0.37 (z) | 0.747 / 0.737 | 1.05 (p=0.46) | weight of a: 1.04 (should be 1; LR p = 0.43; logL(U) − logL(g∘h only) = +382.2) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 0.531 | 0.523 | +0.78 (z) | 0.707 / 0.710 | 1.15 (p=0.054) | weight of a: 1.04 (should be 1; LR p = 0.47; logL(U) − logL(g∘h only) = +280.6) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | bope | O | 1500 | 0.484 | 0.493 | -2.11 (z) | 0.961 / 0.960 | 0.98 (p=0.84) | weight of a: 0.02 (should be 0; LR p = 0.31; logL(g) − logL(g + a) = +1120.8) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | ours_v2_beta1 | D | 1416 | 0.510 | 0.514 | -0.41 (z) | 0.732 / 0.726 | 0.99 (p=0.92) | weight of a: 0.99 (should be 1; LR p = 0.85; logL(U) − logL(g∘h only) = +310.2) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | ours_v2_beta1 | O | 84 | 0.667 | 0.629 | +1.33 (MC) | 0.857 / 0.907 | 0.72 (p=0.08) | weight of a: 0.04 (should be 0; LR p = 0.54; logL(g) − logL(g + a) = +62.8) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | ours_v2_beta1_exacth | D | 1388 | 0.512 | 0.502 | +0.81 (z) | 0.705 / 0.721 | 0.98 (p=0.76) | weight of a: 1.00 (should be 1; LR p = 0.97; logL(U) − logL(g∘h only) = +272.7) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | ours_v2_beta1_exacth | O | 112 | 0.500 | 0.455 | +2.10 (MC) | 0.929 / 0.925 | 0.93 (p=0.74) | weight of a: -0.06 (should be 0; LR p = 0.35; logL(g) − logL(g + a) = +106.5) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | pbo_eubo | D | 1500 | 0.491 | 0.501 | -1.09 (z) | 0.825 / 0.804 | 1.07 (p=0.31) | weight of a: 1.09 (should be 1; LR p = 0.23; logL(U) − logL(g∘h only) = +261.1) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 0.523 | 0.528 | -0.52 (z) | 0.715 / 0.714 | 1.04 (p=0.62) | weight of a: 1.04 (should be 1; LR p = 0.53; logL(U) − logL(g∘h only) = +280.7) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 0.517 | 0.513 | +0.44 (z) | 0.724 / 0.719 | 1.02 (p=0.78) | weight of a: 0.98 (should be 1; LR p = 0.72; logL(U) − logL(g∘h only) = +269.4) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 0.504 | 0.508 | -0.40 (z) | 0.711 / 0.718 | 1.02 (p=0.79) | weight of a: 0.97 (should be 1; LR p = 0.56; logL(U) − logL(g∘h only) = +310.6) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | bope | O | 1500 | 0.497 | 0.493 | +0.92 (z) | 0.956 / 0.950 | 1.11 (p=0.49) | weight of a: -0.04 (should be 0; LR p = 0.37; logL(g) − logL(g + a) = +331.1) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | ours_v2_beta1 | D | 1479 | 0.517 | 0.510 | +0.55 (z) | 0.639 / 0.639 | 1.16 (p=0.15) | weight of a: 1.06 (should be 1; LR p = 0.38; logL(U) − logL(g∘h only) = +190.4) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | ours_v2_beta1 | O | 21 | 0.619 | 0.566 | +1.09 (MC) | 0.857 / 0.906 | 1.17 (p=0.9) | weight of a: 6.03 (should be 0; LR p = 0.25; logL(g) − logL(g + a) = -0.2) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | ours_v2_beta1_exacth | D | 1392 | 0.509 | 0.513 | -0.31 (z) | 0.681 / 0.686 | 0.89 (p=0.18) | weight of a: 0.93 (should be 1; LR p = 0.23; logL(U) − logL(g∘h only) = +171.5) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | ours_v2_beta1_exacth | O | 108 | 0.454 | 0.475 | -2.05 (MC) | 0.981 / 0.985 | 0.91 (p=0.78) | weight of a: 0.00 (should be 0; LR p = 1; logL(g) − logL(g + a) = +25.0) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | pbo_eubo | D | 1500 | 0.504 | 0.505 | -0.09 (z) | 0.909 / 0.907 | 0.94 (p=0.58) | weight of a: 0.95 (should be 1; LR p = 0.67; logL(U) − logL(g∘h only) = +72.8) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 0.507 | 0.510 | -0.32 (z) | 0.664 / 0.667 | 1.03 (p=0.71) | weight of a: 1.08 (should be 1; LR p = 0.22; logL(U) − logL(g∘h only) = +230.6) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 0.491 | 0.496 | -0.51 (z) | 0.667 / 0.651 | 1.25 (p=0.033) | weight of a: 1.06 (should be 1; LR p = 0.33; logL(U) − logL(g∘h only) = +232.4) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 0.505 | 0.501 | +0.36 (z) | 0.673 / 0.679 | 1.03 (p=0.75) | weight of a: 1.00 (should be 1; LR p = 0.96; logL(U) − logL(g∘h only) = +213.2) |

**Query quality**

| task | method | type | n | foregone (|gap| > 3 s) | median |gap| / s | near-duplicate | repeated pair | comparison designs on a cube vertex |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | bope | O | 1500 | 87 % | 15.4 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | ours_v2_beta1 | D | 1456 | 15 % | 0.5 | 0.0 % | 19 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | ours_v2_beta1 | O | 44 | 80 % | 6.9 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | ours_v2_beta1_exacth | D | 1438 | 16 % | 0.6 | 0.0 % | 15 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | ours_v2_beta1_exacth | O | 62 | 85 % | 8.0 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | pbo_eubo | D | 1500 | 58 % | 5.0 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 19 % | 0.6 | 0.0 % | 19 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 17 % | 0.6 | 0.0 % | 15 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 21 % | 0.7 | 0.0 % | 19 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | bope | O | 1500 | 89 % | 15.5 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | ours_v2_beta1 | D | 1391 | 18 % | 0.7 | 0.0 % | 12 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | ours_v2_beta1 | O | 109 | 80 % | 5.2 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | ours_v2_beta1_exacth | D | 1393 | 18 % | 0.8 | 0.0 % | 6 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | ours_v2_beta1_exacth | O | 107 | 73 % | 5.1 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | pbo_eubo | D | 1500 | 55 % | 3.7 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 20 % | 0.8 | 0.0 % | 7 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 20 % | 0.9 | 0.0 % | 5 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 17 % | 0.6 | 0.0 % | 11 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | bope | O | 1500 | 85 % | 13.9 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | ours_v2_beta1 | D | 1416 | 17 % | 0.8 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | ours_v2_beta1 | O | 84 | 58 % | 3.3 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | ours_v2_beta1_exacth | D | 1388 | 16 % | 0.8 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | ours_v2_beta1_exacth | O | 112 | 72 % | 4.4 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | pbo_eubo | D | 1500 | 34 % | 1.6 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 17 % | 0.7 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 18 % | 0.7 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 17 % | 0.7 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | bope | O | 1500 | 86 % | 14.0 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | ours_v2_beta1 | D | 1479 | 12 % | 0.3 | 0.0 % | 28 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | ours_v2_beta1 | O | 21 | 81 % | 10.9 | 0.0 % | 5 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | ours_v2_beta1_exacth | D | 1392 | 19 % | 0.4 | 0.0 % | 26 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | ours_v2_beta1_exacth | O | 108 | 93 % | 7.9 | 0.0 % | 5 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | pbo_eubo | D | 1500 | 72 % | 25.8 | 0.0 % | 0 % | 13 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 14 % | 0.4 | 0.1 % | 22 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 16 % | 0.3 | 0.0 % | 28 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 19 % | 0.3 | 0.0 % | 29 % | 0 % |

**Binned reliability, all O-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 2758 | 0.001 | 0.002 | +2.42 |
| [0.02, 0.10) | 173 | 0.053 | 0.040 | -0.73 |
| [0.10, 0.30) | 152 | 0.189 | 0.164 | -0.78 |
| [0.30, 0.50) | 226 | 0.417 | 0.376 | -1.26 |
| [0.50, 0.70) | 245 | 0.581 | 0.592 | +0.34 |
| [0.70, 0.90) | 142 | 0.808 | 0.810 | +0.06 |
| [0.90, 0.98) | 166 | 0.948 | 0.970 | +1.26 |
| [0.98, 1.00) | 2785 | 0.999 | 0.999 | -1.68 |

**Binned reliability, all D-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 3287 | 0.002 | 0.002 | -0.84 |
| [0.02, 0.10) | 1321 | 0.055 | 0.049 | -0.92 |
| [0.10, 0.30) | 3323 | 0.208 | 0.194 | -1.94 |
| [0.30, 0.50) | 9414 | 0.424 | 0.426 | +0.40 |
| [0.50, 0.70) | 9394 | 0.576 | 0.575 | -0.27 |
| [0.70, 0.90) | 3371 | 0.792 | 0.796 | +0.52 |
| [0.90, 0.98) | 1301 | 0.945 | 0.937 | -1.22 |
| [0.98, 1.00) | 3942 | 0.998 | 0.998 | +0.79 |

## C. Information access and budgets — WARN

- **WARN** exact_h runs present ({'ours_v2_beta1_exacth': 40, 'sim_design_composite_v2_beta1_exacth': 40}): these read the TRUE h(x) at any design without a simulation being counted (N_S = 0 in the log). They are diagnostics with unlimited simulator access, not methods at the protocol's budget; never rank them with the others
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150: simulation counts differ across simulator-based methods (mean N_S: {'bope': '97.0', 'ours_v2_beta1': '43.5', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '40.9', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150: simulation counts differ across simulator-based methods (mean N_S: {'bope': '117.0', 'ours_v2_beta1': '57.9', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '61.7', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150: simulation counts differ across simulator-based methods (mean N_S: {'bope': '177.0', 'ours_v2_beta1': '103.6', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '105.0', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150: simulation counts differ across simulator-based methods (mean N_S: {'bope': '85.0', 'ours_v2_beta1': '38.6', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '45.9', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **NA** λ-invariance of methods without design comparisons: no such method was run independently at two values of λ in this directory
- **PASS** per-run information access, counts and budgets: 0 violation(s) in 280 runs
- **PASS** initial designs identical across methods (and λ) for the same problem/dimension/seed: 40/40 (problem, seed) cells consistent

**Query counts per task and method (mean [min–max] over seeds)**

| task | method | runs | N_S | N_O | N_D |
| --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | bope | 10 | 97.0 [97–97] | 150.0 [150–150] | 0.0 [0–0] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | ours_v2_beta1 | 10 | 43.5 [37–55] | 4.4 [2–7] | 145.6 [143–148] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 6.2 [3–12] | 143.8 [138–147] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | pbo_eubo | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 40.9 [30–57] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | bope | 10 | 117.0 [117–117] | 150.0 [150–150] | 0.0 [0–0] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | ours_v2_beta1 | 10 | 57.9 [50–69] | 10.9 [6–17] | 139.1 [133–144] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 10.7 [2–16] | 139.3 [134–148] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | pbo_eubo | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 61.7 [46–117] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | bope | 10 | 177.0 [177–177] | 150.0 [150–150] | 0.0 [0–0] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | ours_v2_beta1 | 10 | 103.6 [102–106] | 8.4 [2–21] | 141.6 [129–148] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 11.2 [3–19] | 138.8 [131–147] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | pbo_eubo | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 105.0 [102–112] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | bope | 10 | 85.0 [85–85] | 150.0 [150–150] | 0.0 [0–0] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | ours_v2_beta1 | 10 | 38.6 [15–85] | 2.1 [0–5] | 147.9 [145–150] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 10.8 [1–56] | 139.2 [94–149] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | pbo_eubo | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 45.9 [15–85] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |

## D. Completeness, balance, mixtures — WARN

- **WARN** mixed engines in one directory: {'pilot': ['bope', 'pbo_eubo'], 'v2': ['ours_v2_beta1', 'ours_v2_beta1_exacth', 'pbo_v2_beta1', 'sim_design_composite_v2_beta1', 'sim_design_composite_v2_beta1_exacth']}
- **PASS** 280/280 logs have the full checkpoint sequence
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150: 7 methods, identical seed set (10 seeds) for all
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150: 7 methods, identical seed set (10 seeds) for all
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150: 7 methods, identical seed set (10 seeds) for all
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150: 7 methods, identical seed set (10 seeds) for all
- **PASS** all 280 runs of the task list (lines for this directory) have a log
- **PASS** library versions: 1 distinct set(s)
- **PASS** one thread count (1) for all runs
- **PASS** one code version for all logs: 584c521550c7dbea (written over 61 min)

**Seeds present per task and method**

| task | method | n | seeds | missing vs union |
| --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |

## E. Model health — WARN

- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150: amplitude shrinkage at the final checkpoint for 5 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.41; ours_v2_beta1: slope_U = 0.48, slope_gh = 0.45, slope_a = 0.41; ours_v2_beta1_exacth: slope_U = 0.45, slope_a = 0.37; sim_design_composite_v2_beta1: slope_gh = 0.35; sim_design_composite_v2_beta1_exacth: slope_gh = 0.31
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150: amplitude shrinkage at the final checkpoint for 3 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.44; pbo_v2_beta1: slope_U = 0.47; sim_design_composite_v2_beta1_exacth: slope_U = 0.47, slope_a = 0.42
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150: amplitude shrinkage at the final checkpoint for 5 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.34, slope_a = 0.29; ours_v2_beta1_exacth: slope_U = 0.38, slope_a = 0.33; pbo_v2_beta1: slope_U = 0.21; sim_design_composite_v2_beta1: slope_U = 0.42, slope_a = 0.38; sim_design_composite_v2_beta1_exacth: slope_U = 0.37, slope_a = 0.32
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150: amplitude shrinkage at the final checkpoint for 5 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.31; ours_v2_beta1: slope_gh = 0.46; ours_v2_beta1_exacth: slope_gh = 0.49; pbo_v2_beta1: slope_U = 0.36; sim_design_composite_v2_beta1_exacth: slope_gh = 0.39
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 3/10 seeds and identical recommendations at every checkpoint in 3/10 — the two settings do not differ in effect
- **NA** hyperparameter bounds/priors are not logged: pile-up at the directory-wide extreme is used as a proxy for 'at bound'
- **NA** identical-queries-across-λ: only one λ per method in this directory
- **NA** fields absent from the logs that would make model-health checks direct: `hyperparameters` (kernel hyperparameters after every fit, with their bounds/priors); `fit_log` (per-fit convergence flag, iterations, gradient norm); `env` (OMP/MKL thread env, hostname, device)
- **INFO** identical-trajectory test across methods done for every method pair with common seeds
- **PASS** non-finite values: 0 log(s) affected

**Fit status (as logged)**

| method | runs | non-converged fits / run | per human comparison | fit exceptions | other events |
| --- | --- | --- | --- | --- | --- |
| bope | 40 | 0.0 | 0.00 | 0 | – |
| ours_v2_beta1 | 40 | 3.2 | 0.02 | 0 | – |
| ours_v2_beta1_exacth | 40 | 6.3 | 0.04 | 0 | – |
| pbo_eubo | 40 | 7.7 | 0.05 | 0 | – |
| pbo_v2_beta1 | 40 | 0.5 | 0.00 | 0 | – |
| sim_design_composite_v2_beta1 | 40 | 4.8 | 0.03 | 0 | – |
| sim_design_composite_v2_beta1_exacth | 40 | 4.9 | 0.03 | 0 | – |

**Logged hyperparameters (checkpoint diagnostics); pile-up = share within 1 % of the directory-wide min / max**

| hyperparameter | method | n values | min | median | max | at min | at max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ls_a | ours_v2_beta1 | 12600 | 0.061 | 1.832 | 15.375 | 0 % | 0 % |
| ls_a | ours_v2_beta1_exacth | 12600 | 0.094 | 1.806 | 20.723 | 0 % | 0 % |
| ls_a | pbo_v2_beta1 | 12600 | 0.073 | 2.076 | 6.945 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_beta1 | 12600 | 0.159 | 1.933 | 10.185 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_beta1_exacth | 12600 | 0.063 | 1.888 | 10.719 | 0 % | 0 % |
| rho | ours_v2_beta1 | 600 | 0.219 | 1.123 | 205.063 | 0 % | 0 % |
| rho | ours_v2_beta1_exacth | 600 | 0.202 | 1.124 | 608.165 | 0 % | 0 % |
| rho | sim_design_composite_v2_beta1 | 600 | 0.259 | 1.391 | 37.938 | 0 % | 0 % |
| rho | sim_design_composite_v2_beta1_exacth | 600 | 0.236 | 1.380 | 33.281 | 0 % | 0 % |
| s2 | ours_v2_beta1 | 600 | 2.222 | 17.965 | 1000.000 | 0 % | 0 % |
| s2 | ours_v2_beta1_exacth | 600 | 1.973 | 18.127 | 1000.000 | 0 % | 1 % |
| s2 | pbo_v2_beta1 | 600 | 3.519 | 18.254 | 1000.000 | 0 % | 2 % |
| s2 | sim_design_composite_v2_beta1 | 600 | 2.665 | 15.932 | 1000.000 | 0 % | 0 % |
| s2 | sim_design_composite_v2_beta1_exacth | 600 | 2.129 | 18.277 | 333.842 | 0 % | 0 % |

**Logged model diagnostics at the final checkpoint (mean over seeds; computed by pmpbo, not re-derived)**

| task | method | slope Û | slope ĝĥ | slope â | corr â | corr Û | corr ĝĥ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | bope | – | 0.41 | – | – | 0.50 | 0.69 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | ours_v2_beta1 | 0.48 | 0.45 | 0.41 | 0.49 | 0.65 | 0.74 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | ours_v2_beta1_exacth | 0.45 | 0.50 | 0.37 | 0.54 | 0.68 | 0.89 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | pbo_eubo | – | – | – | – | 0.40 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | pbo_v2_beta1 | 0.61 | – | – | – | 0.76 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | sim_design_composite_v2_beta1 | 0.61 | 0.35 | 0.66 | 0.70 | 0.77 | 0.69 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 0.53 | 0.31 | 0.58 | 0.57 | 0.70 | 0.64 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | bope | – | 0.44 | – | – | 0.34 | 0.58 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | ours_v2_beta1 | 0.80 | 0.81 | 0.72 | 0.52 | 0.64 | 0.93 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | ours_v2_beta1_exacth | 1.40 | 0.63 | 1.43 | 0.55 | 0.64 | 0.85 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | pbo_eubo | – | – | – | – | 0.30 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | pbo_v2_beta1 | 0.47 | – | – | – | 0.74 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | sim_design_composite_v2_beta1 | 0.73 | 0.59 | 0.66 | 0.62 | 0.68 | 0.68 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 0.47 | 0.55 | 0.42 | 0.55 | 0.63 | 0.77 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | bope | – | 0.79 | – | – | 0.33 | 0.82 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | ours_v2_beta1 | 0.34 | 0.75 | 0.29 | 0.37 | 0.51 | 0.90 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | ours_v2_beta1_exacth | 0.38 | 0.77 | 0.33 | 0.43 | 0.53 | 0.84 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | pbo_eubo | – | – | – | – | 0.33 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | pbo_v2_beta1 | 0.21 | – | – | – | 0.52 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | 0.42 | 0.70 | 0.38 | 0.51 | 0.58 | 0.79 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 0.37 | 0.77 | 0.32 | 0.41 | 0.51 | 0.80 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | bope | – | 0.31 | – | – | 0.61 | 0.70 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | ours_v2_beta1 | 0.55 | 0.46 | 0.64 | 0.70 | 0.83 | 0.81 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | ours_v2_beta1_exacth | 0.71 | 0.49 | 0.82 | 0.74 | 0.84 | 0.84 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | pbo_eubo | – | – | – | – | 0.61 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | pbo_v2_beta1 | 0.36 | – | – | – | 0.83 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | sim_design_composite_v2_beta1 | 0.61 | 0.54 | 0.67 | 0.70 | 0.82 | 0.78 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 0.66 | 0.39 | 0.80 | 0.73 | 0.84 | 0.77 |

**Recommendations: cube corners and frozen recommendations**

| task | method | runs | final rec on exact vertex | final-rec coords exactly 0/1 | x* coords on bound | compared designs on vertex | frozen over 2nd half | never changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | bope | 10 | 0/10 | 55 % | 2/10 | – | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | ours_v2_beta1 | 10 | 0/10 | 35 % | 2/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0/10 | 43 % | 2/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | pbo_eubo | 10 | 0/10 | 36 % | 2/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | pbo_v2_beta1 | 10 | 0/10 | 39 % | 2/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0/10 | 35 % | 2/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0/10 | 41 % | 2/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | bope | 10 | 0/10 | 64 % | 11/20 | – | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | ours_v2_beta1 | 10 | 0/10 | 47 % | 11/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0/10 | 48 % | 11/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | pbo_eubo | 10 | 0/10 | 24 % | 11/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | pbo_v2_beta1 | 10 | 0/10 | 48 % | 11/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0/10 | 46 % | 11/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0/10 | 51 % | 11/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | bope | 10 | 0/10 | 65 % | 22/50 | – | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | ours_v2_beta1 | 10 | 0/10 | 32 % | 22/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0/10 | 41 % | 22/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | pbo_eubo | 10 | 0/10 | 5 % | 22/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | pbo_v2_beta1 | 10 | 0/10 | 24 % | 22/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0/10 | 37 % | 22/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0/10 | 35 % | 22/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | bope | 10 | 0/10 | 57 % | 1/4 | – | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | ours_v2_beta1 | 10 | 0/10 | 20 % | 1/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0/10 | 22 % | 1/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | pbo_eubo | 10 | 0/10 | 20 % | 1/4 | 13 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | pbo_v2_beta1 | 10 | 0/10 | 22 % | 1/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0/10 | 18 % | 1/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0/10 | 15 % | 1/4 | 0 % | 0 % | 0 % |

**Methods sharing a prefix of identical comparisons (same seed); expected when they share a code path and schedule**

| task | method 1 | method 2 | seeds | mean identical prefix (comparisons) | fully identical | identical recommendations |
| --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 1.0 | 0 | 0 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | sim_design_composite_v2_beta1_exacth | 10 | 1.0 | 0 | 0 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 53.6 | 3 | 3 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 | ours_v2_beta1_exacth | sim_design_composite_v2_beta1_exacth | 10 | 6.4 | 0 | 0 |

## F. Determinism (reruns) — NA

- **NA** determinism not checked in this invocation (use --rerun K --code-dir DIR)

## G. Statistics (independent recomputation) — WARN

- **WARN** 4 different tasks in this directory share λ = 1 (RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150; RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150; RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150; RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150): a summary or figure keyed by (λ, method) would overwrite or pool runs of different tasks — check the project's summary with --diff-summary
- **NA** no project summary given (--diff-summary FILE): the audit's tables were not diffed against the project's
- **INFO** statistics written to reports/v2E/v2_E5_da4_stats.csv (one row per task × method × checkpoint, and per method pair)
- **PASS** independent statistics computed per task for 4 task(s); nothing is pooled across tasks; paired differences use the seed intersection

**RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @50 | @100 | final @150 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1860 ± 0.0152 | 0.1754 ± 0.0179 | 0.1841 ± 0.0125 | 11.20 | 0.1693 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0302 ± 0.0044 | 0.0130 ± 0.0019 | 0.0114 ± 0.0013 | 0.69 | 0.0109 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0249 ± 0.0038 | 0.0181 ± 0.0027 | 0.0081 ± 0.0009 | 0.49 | 0.0088 |
| pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0340 ± 0.0090 | 0.0303 ± 0.0087 | 0.0230 ± 0.0076 | 1.40 | 0.0154 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0307 ± 0.0076 | 0.0209 ± 0.0032 | 0.0146 ± 0.0026 | 0.89 | 0.0128 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0169 ± 0.0026 | 0.0099 ± 0.0021 | 0.0117 ± 0.0028 | 0.71 | 0.0074 |
| sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0307 ± 0.0046 | 0.0162 ± 0.0035 | 0.0161 ± 0.0034 | 0.98 | 0.0142 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/lift10/err=0.3/b150 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.1728 ± 0.0132 | +10.51 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.1760 ± 0.0126 | +10.70 | 0/10 |
| bope − pbo_eubo | 10 | +0.1612 ± 0.0143 | +9.80 | 0/10 |
| bope − pbo_v2_beta1 | 10 | +0.1695 ± 0.0128 | +10.31 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.1724 ± 0.0130 | +10.48 | 0/10 |
| bope − sim_design_composite_v2_beta1_exacth | 10 | +0.1680 ± 0.0116 | +10.22 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | +0.0033 ± 0.0013 | +0.20 | 3/10 |
| ours_v2_beta1 − pbo_eubo | 10 | -0.0116 ± 0.0072 | -0.71 | 7/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | -0.0033 ± 0.0032 | -0.20 | 5/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0004 ± 0.0030 | -0.02 | 4/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0047 ± 0.0042 | -0.29 | 7/10 |
| ours_v2_beta1_exacth − pbo_eubo | 10 | -0.0149 ± 0.0074 | -0.91 | 9/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | -0.0065 ± 0.0032 | -0.40 | 7/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | -0.0036 ± 0.0026 | -0.22 | 6/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 10 | -0.0080 ± 0.0040 | -0.49 | 7/10 |
| pbo_eubo − pbo_v2_beta1 | 10 | +0.0083 ± 0.0087 | +0.51 | 5/10 |
| pbo_eubo − sim_design_composite_v2_beta1 | 10 | +0.0112 ± 0.0074 | +0.68 | 4/10 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 10 | +0.0069 ± 0.0093 | +0.42 | 4/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0029 ± 0.0041 | +0.18 | 5/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0015 ± 0.0039 | -0.09 | 5/10 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0044 ± 0.0046 | -0.27 | 7/10 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @50 | @100 | final @150 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1770 ± 0.0107 | 0.1935 ± 0.0062 | 0.1891 ± 0.0054 | 11.50 | 0.1916 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0478 ± 0.0063 | 0.0242 ± 0.0042 | 0.0243 ± 0.0045 | 1.48 | 0.0195 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0473 ± 0.0063 | 0.0247 ± 0.0036 | 0.0251 ± 0.0065 | 1.52 | 0.0143 |
| pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0651 ± 0.0046 | 0.0549 ± 0.0072 | 0.0505 ± 0.0072 | 3.07 | 0.0544 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0680 ± 0.0081 | 0.0346 ± 0.0066 | 0.0225 ± 0.0047 | 1.37 | 0.0175 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0535 ± 0.0050 | 0.0297 ± 0.0062 | 0.0197 ± 0.0036 | 1.20 | 0.0223 |
| sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0380 ± 0.0055 | 0.0211 ± 0.0049 | 0.0198 ± 0.0046 | 1.20 | 0.0157 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/lift20/err=0.3/b150 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.1648 ± 0.0060 | +10.02 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.1640 ± 0.0070 | +9.97 | 0/10 |
| bope − pbo_eubo | 10 | +0.1386 ± 0.0086 | +8.43 | 0/10 |
| bope − pbo_v2_beta1 | 10 | +0.1665 ± 0.0074 | +10.13 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.1694 ± 0.0063 | +10.30 | 0/10 |
| bope − sim_design_composite_v2_beta1_exacth | 10 | +0.1693 ± 0.0075 | +10.30 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | -0.0008 ± 0.0085 | -0.05 | 5/10 |
| ours_v2_beta1 − pbo_eubo | 10 | -0.0262 ± 0.0098 | -1.59 | 8/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | +0.0017 ± 0.0064 | +0.11 | 5/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0046 ± 0.0057 | +0.28 | 5/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0045 ± 0.0074 | +0.27 | 5/10 |
| ours_v2_beta1_exacth − pbo_eubo | 10 | -0.0254 ± 0.0078 | -1.54 | 9/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | +0.0026 ± 0.0078 | +0.16 | 4/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | +0.0054 ± 0.0079 | +0.33 | 4/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 10 | +0.0053 ± 0.0097 | +0.32 | 5/10 |
| pbo_eubo − pbo_v2_beta1 | 10 | +0.0279 ± 0.0073 | +1.70 | 1/10 |
| pbo_eubo − sim_design_composite_v2_beta1 | 10 | +0.0308 ± 0.0088 | +1.87 | 2/10 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 10 | +0.0307 ± 0.0102 | +1.87 | 2/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0028 ± 0.0055 | +0.17 | 4/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0028 ± 0.0073 | +0.17 | 5/10 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0001 ± 0.0044 | -0.00 | 4/10 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @50 | @100 | final @150 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.2052 ± 0.0183 | 0.2122 ± 0.0147 | 0.2191 ± 0.0141 | 13.32 | 0.1938 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0838 ± 0.0063 | 0.0630 ± 0.0048 | 0.0482 ± 0.0059 | 2.93 | 0.0452 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0679 ± 0.0061 | 0.0514 ± 0.0089 | 0.0468 ± 0.0058 | 2.85 | 0.0477 |
| pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1025 ± 0.0055 | 0.0844 ± 0.0049 | 0.0747 ± 0.0036 | 4.54 | 0.0710 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0947 ± 0.0039 | 0.0767 ± 0.0025 | 0.0734 ± 0.0053 | 4.47 | 0.0747 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0822 ± 0.0055 | 0.0627 ± 0.0082 | 0.0533 ± 0.0080 | 3.24 | 0.0568 |
| sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0777 ± 0.0063 | 0.0655 ± 0.0077 | 0.0561 ± 0.0071 | 3.41 | 0.0548 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/lift50/err=0.3/b150 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.1709 ± 0.0178 | +10.39 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.1722 ± 0.0165 | +10.47 | 0/10 |
| bope − pbo_eubo | 10 | +0.1444 ± 0.0125 | +8.78 | 0/10 |
| bope − pbo_v2_beta1 | 10 | +0.1457 ± 0.0165 | +8.86 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.1658 ± 0.0101 | +10.08 | 0/10 |
| bope − sim_design_composite_v2_beta1_exacth | 10 | +0.1630 ± 0.0173 | +9.91 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | +0.0013 ± 0.0099 | +0.08 | 4/10 |
| ours_v2_beta1 − pbo_eubo | 10 | -0.0266 ± 0.0079 | -1.61 | 8/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | -0.0253 ± 0.0077 | -1.54 | 9/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0051 ± 0.0131 | -0.31 | 6/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0079 ± 0.0099 | -0.48 | 9/10 |
| ours_v2_beta1_exacth − pbo_eubo | 10 | -0.0279 ± 0.0066 | -1.70 | 10/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | -0.0266 ± 0.0086 | -1.62 | 8/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | -0.0065 ± 0.0087 | -0.39 | 5/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 10 | -0.0092 ± 0.0077 | -0.56 | 6/10 |
| pbo_eubo − pbo_v2_beta1 | 10 | +0.0013 ± 0.0082 | +0.08 | 5/10 |
| pbo_eubo − sim_design_composite_v2_beta1 | 10 | +0.0214 ± 0.0078 | +1.30 | 3/10 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 10 | +0.0186 ± 0.0090 | +1.13 | 3/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0201 ± 0.0099 | +1.22 | 4/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0174 ± 0.0064 | +1.06 | 3/10 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0028 ± 0.0102 | -0.17 | 5/10 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @50 | @100 | final @150 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1483 ± 0.0018 | 0.1473 ± 0.0019 | 0.1469 ± 0.0021 | 8.93 | 0.1447 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0029 ± 0.0006 | 0.0025 ± 0.0005 | 0.0027 ± 0.0005 | 0.16 | 0.0024 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0126 ± 0.0037 | 0.0096 ± 0.0039 | 0.0100 ± 0.0042 | 0.61 | 0.0022 |
| pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0093 ± 0.0028 | 0.0082 ± 0.0029 | 0.0048 ± 0.0012 | 0.29 | 0.0034 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0048 ± 0.0018 | 0.0039 ± 0.0016 | 0.0028 ± 0.0016 | 0.17 | 0.0013 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0031 ± 0.0007 | 0.0021 ± 0.0007 | 0.0020 ± 0.0006 | 0.12 | 0.0013 |
| sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0050 ± 0.0018 | 0.0042 ± 0.0015 | 0.0043 ± 0.0017 | 0.26 | 0.0022 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b150 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.1442 ± 0.0024 | +8.77 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.1369 ± 0.0048 | +8.33 | 0/10 |
| bope − pbo_eubo | 10 | +0.1421 ± 0.0029 | +8.64 | 0/10 |
| bope − pbo_v2_beta1 | 10 | +0.1442 ± 0.0021 | +8.77 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.1449 ± 0.0023 | +8.81 | 0/10 |
| bope − sim_design_composite_v2_beta1_exacth | 10 | +0.1426 ± 0.0023 | +8.67 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | -0.0073 ± 0.0042 | -0.45 | 6/10 |
| ours_v2_beta1 − pbo_eubo | 10 | -0.0021 ± 0.0010 | -0.13 | 8/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | -0.0001 ± 0.0018 | -0.01 | 2/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0006 ± 0.0005 | +0.04 | 2/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0016 ± 0.0019 | -0.10 | 3/10 |
| ours_v2_beta1_exacth − pbo_eubo | 10 | +0.0052 ± 0.0043 | +0.32 | 6/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | +0.0072 ± 0.0049 | +0.44 | 3/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | +0.0080 ± 0.0042 | +0.48 | 3/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 10 | +0.0057 ± 0.0051 | +0.35 | 5/10 |
| pbo_eubo − pbo_v2_beta1 | 10 | +0.0020 ± 0.0021 | +0.12 | 2/10 |
| pbo_eubo − sim_design_composite_v2_beta1 | 10 | +0.0027 ± 0.0012 | +0.17 | 2/10 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 10 | +0.0005 ± 0.0023 | +0.03 | 3/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0007 ± 0.0017 | +0.04 | 6/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0016 ± 0.0025 | -0.09 | 5/10 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0023 ± 0.0018 | -0.14 | 4/10 |

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
