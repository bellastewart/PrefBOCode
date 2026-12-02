# Audit report — /pscratch/sd/i/istewart/prefbo_runs/v2_E5_da4_lam2

Generated 2026-11-30 15:26 by `audit/audit.py` (audit seed 20261130). Logs: 280 runs, 4 task(s). Code dir: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521` (snapshot bdad7f6e3f9c). Wall time 20 s.

## Verdict: **WARN**

| check | status | FAIL | CANNOT AUDIT | WARN | not checkable |
| --- | --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | WARN | 0 | 0 | 9 | 4 |
| B. Simulated human (calibration, orientation, dependence, query quality) | WARN | 0 | 0 | 12 | 0 |
| C. Information access and budgets | WARN | 0 | 0 | 5 | 1 |
| D. Completeness, balance, mixtures | WARN | 0 | 0 | 1 | 0 |
| E. Model health | WARN | 0 | 0 | 5 | 3 |
| F. Determinism (reruns) | NA | 0 | 0 | 0 | 1 |
| G. Statistics (independent recomputation) | WARN | 0 | 0 | 1 | 1 |
| H. Metamorphic tests on the code | NA | 0 | 0 | 0 | 1 |

## A. Ground truth (U, regret, optimum, reference levels) — WARN

- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150: near-deterministic human — sd(U)/s = 10.4, range(U)/s = 71, random pairs answered against the true order 3.8 % of the time; latent variance 109 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1847, centre 0.1634, BOPE floor 0.3422)
  - bope (0.3844, n = 10): centre, best of 97 random, best corner
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: boundary optimum — 10/20 coordinates of x* on a bound; best cube corner has regret 11.7 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: near-deterministic human — sd(U)/s = 10.0, range(U)/s = 75, random pairs answered against the true order 3.9 % of the time; latent variance 99 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1931, centre 0.1780, BOPE floor 0.3569)
  - bope (0.3848, n = 10): centre, best of 117 random, best corner
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150: near-deterministic human — sd(U)/s = 9.6, range(U)/s = 65, random pairs answered against the true order 4.2 % of the time; latent variance 92 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1972, centre 0.1832, BOPE floor 0.3621)
  - bope (0.4377, n = 10): centre, best of 177 random, best corner
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150: near-deterministic human — sd(U)/s = 12.6, range(U)/s = 83, random pairs answered against the true order 3.1 % of the time; latent variance 158 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.2269, centre 0.1390, BOPE floor 0.3178)
  - bope (0.3130, n = 10): centre, best of 85 random, best corner
- **NA** the lift matrix is not in the logs (field to add: `lift_matrix`)
- **NA** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **INFO** recomputed: U at 4200 recommendations (max |diff| 2.2e-16), 4200 regrets (max 3.3e-16), 9324 simulation outputs (max 3.3e-16), 0 oracle values (max 0.0e+00)
- **PASS** RE37: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150: logged c_a equals the audit's recomputation (1.115025149)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 4.4e-16)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 2.2e-16)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150: the code's lift matrix (4 x 10) satisfies its written definition (disjoint supports, variable j in group j, group sizes within one, rows sum to one, weight ratio ≤ 3)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = -2.78e-17)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150: logged u_opt agrees with the audit's own optimum (audit − log = 0.00e+00 = 0.0e+00 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150: reference levels written in the logs (`refs`: BOPE floor 0.34225, best corner 0.1847) agree with the audit's (0.34225, 0.18470) (lifted: floor is set-valued; logged 0.3422, audit's representative 0.3422)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: logged c_a equals the audit's recomputation (1.115025149)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 2.2e-16)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 2.2e-16)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: the code's lift matrix (4 x 20) satisfies its written definition (disjoint supports, variable j in group j, group sizes within one, rows sum to one, weight ratio ≤ 3)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = 0.00e+00)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: logged u_opt agrees with the audit's own optimum (audit − log = 5.55e-17 = 3.4e-15 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: reference levels written in the logs (`refs`: BOPE floor 0.35905, best corner 0.19278) agree with the audit's (0.35692, 0.19314) (lifted: floor is set-valued; logged 0.3590, audit's representative 0.3569) (best corner is a search bound at this dimension: logged 0.1928, audit 0.1931; the log has the better vertex)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150: logged c_a equals the audit's recomputation (1.115025149)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 2.2e-16)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 2.2e-16)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150: the code's lift matrix (4 x 50) satisfies its written definition (disjoint supports, variable j in group j, group sizes within one, rows sum to one, weight ratio ≤ 3)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = 0.00e+00)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150: logged u_opt agrees with the audit's own optimum (audit − log = 8.33e-17 = 5.1e-15 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150: reference levels written in the logs (`refs`: BOPE floor 0.36211, best corner 0.19715) agree with the audit's (0.36211, 0.19722) (lifted: floor is set-valued; logged 0.3621, audit's representative 0.3621) (best corner is a search bound at this dimension: logged 0.1972, audit 0.1972; the log has the better vertex)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150: logged c_a equals the audit's recomputation (1.115025149)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 4.4e-16)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 2.2e-16)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = 0.00e+00)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150: logged u_opt agrees with the audit's own optimum (audit − log = 2.78e-17 = 1.7e-15 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150: reference levels written in the logs (`refs`: BOPE floor 0.31785, best corner 0.22688) agree with the audit's (0.31785, 0.22688)

**Reference levels per task (regret in U units and in noise scales s; all from the audit's own optimum)**

| task | s | sd(U)/s | BT error, random pairs | x* coords on bound | BOPE floor | best corner | centre |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | 0.01644 | 10.4 | 3.8 % | 3/10 | 0.3422 (20.8 s) (set-valued argmax; group-constant representative) | 0.1847 (11.2 s) | 0.1634 (10 s) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | 0.01644 | 10.0 | 3.9 % | 10/20 | 0.3569 (21.7 s) (set-valued argmax; group-constant representative) | 0.1931 (11.7 s) (upper bound) | 0.1780 (11 s) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | 0.01644 | 9.6 | 4.2 % | 23/50 | 0.3621 (22.0 s) (set-valued argmax; group-constant representative) | 0.1972 (12.0 s) (upper bound) | 0.1832 (11 s) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | 0.01644 | 12.6 | 3.1 % | 0/4 | 0.3178 (19.3 s) | 0.2269 (13.8 s) | 0.1390 (8 s) |

**Methods against the reference levels (design count N = N_S + 2 N_D; 'seeds below' = seeds whose final regret is below the level)**

| task | method | seeds | mean final regret | N | E[best of N random] | seeds below best corner | seeds below BOPE floor | levels NOT beaten in mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | bope | 10 | 0.3844 | 97 | 0.0722 | 0/10 | 2/10 | centre, best of 97 random, best corner |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1 | 10 | 0.0118 | 332 | 0.0522 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0069 | 289 | 0.0541 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | pbo_eubo | 10 | 0.0167 | 300 | 0.0536 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0121 | 300 | 0.0536 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0.0093 | 337 | 0.0520 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0150 | 300 | 0.0536 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | bope | 10 | 0.3848 | 117 | 0.0965 | 0/10 | 2/10 | centre, best of 117 random, best corner |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | 10 | 0.0236 | 337 | 0.0818 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0323 | 282 | 0.0840 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | pbo_eubo | 10 | 0.0486 | 300 | 0.0832 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0401 | 300 | 0.0832 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0.0254 | 355 | 0.0811 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0339 | 300 | 0.0832 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | bope | 10 | 0.4377 | 177 | 0.1035 | 0/10 | 0/10 | centre, best of 177 random, best corner |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | 10 | 0.0576 | 388 | 0.0958 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0484 | 281 | 0.0987 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | pbo_eubo | 10 | 0.0844 | 300 | 0.0981 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0811 | 300 | 0.0981 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0.0600 | 406 | 0.0954 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0551 | 300 | 0.0981 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | bope | 10 | 0.3130 | 85 | 0.0328 | 0/10 | 6/10 | centre, best of 85 random, best corner |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | ours_v2_beta1 | 10 | 0.0033 | 328 | 0.0159 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0043 | 272 | 0.0176 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | pbo_eubo | 10 | 0.0132 | 300 | 0.0167 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0019 | 300 | 0.0167 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0.0031 | 330 | 0.0159 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0029 | 300 | 0.0167 | 10/10 | 10/10 | – |

## B. Simulated human (calibration, orientation, dependence, query quality) — WARN

- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150: ours_v2_beta1 [D] 24 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150: pbo_v2_beta1 [D] 20 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150: sim_design_composite_v2_beta1_exacth [D] 20 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150: ours_v2_beta1 [D] 29 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150: ours_v2_beta1_exacth [D] 29 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150: pbo_v2_beta1 [D] 25 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150: sim_design_composite_v2_beta1 [D] 30 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150: sim_design_composite_v2_beta1_exacth [D] 35 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150: for 4 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 87 % (median |gap| 15.4 s); ours_v2_beta1 [O] 79 % (median |gap| 6.6 s); ours_v2_beta1_exacth [O] 85 % (median |gap| 8.1 s); pbo_eubo [D] 61 % (median |gap| 5.2 s)
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: for 4 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 89 % (median |gap| 15.5 s); ours_v2_beta1 [O] 76 % (median |gap| 5.1 s); ours_v2_beta1_exacth [O] 82 % (median |gap| 6.3 s); pbo_eubo [D] 57 % (median |gap| 4.2 s)
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 85 % (median |gap| 13.9 s); ours_v2_beta1 [O] 51 % (median |gap| 3.1 s); ours_v2_beta1_exacth [O] 71 % (median |gap| 4.3 s)
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150: for 4 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 86 % (median |gap| 14.0 s); ours_v2_beta1 [O] 100 % (median |gap| 12.1 s); ours_v2_beta1_exacth [O] 99 % (median |gap| 11.1 s); pbo_eubo [D] 70 % (median |gap| 26.2 s)
- PASS × 38 (e.g. RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150: bope [O] n = 1500: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.31, agreement 0.963 vs expected 0.961, scale multiplier 1.11))
- **PASS** all O-comparisons pooled (n = 6593, 1500 independent human draws (seed × comparison index) shared across runs): cluster-robust z = -0.25, p = 0.799 (naive z assuming independent runs: -0.30)
- **PASS** all D-comparisons pooled (n = 35407, 1500 independent human draws (seed × comparison index) shared across runs): cluster-robust z = +0.03, p = 0.976 (naive z assuming independent runs: +0.11)

**Simulated human: calibration, orientation, dependence (per task, method, query type)**

| task | method | type | n | observed P(first) | expected | z | agreement with true order (obs / exp) | fitted 1/s multiplier | dependence on a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | bope | O | 1500 | 0.508 | 0.507 | +0.31 (z) | 0.963 / 0.961 | 1.11 (p=0.48) | weight of a: -0.01 (should be 0; LR p = 0.71; logL(g) − logL(g + a) = +1450.2) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1 | D | 1462 | 0.515 | 0.512 | +0.25 (z) | 0.720 / 0.715 | 1.05 (p=0.58) | weight of a: 1.01 (should be 1; LR p = 0.92; logL(U) − logL(g∘h only) = +426.6) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1 | O | 38 | 0.553 | 0.544 | +0.26 (MC) | 0.974 / 0.942 | 3.44 (p=0.11) | weight of a: -0.01 (should be 0; LR p = 0.87; logL(g) − logL(g + a) = +49.3) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1_exacth | D | 1446 | 0.498 | 0.495 | +0.31 (z) | 0.719 / 0.714 | 1.12 (p=0.15) | weight of a: 1.01 (should be 1; LR p = 0.88; logL(U) − logL(g∘h only) = +424.2) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1_exacth | O | 54 | 0.444 | 0.451 | -0.29 (MC) | 0.963 / 0.966 | 0.90 (p=0.83) | weight of a: -0.06 (should be 0; LR p = 0.41; logL(g) − logL(g + a) = +45.4) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | pbo_eubo | D | 1500 | 0.483 | 0.485 | -0.23 (z) | 0.893 / 0.886 | 1.02 (p=0.84) | weight of a: 0.99 (should be 1; LR p = 0.85; logL(U) − logL(g∘h only) = +287.8) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 0.515 | 0.519 | -0.41 (z) | 0.715 / 0.724 | 1.03 (p=0.68) | weight of a: 1.06 (should be 1; LR p = 0.25; logL(U) − logL(g∘h only) = +448.2) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 0.519 | 0.502 | +1.68 (z) | 0.739 / 0.738 | 1.02 (p=0.83) | weight of a: 1.04 (should be 1; LR p = 0.45; logL(U) − logL(g∘h only) = +520.2) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 0.505 | 0.503 | +0.24 (z) | 0.711 / 0.737 | 0.90 (p=0.17) | weight of a: 1.05 (should be 1; LR p = 0.45; logL(U) − logL(g∘h only) = +440.7) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | bope | O | 1500 | 0.496 | 0.497 | -0.40 (z) | 0.972 / 0.969 | 1.45 (p=0.02) | weight of a: -0.02 (should be 0; LR p = 0.37; logL(g) − logL(g + a) = +1687.7) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | D | 1421 | 0.512 | 0.515 | -0.33 (z) | 0.728 / 0.739 | 0.99 (p=0.87) | weight of a: 1.01 (should be 1; LR p = 0.83; logL(U) − logL(g∘h only) = +390.5) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | O | 79 | 0.544 | 0.544 | +0.02 (MC) | 0.987 / 0.949 | 18.75 (p=0.0067) | weight of a: 0.03 (should be 0; LR p = 0.34; logL(g) − logL(g + a) = +161.2) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1_exacth | D | 1412 | 0.506 | 0.504 | +0.28 (z) | 0.749 / 0.766 | 0.94 (p=0.38) | weight of a: 0.96 (should be 1; LR p = 0.46; logL(U) − logL(g∘h only) = +441.6) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1_exacth | O | 88 | 0.534 | 0.586 | -2.76 (MC) | 0.955 / 0.957 | 1.16 (p=0.66) | weight of a: -0.07 (should be 0; LR p = 0.12; logL(g) − logL(g + a) = +159.2) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | pbo_eubo | D | 1500 | 0.498 | 0.509 | -1.59 (z) | 0.882 / 0.886 | 1.03 (p=0.64) | weight of a: 0.95 (should be 1; LR p = 0.51; logL(U) − logL(g∘h only) = +270.1) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 0.523 | 0.524 | -0.17 (z) | 0.739 / 0.752 | 0.92 (p=0.22) | weight of a: 1.01 (should be 1; LR p = 0.86; logL(U) − logL(g∘h only) = +403.2) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 0.536 | 0.527 | +0.88 (z) | 0.751 / 0.763 | 0.96 (p=0.54) | weight of a: 1.05 (should be 1; LR p = 0.41; logL(U) − logL(g∘h only) = +579.6) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 0.506 | 0.507 | -0.14 (z) | 0.735 / 0.754 | 0.90 (p=0.12) | weight of a: 0.90 (should be 1; LR p = 0.032; logL(U) − logL(g∘h only) = +465.9) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | bope | O | 1500 | 0.484 | 0.493 | -2.11 (z) | 0.961 / 0.960 | 0.98 (p=0.84) | weight of a: 0.01 (should be 0; LR p = 0.31; logL(g) − logL(g + a) = +3729.3) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | D | 1416 | 0.506 | 0.520 | -1.43 (z) | 0.749 / 0.761 | 0.91 (p=0.16) | weight of a: 0.91 (should be 1; LR p = 0.15; logL(U) − logL(g∘h only) = +399.4) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | O | 84 | 0.655 | 0.613 | +1.31 (MC) | 0.845 / 0.881 | 0.84 (p=0.39) | weight of a: 0.05 (should be 0; LR p = 0.17; logL(g) − logL(g + a) = +156.0) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1_exacth | D | 1404 | 0.507 | 0.512 | -0.42 (z) | 0.761 / 0.752 | 1.02 (p=0.82) | weight of a: 0.99 (should be 1; LR p = 0.9; logL(U) − logL(g∘h only) = +399.2) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1_exacth | O | 96 | 0.448 | 0.403 | +1.85 (MC) | 0.927 / 0.921 | 0.90 (p=0.61) | weight of a: -0.03 (should be 0; LR p = 0.34; logL(g) − logL(g + a) = +252.9) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | pbo_eubo | D | 1500 | 0.498 | 0.485 | +1.59 (z) | 0.857 / 0.857 | 0.99 (p=0.93) | weight of a: 0.99 (should be 1; LR p = 0.9; logL(U) − logL(g∘h only) = +463.7) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 0.531 | 0.527 | +0.39 (z) | 0.744 / 0.753 | 0.86 (p=0.037) | weight of a: 0.91 (should be 1; LR p = 0.13; logL(U) − logL(g∘h only) = +365.0) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 0.494 | 0.508 | -1.34 (z) | 0.747 / 0.755 | 1.01 (p=0.86) | weight of a: 0.96 (should be 1; LR p = 0.51; logL(U) − logL(g∘h only) = +453.9) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 0.519 | 0.518 | +0.17 (z) | 0.752 / 0.750 | 1.09 (p=0.22) | weight of a: 1.06 (should be 1; LR p = 0.3; logL(U) − logL(g∘h only) = +507.3) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | bope | O | 1500 | 0.497 | 0.493 | +0.92 (z) | 0.956 / 0.950 | 1.11 (p=0.49) | weight of a: -0.02 (should be 0; LR p = 0.37; logL(g) − logL(g + a) = +1161.2) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | ours_v2_beta1 | D | 1485 | 0.521 | 0.516 | +0.49 (z) | 0.671 / 0.661 | 1.12 (p=0.25) | weight of a: 1.04 (should be 1; LR p = 0.39; logL(U) − logL(g∘h only) = +447.8) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | ours_v2_beta1 | O | 15 | 0.600 | 0.598 | +0.16 (MC) | 1.000 / 0.997 | 16.52 (p=0.75) | weight of a: 0.23 (should be 0; LR p = 0.78; logL(g) − logL(g + a) = -0.0) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | ours_v2_beta1_exacth | D | 1361 | 0.503 | 0.512 | -0.72 (z) | 0.677 / 0.680 | 1.06 (p=0.57) | weight of a: 1.05 (should be 1; LR p = 0.28; logL(U) − logL(g∘h only) = +437.1) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | ours_v2_beta1_exacth | O | 139 | 0.496 | 0.494 | +0.56 (MC) | 0.993 / 0.995 | 1.00 (p=1) | weight of a: 0.02 (should be 0; LR p = 0.85; logL(g) − logL(g + a) = +18.6) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | pbo_eubo | D | 1500 | 0.491 | 0.500 | -1.31 (z) | 0.892 / 0.900 | 0.86 (p=0.17) | weight of a: 0.89 (should be 1; LR p = 0.1; logL(U) − logL(g∘h only) = +149.0) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 0.531 | 0.520 | +1.00 (z) | 0.673 / 0.677 | 1.02 (p=0.81) | weight of a: 1.00 (should be 1; LR p = 0.93; logL(U) − logL(g∘h only) = +442.4) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 0.513 | 0.510 | +0.24 (z) | 0.694 / 0.688 | 1.03 (p=0.77) | weight of a: 1.01 (should be 1; LR p = 0.74; logL(U) − logL(g∘h only) = +442.6) |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 0.497 | 0.495 | +0.20 (z) | 0.701 / 0.701 | 1.04 (p=0.69) | weight of a: 1.04 (should be 1; LR p = 0.39; logL(U) − logL(g∘h only) = +559.2) |

**Query quality**

| task | method | type | n | foregone (|gap| > 3 s) | median |gap| / s | near-duplicate | repeated pair | comparison designs on a cube vertex |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | bope | O | 1500 | 87 % | 15.4 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1 | D | 1462 | 22 % | 0.6 | 0.0 % | 24 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1 | O | 38 | 79 % | 6.6 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1_exacth | D | 1446 | 22 % | 0.6 | 0.0 % | 18 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1_exacth | O | 54 | 85 % | 8.1 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | pbo_eubo | D | 1500 | 61 % | 5.2 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 24 % | 0.7 | 0.0 % | 20 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 24 % | 0.8 | 0.0 % | 16 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 27 % | 0.7 | 0.0 % | 20 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | bope | O | 1500 | 89 % | 15.5 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | D | 1421 | 23 % | 0.9 | 0.0 % | 8 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | O | 79 | 76 % | 5.1 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1_exacth | D | 1412 | 30 % | 1.0 | 0.0 % | 8 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1_exacth | O | 88 | 82 % | 6.3 | 0.0 % | 5 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | pbo_eubo | D | 1500 | 57 % | 4.2 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 24 % | 0.9 | 0.0 % | 7 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 28 % | 1.0 | 0.0 % | 8 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 26 % | 1.0 | 0.0 % | 9 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | bope | O | 1500 | 85 % | 13.9 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | D | 1416 | 25 % | 1.0 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | O | 84 | 51 % | 3.1 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1_exacth | D | 1404 | 24 % | 0.9 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1_exacth | O | 96 | 71 % | 4.3 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | pbo_eubo | D | 1500 | 49 % | 2.8 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 25 % | 0.9 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 25 % | 0.9 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 24 % | 0.9 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | bope | O | 1500 | 86 % | 14.0 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | ours_v2_beta1 | D | 1485 | 15 % | 0.3 | 0.0 % | 29 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | ours_v2_beta1 | O | 15 | 100 % | 12.1 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | ours_v2_beta1_exacth | D | 1361 | 20 % | 0.4 | 0.0 % | 29 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | ours_v2_beta1_exacth | O | 139 | 99 % | 11.1 | 0.0 % | 1 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | pbo_eubo | D | 1500 | 70 % | 26.2 | 0.0 % | 0 % | 9 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 18 % | 0.4 | 0.0 % | 25 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 23 % | 0.4 | 0.0 % | 30 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 24 % | 0.5 | 0.0 % | 35 % | 0 % |

**Binned reliability, all O-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 2758 | 0.001 | 0.001 | +1.96 |
| [0.02, 0.10) | 166 | 0.053 | 0.036 | -1.00 |
| [0.10, 0.30) | 147 | 0.190 | 0.177 | -0.40 |
| [0.30, 0.50) | 223 | 0.415 | 0.377 | -1.16 |
| [0.50, 0.70) | 244 | 0.581 | 0.590 | +0.30 |
| [0.70, 0.90) | 136 | 0.807 | 0.816 | +0.28 |
| [0.90, 0.98) | 152 | 0.948 | 0.974 | +1.43 |
| [0.98, 1.00) | 2767 | 0.999 | 0.999 | -0.42 |

**Binned reliability, all D-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 4216 | 0.002 | 0.003 | +1.41 |
| [0.02, 0.10) | 1488 | 0.053 | 0.057 | +0.65 |
| [0.10, 0.30) | 3133 | 0.209 | 0.206 | -0.44 |
| [0.30, 0.50) | 8604 | 0.422 | 0.432 | +1.88 |
| [0.50, 0.70) | 8501 | 0.579 | 0.569 | -1.89 |
| [0.70, 0.90) | 3013 | 0.791 | 0.797 | +0.78 |
| [0.90, 0.98) | 1518 | 0.945 | 0.939 | -1.09 |
| [0.98, 1.00) | 4934 | 0.998 | 0.998 | +0.12 |

## C. Information access and budgets — WARN

- **WARN** exact_h runs present ({'ours_v2_beta1_exacth': 40, 'sim_design_composite_v2_beta1_exacth': 40}): these read the TRUE h(x) at any design without a simulation being counted (N_S = 0 in the log). They are diagnostics with unlimited simulator access, not methods at the protocol's budget; never rank them with the others
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150: simulation counts differ across simulator-based methods (mean N_S: {'bope': '97.0', 'ours_v2_beta1': '39.9', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '37.2', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: simulation counts differ across simulator-based methods (mean N_S: {'bope': '117.0', 'ours_v2_beta1': '52.4', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '54.8', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150: simulation counts differ across simulator-based methods (mean N_S: {'bope': '177.0', 'ours_v2_beta1': '104.7', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '106.3', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150: simulation counts differ across simulator-based methods (mean N_S: {'bope': '85.0', 'ours_v2_beta1': '30.9', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '30.2', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **NA** λ-invariance of methods without design comparisons: no such method was run independently at two values of λ in this directory
- **PASS** per-run information access, counts and budgets: 0 violation(s) in 280 runs
- **PASS** initial designs identical across methods (and λ) for the same problem/dimension/seed: 40/40 (problem, seed) cells consistent

**Query counts per task and method (mean [min–max] over seeds)**

| task | method | runs | N_S | N_O | N_D |
| --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | bope | 10 | 97.0 [97–97] | 150.0 [150–150] | 0.0 [0–0] |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1 | 10 | 39.9 [31–57] | 3.8 [2–6] | 146.2 [144–148] |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 5.4 [2–9] | 144.6 [141–148] |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | pbo_eubo | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 37.2 [30–44] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | bope | 10 | 117.0 [117–117] | 150.0 [150–150] | 0.0 [0–0] |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | 10 | 52.4 [44–66] | 7.9 [2–15] | 142.1 [135–148] |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 8.8 [2–16] | 141.2 [134–148] |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | pbo_eubo | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 54.8 [43–69] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | bope | 10 | 177.0 [177–177] | 150.0 [150–150] | 0.0 [0–0] |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | 10 | 104.7 [102–109] | 8.4 [3–21] | 141.6 [129–147] |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 9.6 [3–18] | 140.4 [132–147] |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | pbo_eubo | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 106.3 [102–118] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | bope | 10 | 85.0 [85–85] | 150.0 [150–150] | 0.0 [0–0] |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | ours_v2_beta1 | 10 | 30.9 [20–59] | 1.5 [0–5] | 148.5 [145–150] |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 13.9 [1–66] | 136.1 [84–149] |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | pbo_eubo | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 30.2 [16–85] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |

## D. Completeness, balance, mixtures — WARN

- **WARN** mixed engines in one directory: {'pilot': ['bope', 'pbo_eubo'], 'v2': ['ours_v2_beta1', 'ours_v2_beta1_exacth', 'pbo_v2_beta1', 'sim_design_composite_v2_beta1', 'sim_design_composite_v2_beta1_exacth']}
- **PASS** 280/280 logs have the full checkpoint sequence
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150: 7 methods, identical seed set (10 seeds) for all
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: 7 methods, identical seed set (10 seeds) for all
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150: 7 methods, identical seed set (10 seeds) for all
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150: 7 methods, identical seed set (10 seeds) for all
- **PASS** all 280 runs of the task list (lines for this directory) have a log
- **PASS** library versions: 1 distinct set(s)
- **PASS** one thread count (1) for all runs
- **PASS** one code version for all logs: 584c521550c7dbea (written over 51 min)

**Seeds present per task and method**

| task | method | n | seeds | missing vs union |
| --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |

## E. Model health — WARN

- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150: amplitude shrinkage at the final checkpoint for 5 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.41; ours_v2_beta1_exacth: slope_U = 0.48, slope_gh = 0.46, slope_a = 0.47; pbo_v2_beta1: slope_U = 0.41; sim_design_composite_v2_beta1: slope_U = 0.45, slope_gh = 0.28, slope_a = 0.46; sim_design_composite_v2_beta1_exacth: slope_gh = 0.45
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150: amplitude shrinkage at the final checkpoint for 5 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.44; ours_v2_beta1: slope_U = 0.47, slope_a = 0.46; pbo_v2_beta1: slope_U = 0.34; sim_design_composite_v2_beta1: slope_gh = 0.44; sim_design_composite_v2_beta1_exacth: slope_gh = 0.45
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150: amplitude shrinkage at the final checkpoint for 5 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.36, slope_a = 0.34; ours_v2_beta1_exacth: slope_U = 0.29, slope_a = 0.27; pbo_v2_beta1: slope_U = 0.21; sim_design_composite_v2_beta1: slope_U = 0.39, slope_a = 0.38; sim_design_composite_v2_beta1_exacth: slope_U = 0.39, slope_gh = 0.45, slope_a = 0.38
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150: amplitude shrinkage at the final checkpoint for 6 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.31; ours_v2_beta1: slope_U = 0.47, slope_gh = 0.31; ours_v2_beta1_exacth: slope_U = 0.49, slope_gh = 0.39; pbo_v2_beta1: slope_U = 0.37; sim_design_composite_v2_beta1: slope_U = 0.43, slope_gh = 0.32, slope_a = 0.48; sim_design_composite_v2_beta1_exacth: slope_gh = 0.37
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 4/10 seeds and identical recommendations at every checkpoint in 4/10 — the two settings do not differ in effect
- **NA** hyperparameter bounds/priors are not logged: pile-up at the directory-wide extreme is used as a proxy for 'at bound'
- **NA** identical-queries-across-λ: only one λ per method in this directory
- **NA** fields absent from the logs that would make model-health checks direct: `hyperparameters` (kernel hyperparameters after every fit, with their bounds/priors); `fit_log` (per-fit convergence flag, iterations, gradient norm); `env` (OMP/MKL thread env, hostname, device)
- **INFO** identical-trajectory test across methods done for every method pair with common seeds
- **PASS** non-finite values: 0 log(s) affected

**Fit status (as logged)**

| method | runs | non-converged fits / run | per human comparison | fit exceptions | other events |
| --- | --- | --- | --- | --- | --- |
| bope | 40 | 0.0 | 0.00 | 0 | – |
| ours_v2_beta1 | 40 | 4.7 | 0.03 | 0 | – |
| ours_v2_beta1_exacth | 40 | 6.2 | 0.04 | 0 | – |
| pbo_eubo | 40 | 11.2 | 0.07 | 0 | – |
| pbo_v2_beta1 | 40 | 0.6 | 0.00 | 0 | – |
| sim_design_composite_v2_beta1 | 40 | 6.4 | 0.04 | 0 | – |
| sim_design_composite_v2_beta1_exacth | 40 | 7.8 | 0.05 | 0 | – |

**Logged hyperparameters (checkpoint diagnostics); pile-up = share within 1 % of the directory-wide min / max**

| hyperparameter | method | n values | min | median | max | at min | at max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ls_a | ours_v2_beta1 | 12600 | 0.134 | 2.050 | 9.781 | 0 % | 0 % |
| ls_a | ours_v2_beta1_exacth | 12600 | 0.144 | 1.999 | 23.401 | 0 % | 0 % |
| ls_a | pbo_v2_beta1 | 12600 | 0.049 | 2.213 | 8.074 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_beta1 | 12600 | 0.133 | 2.225 | 9.437 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_beta1_exacth | 12600 | 0.120 | 2.173 | 10.453 | 0 % | 0 % |
| rho | ours_v2_beta1 | 600 | 0.334 | 2.232 | 35.116 | 0 % | 0 % |
| rho | ours_v2_beta1_exacth | 600 | 0.441 | 2.360 | 237.776 | 0 % | 0 % |
| rho | sim_design_composite_v2_beta1 | 600 | 0.309 | 2.344 | 112.046 | 0 % | 0 % |
| rho | sim_design_composite_v2_beta1_exacth | 600 | 0.189 | 2.875 | 449.620 | 0 % | 0 % |
| s2 | ours_v2_beta1 | 600 | 1.722 | 18.241 | 371.719 | 0 % | 0 % |
| s2 | ours_v2_beta1_exacth | 600 | 1.953 | 19.150 | 1000.000 | 0 % | 0 % |
| s2 | pbo_v2_beta1 | 600 | 2.940 | 21.311 | 1000.000 | 0 % | 0 % |
| s2 | sim_design_composite_v2_beta1 | 600 | 2.665 | 16.191 | 692.895 | 0 % | 0 % |
| s2 | sim_design_composite_v2_beta1_exacth | 600 | 2.439 | 20.432 | 1000.000 | 0 % | 0 % |

**Logged model diagnostics at the final checkpoint (mean over seeds; computed by pmpbo, not re-derived)**

| task | method | slope Û | slope ĝĥ | slope â | corr â | corr Û | corr ĝĥ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | bope | – | 0.41 | – | – | 0.40 | 0.69 |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1 | 0.55 | 0.52 | 0.55 | 0.76 | 0.79 | 0.80 |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1_exacth | 0.48 | 0.46 | 0.47 | 0.79 | 0.82 | 0.84 |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | pbo_eubo | – | – | – | – | 0.60 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | pbo_v2_beta1 | 0.41 | – | – | – | 0.83 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1 | 0.45 | 0.28 | 0.46 | 0.74 | 0.79 | 0.61 |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 0.73 | 0.45 | 0.75 | 0.76 | 0.79 | 0.64 |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | bope | – | 0.44 | – | – | 0.26 | 0.58 |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | 0.47 | 0.63 | 0.46 | 0.76 | 0.78 | 0.86 |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1_exacth | 1.21 | 0.69 | 1.20 | 0.72 | 0.75 | 0.82 |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | pbo_eubo | – | – | – | – | 0.41 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | pbo_v2_beta1 | 0.34 | – | – | – | 0.73 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1 | 0.52 | 0.44 | 0.52 | 0.76 | 0.75 | 0.70 |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 0.70 | 0.45 | 0.70 | 0.74 | 0.76 | 0.78 |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | bope | – | 0.79 | – | – | 0.24 | 0.82 |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | 0.36 | 0.91 | 0.34 | 0.72 | 0.73 | 0.82 |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1_exacth | 0.29 | 0.68 | 0.27 | 0.66 | 0.68 | 0.91 |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | pbo_eubo | – | – | – | – | 0.30 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | pbo_v2_beta1 | 0.21 | – | – | – | 0.68 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | 0.39 | 0.57 | 0.38 | 0.77 | 0.76 | 0.60 |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 0.39 | 0.45 | 0.38 | 0.74 | 0.75 | 0.71 |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | bope | – | 0.31 | – | – | 0.54 | 0.70 |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | ours_v2_beta1 | 0.47 | 0.31 | 0.53 | 0.83 | 0.88 | 0.81 |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | ours_v2_beta1_exacth | 0.49 | 0.39 | 0.54 | 0.76 | 0.81 | 0.69 |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | pbo_eubo | – | – | – | – | 0.63 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | pbo_v2_beta1 | 0.37 | – | – | – | 0.89 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1 | 0.43 | 0.32 | 0.48 | 0.82 | 0.85 | 0.76 |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 0.50 | 0.37 | 0.56 | 0.83 | 0.88 | 0.80 |

**Recommendations: cube corners and frozen recommendations**

| task | method | runs | final rec on exact vertex | final-rec coords exactly 0/1 | x* coords on bound | compared designs on vertex | frozen over 2nd half | never changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | bope | 10 | 0/10 | 55 % | 3/10 | – | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1 | 10 | 0/10 | 34 % | 3/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0/10 | 42 % | 3/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | pbo_eubo | 10 | 0/10 | 26 % | 3/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | pbo_v2_beta1 | 10 | 0/10 | 38 % | 3/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0/10 | 39 % | 3/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0/10 | 36 % | 3/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | bope | 10 | 0/10 | 64 % | 10/20 | – | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | 10 | 0/10 | 49 % | 10/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0/10 | 54 % | 10/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | pbo_eubo | 10 | 0/10 | 26 % | 10/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | pbo_v2_beta1 | 10 | 0/10 | 48 % | 10/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0/10 | 52 % | 10/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0/10 | 50 % | 10/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | bope | 10 | 0/10 | 65 % | 23/50 | – | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | 10 | 0/10 | 40 % | 23/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0/10 | 42 % | 23/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | pbo_eubo | 10 | 0/10 | 11 % | 23/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | pbo_v2_beta1 | 10 | 0/10 | 30 % | 23/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0/10 | 47 % | 23/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0/10 | 48 % | 23/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | bope | 10 | 0/10 | 57 % | 0/4 | – | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | ours_v2_beta1 | 10 | 0/10 | 2 % | 0/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0/10 | 0 % | 0/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | pbo_eubo | 10 | 0/10 | 12 % | 0/4 | 9 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | pbo_v2_beta1 | 10 | 0/10 | 0 % | 0/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0/10 | 2 % | 0/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0/10 | 0 % | 0/4 | 0 % | 0 % | 0 % |

**Methods sharing a prefix of identical comparisons (same seed); expected when they share a code path and schedule**

| task | method 1 | method 2 | seeds | mean identical prefix (comparisons) | fully identical | identical recommendations |
| --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 1.0 | 0 | 0 |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | sim_design_composite_v2_beta1_exacth | 10 | 1.0 | 0 | 0 |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 60.8 | 4 | 4 |
| RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 | ours_v2_beta1_exacth | sim_design_composite_v2_beta1_exacth | 10 | 5.9 | 0 | 0 |

## F. Determinism (reruns) — NA

- **NA** determinism not checked in this invocation (use --rerun K --code-dir DIR)

## G. Statistics (independent recomputation) — WARN

- **WARN** 4 different tasks in this directory share λ = 2 (RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150; RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150; RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150; RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150): a summary or figure keyed by (λ, method) would overwrite or pool runs of different tasks — check the project's summary with --diff-summary
- **NA** no project summary given (--diff-summary FILE): the audit's tables were not diffed against the project's
- **INFO** statistics written to reports/v2E/v2_E5_da4_lam2_stats.csv (one row per task × method × checkpoint, and per method pair)
- **PASS** independent statistics computed per task for 4 task(s); nothing is pooled across tasks; paired differences use the seed intersection

**RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @50 | @100 | final @150 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.3870 ± 0.0305 | 0.3671 ± 0.0363 | 0.3844 ± 0.0249 | 23.38 | 0.3565 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0355 ± 0.0082 | 0.0140 ± 0.0023 | 0.0118 ± 0.0025 | 0.72 | 0.0107 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0321 ± 0.0075 | 0.0091 ± 0.0024 | 0.0069 ± 0.0013 | 0.42 | 0.0064 |
| pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0521 ± 0.0122 | 0.0304 ± 0.0086 | 0.0167 ± 0.0033 | 1.02 | 0.0144 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0373 ± 0.0089 | 0.0124 ± 0.0041 | 0.0121 ± 0.0042 | 0.73 | 0.0087 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0244 ± 0.0045 | 0.0153 ± 0.0045 | 0.0093 ± 0.0012 | 0.57 | 0.0105 |
| sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0362 ± 0.0075 | 0.0158 ± 0.0021 | 0.0150 ± 0.0021 | 0.91 | 0.0145 |

**RE37/chebyshev/bump[0,1,2,3]/lam=2/lift10/err=0.3/b150 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.3726 ± 0.0239 | +22.66 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.3775 ± 0.0254 | +22.96 | 0/10 |
| bope − pbo_eubo | 10 | +0.3677 ± 0.0226 | +22.36 | 0/10 |
| bope − pbo_v2_beta1 | 10 | +0.3724 ± 0.0221 | +22.64 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.3751 ± 0.0249 | +22.81 | 0/10 |
| bope − sim_design_composite_v2_beta1_exacth | 10 | +0.3695 ± 0.0254 | +22.47 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | +0.0049 ± 0.0031 | +0.30 | 3/10 |
| ours_v2_beta1 − pbo_eubo | 10 | -0.0049 ± 0.0032 | -0.30 | 7/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | -0.0003 ± 0.0037 | -0.02 | 6/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0025 ± 0.0031 | +0.15 | 5/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0032 ± 0.0025 | -0.19 | 6/10 |
| ours_v2_beta1_exacth − pbo_eubo | 10 | -0.0098 ± 0.0037 | -0.60 | 9/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | -0.0051 ± 0.0044 | -0.31 | 5/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | -0.0024 ± 0.0017 | -0.14 | 6/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 10 | -0.0080 ± 0.0025 | -0.49 | 9/10 |
| pbo_eubo − pbo_v2_beta1 | 10 | +0.0047 ± 0.0029 | +0.28 | 5/10 |
| pbo_eubo − sim_design_composite_v2_beta1 | 10 | +0.0074 ± 0.0038 | +0.45 | 3/10 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 10 | +0.0018 ± 0.0042 | +0.11 | 4/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0028 ± 0.0046 | +0.17 | 5/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0029 ± 0.0047 | -0.18 | 8/10 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0057 ± 0.0032 | -0.34 | 7/10 |

**RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @50 | @100 | final @150 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.3603 ± 0.0219 | 0.3936 ± 0.0122 | 0.3848 ± 0.0106 | 23.40 | 0.3915 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0754 ± 0.0074 | 0.0245 ± 0.0049 | 0.0236 ± 0.0036 | 1.44 | 0.0211 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0605 ± 0.0074 | 0.0281 ± 0.0043 | 0.0323 ± 0.0044 | 1.97 | 0.0336 |
| pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0911 ± 0.0056 | 0.0533 ± 0.0069 | 0.0486 ± 0.0061 | 2.95 | 0.0444 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0759 ± 0.0068 | 0.0482 ± 0.0040 | 0.0401 ± 0.0056 | 2.44 | 0.0432 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0565 ± 0.0059 | 0.0291 ± 0.0055 | 0.0254 ± 0.0058 | 1.55 | 0.0177 |
| sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0814 ± 0.0115 | 0.0323 ± 0.0061 | 0.0339 ± 0.0073 | 2.06 | 0.0274 |

**RE37/chebyshev/bump[0,1,2,3]/lam=2/lift20/err=0.3/b150 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.3612 ± 0.0125 | +21.96 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.3525 ± 0.0089 | +21.44 | 0/10 |
| bope − pbo_eubo | 10 | +0.3362 ± 0.0060 | +20.45 | 0/10 |
| bope − pbo_v2_beta1 | 10 | +0.3448 ± 0.0132 | +20.97 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.3594 ± 0.0125 | +21.85 | 0/10 |
| bope − sim_design_composite_v2_beta1_exacth | 10 | +0.3509 ± 0.0144 | +21.34 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | -0.0087 ± 0.0058 | -0.53 | 8/10 |
| ours_v2_beta1 − pbo_eubo | 10 | -0.0250 ± 0.0078 | -1.52 | 9/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | -0.0164 ± 0.0064 | -1.00 | 8/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0018 ± 0.0053 | -0.11 | 5/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0103 ± 0.0070 | -0.63 | 8/10 |
| ours_v2_beta1_exacth − pbo_eubo | 10 | -0.0163 ± 0.0040 | -0.99 | 10/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | -0.0077 ± 0.0059 | -0.47 | 7/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | +0.0069 ± 0.0057 | +0.42 | 6/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 10 | -0.0016 ± 0.0097 | -0.10 | 5/10 |
| pbo_eubo − pbo_v2_beta1 | 10 | +0.0085 ± 0.0089 | +0.52 | 6/10 |
| pbo_eubo − sim_design_composite_v2_beta1 | 10 | +0.0232 ± 0.0077 | +1.41 | 2/10 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 10 | +0.0147 ± 0.0118 | +0.89 | 4/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0146 ± 0.0082 | +0.89 | 3/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0061 ± 0.0069 | +0.37 | 5/10 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0085 ± 0.0104 | -0.52 | 6/10 |

**RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @50 | @100 | final @150 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.4094 ± 0.0356 | 0.4236 ± 0.0293 | 0.4377 ± 0.0281 | 26.61 | 0.3884 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0961 ± 0.0084 | 0.0640 ± 0.0058 | 0.0576 ± 0.0066 | 3.50 | 0.0622 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0825 ± 0.0055 | 0.0547 ± 0.0069 | 0.0484 ± 0.0061 | 2.94 | 0.0526 |
| pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1218 ± 0.0097 | 0.0980 ± 0.0084 | 0.0844 ± 0.0066 | 5.13 | 0.0795 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1146 ± 0.0065 | 0.0925 ± 0.0031 | 0.0811 ± 0.0033 | 4.93 | 0.0812 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1026 ± 0.0075 | 0.0686 ± 0.0057 | 0.0600 ± 0.0066 | 3.65 | 0.0678 |
| sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1108 ± 0.0079 | 0.0674 ± 0.0060 | 0.0551 ± 0.0066 | 3.35 | 0.0598 |

**RE37/chebyshev/bump[0,1,2,3]/lam=2/lift50/err=0.3/b150 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.3801 ± 0.0291 | +23.11 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.3893 ± 0.0289 | +23.67 | 0/10 |
| bope − pbo_eubo | 10 | +0.3533 ± 0.0293 | +21.48 | 0/10 |
| bope − pbo_v2_beta1 | 10 | +0.3566 ± 0.0284 | +21.68 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.3777 ± 0.0270 | +22.97 | 0/10 |
| bope − sim_design_composite_v2_beta1_exacth | 10 | +0.3826 ± 0.0284 | +23.26 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | +0.0092 ± 0.0103 | +0.56 | 4/10 |
| ours_v2_beta1 − pbo_eubo | 10 | -0.0268 ± 0.0112 | -1.63 | 7/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | -0.0235 ± 0.0087 | -1.43 | 7/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0024 ± 0.0105 | -0.15 | 5/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0025 ± 0.0092 | +0.15 | 5/10 |
| ours_v2_beta1_exacth − pbo_eubo | 10 | -0.0360 ± 0.0079 | -2.19 | 10/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | -0.0327 ± 0.0048 | -1.99 | 10/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | -0.0116 ± 0.0101 | -0.71 | 6/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 10 | -0.0067 ± 0.0115 | -0.41 | 7/10 |
| pbo_eubo − pbo_v2_beta1 | 10 | +0.0033 ± 0.0062 | +0.20 | 7/10 |
| pbo_eubo − sim_design_composite_v2_beta1 | 10 | +0.0244 ± 0.0089 | +1.48 | 1/10 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 10 | +0.0293 ± 0.0094 | +1.78 | 2/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0211 ± 0.0072 | +1.28 | 2/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0260 ± 0.0076 | +1.58 | 2/10 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0049 ± 0.0098 | +0.30 | 5/10 |

**RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @50 | @100 | final @150 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.3159 ± 0.0035 | 0.3138 ± 0.0039 | 0.3130 ± 0.0042 | 19.03 | 0.3096 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0068 ± 0.0016 | 0.0043 ± 0.0011 | 0.0033 ± 0.0011 | 0.20 | 0.0025 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0044 ± 0.0007 | 0.0045 ± 0.0013 | 0.0043 ± 0.0010 | 0.26 | 0.0037 |
| pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0167 ± 0.0025 | 0.0139 ± 0.0019 | 0.0132 ± 0.0021 | 0.80 | 0.0134 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0050 ± 0.0017 | 0.0032 ± 0.0014 | 0.0019 ± 0.0003 | 0.12 | 0.0021 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0062 ± 0.0018 | 0.0034 ± 0.0011 | 0.0031 ± 0.0013 | 0.19 | 0.0017 |
| sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0048 ± 0.0011 | 0.0033 ± 0.0008 | 0.0029 ± 0.0008 | 0.18 | 0.0021 |

**RE37/chebyshev/bump[0,1,2,3]/lam=2/native/err=0.3/b150 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.3097 ± 0.0040 | +18.83 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.3087 ± 0.0049 | +18.77 | 0/10 |
| bope − pbo_eubo | 10 | +0.2999 ± 0.0045 | +18.23 | 0/10 |
| bope − pbo_v2_beta1 | 10 | +0.3111 ± 0.0043 | +18.92 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.3099 ± 0.0043 | +18.84 | 0/10 |
| bope − sim_design_composite_v2_beta1_exacth | 10 | +0.3101 ± 0.0041 | +18.86 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | -0.0010 ± 0.0016 | -0.06 | 8/10 |
| ours_v2_beta1 − pbo_eubo | 10 | -0.0099 ± 0.0026 | -0.60 | 8/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | +0.0014 ± 0.0013 | +0.08 | 4/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0001 ± 0.0016 | +0.01 | 2/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0004 ± 0.0012 | +0.02 | 4/10 |
| ours_v2_beta1_exacth − pbo_eubo | 10 | -0.0088 ± 0.0027 | -0.54 | 8/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | +0.0024 ± 0.0010 | +0.15 | 2/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | +0.0012 ± 0.0018 | +0.07 | 2/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 10 | +0.0014 ± 0.0012 | +0.09 | 3/10 |
| pbo_eubo − pbo_v2_beta1 | 10 | +0.0113 ± 0.0021 | +0.68 | 0/10 |
| pbo_eubo − sim_design_composite_v2_beta1 | 10 | +0.0100 ± 0.0025 | +0.61 | 1/10 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 10 | +0.0102 ± 0.0027 | +0.62 | 2/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0012 ± 0.0015 | -0.08 | 4/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0010 ± 0.0008 | -0.06 | 6/10 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0002 ± 0.0016 | +0.01 | 5/10 |

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
