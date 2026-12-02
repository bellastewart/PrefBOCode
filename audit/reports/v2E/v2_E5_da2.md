# Audit report — /pscratch/sd/i/istewart/prefbo_runs/v2_E5_da2

Generated 2026-11-30 15:25 by `audit/audit.py` (audit seed 20261130). Logs: 280 runs, 4 task(s). Code dir: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521` (snapshot bdad7f6e3f9c). Wall time 21 s.

## Verdict: **WARN**

| check | status | FAIL | CANNOT AUDIT | WARN | not checkable |
| --- | --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | WARN | 0 | 0 | 11 | 4 |
| B. Simulated human (calibration, orientation, dependence, query quality) | WARN | 0 | 0 | 13 | 0 |
| C. Information access and budgets | WARN | 0 | 0 | 5 | 1 |
| D. Completeness, balance, mixtures | WARN | 0 | 0 | 1 | 0 |
| E. Model health | WARN | 0 | 0 | 5 | 3 |
| F. Determinism (reruns) | NA | 0 | 0 | 0 | 1 |
| G. Statistics (independent recomputation) | WARN | 0 | 0 | 1 | 1 |
| H. Metamorphic tests on the code | NA | 0 | 0 | 0 | 1 |

## A. Ground truth (U, regret, optimum, reference levels) — WARN

- **WARN** RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150: boundary optimum — 6/10 coordinates of x* on a bound; best cube corner has regret 8.6 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150: near-deterministic human — sd(U)/s = 10.3, range(U)/s = 62, random pairs answered against the true order 4.2 % of the time; latent variance 107 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1418, centre 0.1613, BOPE floor 0.0609)
  - bope (0.1194, n = 10): best of 97 random
- **WARN** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: boundary optimum — 14/20 coordinates of x* on a bound; best cube corner has regret 8.6 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: near-deterministic human — sd(U)/s = 10.0, range(U)/s = 59, random pairs answered against the true order 4.5 % of the time; latent variance 99 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1420, centre 0.1616, BOPE floor 0.0611)
  - bope (0.0997, n = 10): best of 117 random
- **WARN** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: boundary optimum — 26/50 coordinates of x* on a bound; best cube corner has regret 8.6 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: near-deterministic human — sd(U)/s = 9.6, range(U)/s = 54, random pairs answered against the true order 4.8 % of the time; latent variance 91 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: 3 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1420, centre 0.1616, BOPE floor 0.0612)
  - bope (0.1707, n = 10): centre, best of 177 random, best corner; pbo_eubo (0.0793, n = 10): BOPE floor; sim_design_composite_v2_beta1 (0.0622, n = 10): BOPE floor
- **WARN** RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150: near-deterministic human — sd(U)/s = 12.3, range(U)/s = 69, random pairs answered against the true order 3.5 % of the time; latent variance 151 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1697, centre 0.1527, BOPE floor 0.0523)
  - bope (0.0448, n = 10): best of 85 random
- **NA** the lift matrix is not in the logs (field to add: `lift_matrix`)
- **NA** RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot bdad7f6e3f9c (the audit's replica of the generator differs from it by 0.0e+00)
- **INFO** recomputed: U at 4200 recommendations (max |diff| 2.2e-16), 4200 regrets (max 2.2e-16), 10012 simulation outputs (max 3.3e-16), 0 oracle values (max 0.0e+00)
- **PASS** RE37: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150: logged c_a equals the audit's recomputation (0.7884736567)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 2.2e-16)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.1e-16)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150: the code's lift matrix (4 x 10) satisfies its written definition (disjoint supports, variable j in group j, group sizes within one, rows sum to one, weight ratio ≤ 3)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = 0.00e+00)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150: logged u_opt agrees with the audit's own optimum (audit − log = 5.55e-17 = 3.4e-15 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150: reference levels written in the logs (`refs`: BOPE floor 0.06088, best corner 0.1418) agree with the audit's (0.06088, 0.14180) (lifted: floor is set-valued; logged 0.0609, audit's representative 0.0609)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: logged c_a equals the audit's recomputation (0.7884736567)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 2.2e-16)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.1e-16)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: the code's lift matrix (4 x 20) satisfies its written definition (disjoint supports, variable j in group j, group sizes within one, rows sum to one, weight ratio ≤ 3)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = 0.00e+00)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: logged u_opt agrees with the audit's own optimum (audit − log = 2.78e-17 = 1.7e-15 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: reference levels written in the logs (`refs`: BOPE floor 0.06416, best corner 0.14202) agree with the audit's (0.06115, 0.14202) (lifted: floor is set-valued; logged 0.0642, audit's representative 0.0611)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: logged c_a equals the audit's recomputation (0.7884736567)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 2.2e-16)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.1e-16)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: the code's lift matrix (4 x 50) satisfies its written definition (disjoint supports, variable j in group j, group sizes within one, rows sum to one, weight ratio ≤ 3)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = -2.78e-17)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: logged u_opt agrees with the audit's own optimum (audit − log = 2.78e-17 = 1.7e-15 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: reference levels written in the logs (`refs`: BOPE floor 0.06118, best corner 0.14199) agree with the audit's (0.06118, 0.14205) (lifted: floor is set-valued; logged 0.0612, audit's representative 0.0612) (best corner is a search bound at this dimension: logged 0.142, audit 0.142; the log has the better vertex)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150: logged c_a equals the audit's recomputation (0.7884736567)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 2.2e-16)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.1e-16)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = 0.00e+00)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150: logged u_opt agrees with the audit's own optimum (audit − log = 5.55e-17 = 3.4e-15 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150: reference levels written in the logs (`refs`: BOPE floor 0.05232, best corner 0.16969) agree with the audit's (0.05232, 0.16969)

**Reference levels per task (regret in U units and in noise scales s; all from the audit's own optimum)**

| task | s | sd(U)/s | BT error, random pairs | x* coords on bound | BOPE floor | best corner | centre |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | 0.01644 | 10.3 | 4.2 % | 6/10 | 0.0609 (3.7 s) (set-valued argmax; group-constant representative) | 0.1418 (8.6 s) | 0.1613 (10 s) |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | 0.01644 | 10.0 | 4.5 % | 14/20 | 0.0611 (3.7 s) (set-valued argmax; group-constant representative) | 0.1420 (8.6 s) (upper bound) | 0.1616 (10 s) |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | 0.01644 | 9.6 | 4.8 % | 26/50 | 0.0612 (3.7 s) (set-valued argmax; group-constant representative) | 0.1420 (8.6 s) (upper bound) | 0.1616 (10 s) |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | 0.01644 | 12.3 | 3.5 % | 1/4 | 0.0523 (3.2 s) | 0.1697 (10.3 s) | 0.1527 (9 s) |

**Methods against the reference levels (design count N = N_S + 2 N_D; 'seeds below' = seeds whose final regret is below the level)**

| task | method | seeds | mean final regret | N | E[best of N random] | seeds below best corner | seeds below BOPE floor | levels NOT beaten in mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | bope | 10 | 0.1194 | 97 | 0.0672 | 8/10 | 2/10 | best of 97 random |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1 | 10 | 0.0087 | 343 | 0.0515 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0082 | 288 | 0.0534 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | pbo_eubo | 10 | 0.0251 | 300 | 0.0529 | 10/10 | 9/10 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0110 | 300 | 0.0529 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0.0113 | 361 | 0.0509 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0165 | 300 | 0.0529 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | bope | 10 | 0.0997 | 117 | 0.0780 | 9/10 | 2/10 | best of 117 random |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | 10 | 0.0290 | 339 | 0.0676 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0271 | 285 | 0.0691 | 10/10 | 9/10 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | pbo_eubo | 10 | 0.0365 | 300 | 0.0687 | 10/10 | 8/10 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0294 | 300 | 0.0687 | 10/10 | 9/10 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0.0234 | 355 | 0.0672 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0283 | 300 | 0.0687 | 10/10 | 9/10 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | bope | 10 | 0.1707 | 177 | 0.0850 | 7/10 | 0/10 | centre, best of 177 random, best corner |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | 10 | 0.0517 | 385 | 0.0801 | 10/10 | 6/10 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0403 | 274 | 0.0821 | 10/10 | 9/10 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | pbo_eubo | 10 | 0.0793 | 300 | 0.0816 | 10/10 | 1/10 | BOPE floor |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0599 | 300 | 0.0816 | 10/10 | 5/10 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0.0622 | 404 | 0.0798 | 10/10 | 4/10 | BOPE floor |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0525 | 300 | 0.0816 | 10/10 | 6/10 | – |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | bope | 10 | 0.0448 | 85 | 0.0335 | 10/10 | 6/10 | best of 85 random |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | ours_v2_beta1 | 10 | 0.0021 | 349 | 0.0166 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0030 | 294 | 0.0181 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | pbo_eubo | 10 | 0.0167 | 300 | 0.0179 | 10/10 | 9/10 | – |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0023 | 300 | 0.0179 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0.0023 | 335 | 0.0169 | 10/10 | 10/10 | – |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0028 | 300 | 0.0179 | 10/10 | 10/10 | – |

## B. Simulated human (calibration, orientation, dependence, query quality) — WARN

- **WARN** RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150: ours_v2_beta1 [D] 21 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150: ours_v2_beta1_exacth [D] 22 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150: pbo_v2_beta1 [D] 20 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150: sim_design_composite_v2_beta1_exacth [D] 21 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150: ours_v2_beta1 [D] 33 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150: ours_v2_beta1_exacth [D] 32 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150: pbo_v2_beta1 [D] 29 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150: sim_design_composite_v2_beta1 [D] 33 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150: sim_design_composite_v2_beta1_exacth [D] 37 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150: for 4 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 87 % (median |gap| 15.4 s); ours_v2_beta1 [O] 78 % (median |gap| 6.4 s); ours_v2_beta1_exacth [O] 88 % (median |gap| 8.6 s); pbo_eubo [D] 69 % (median |gap| 8.9 s)
- **WARN** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: for 4 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 89 % (median |gap| 15.5 s); ours_v2_beta1 [O] 75 % (median |gap| 5.3 s); ours_v2_beta1_exacth [O] 74 % (median |gap| 5.0 s); pbo_eubo [D] 60 % (median |gap| 4.7 s)
- **WARN** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 85 % (median |gap| 13.9 s); ours_v2_beta1 [O] 64 % (median |gap| 4.0 s); ours_v2_beta1_exacth [O] 74 % (median |gap| 4.5 s)
- **WARN** RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 86 % (median |gap| 14.0 s); ours_v2_beta1_exacth [O] 63 % (median |gap| 8.9 s); pbo_eubo [D] 89 % (median |gap| 33.5 s)
- PASS × 38 (e.g. RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150: bope [O] n = 1500: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.31, agreement 0.963 vs expected 0.961, scale multiplier 1.11))
- **PASS** all O-comparisons pooled (n = 6568, 1500 independent human draws (seed × comparison index) shared across runs): cluster-robust z = -0.31, p = 0.755 (naive z assuming independent runs: -0.36)
- **PASS** all D-comparisons pooled (n = 35432, 1500 independent human draws (seed × comparison index) shared across runs): cluster-robust z = +0.17, p = 0.868 (naive z assuming independent runs: +0.64)

**Simulated human: calibration, orientation, dependence (per task, method, query type)**

| task | method | type | n | observed P(first) | expected | z | agreement with true order (obs / exp) | fitted 1/s multiplier | dependence on a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | bope | O | 1500 | 0.508 | 0.507 | +0.31 (z) | 0.963 / 0.961 | 1.11 (p=0.48) | weight of a: -0.01 (should be 0; LR p = 0.66; logL(g) − logL(g + a) = +729.6) |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1 | D | 1451 | 0.519 | 0.511 | +0.71 (z) | 0.678 / 0.691 | 0.96 (p=0.62) | weight of a: 1.03 (should be 1; LR p = 0.62; logL(U) − logL(g∘h only) = +371.0) |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1 | O | 49 | 0.551 | 0.542 | +0.35 (MC) | 0.959 / 0.954 | 0.91 (p=0.81) | weight of a: -0.01 (should be 0; LR p = 0.91; logL(g) − logL(g + a) = +107.6) |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1_exacth | D | 1442 | 0.524 | 0.520 | +0.28 (z) | 0.691 / 0.668 | 1.12 (p=0.21) | weight of a: 1.15 (should be 1; LR p = 0.016; logL(U) − logL(g∘h only) = +407.7) |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1_exacth | O | 58 | 0.534 | 0.537 | -0.10 (MC) | 0.966 / 0.964 | 1.23 (p=0.74) | weight of a: -0.07 (should be 0; LR p = 0.27; logL(g) − logL(g + a) = +84.0) |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | pbo_eubo | D | 1500 | 0.489 | 0.495 | -0.92 (z) | 0.901 / 0.911 | 0.93 (p=0.36) | weight of a: 0.87 (should be 1; LR p = 0.14; logL(U) − logL(g∘h only) = +141.0) |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 0.522 | 0.522 | +0.01 (z) | 0.702 / 0.708 | 0.96 (p=0.58) | weight of a: 0.92 (should be 1; LR p = 0.21; logL(U) − logL(g∘h only) = +265.7) |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 0.530 | 0.524 | +0.55 (z) | 0.694 / 0.700 | 0.95 (p=0.54) | weight of a: 0.96 (should be 1; LR p = 0.41; logL(U) − logL(g∘h only) = +358.3) |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 0.521 | 0.512 | +0.84 (z) | 0.698 / 0.704 | 0.98 (p=0.76) | weight of a: 0.98 (should be 1; LR p = 0.73; logL(U) − logL(g∘h only) = +392.3) |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | bope | O | 1500 | 0.496 | 0.497 | -0.40 (z) | 0.972 / 0.969 | 1.45 (p=0.02) | weight of a: 0.00 (should be 0; LR p = 0.98; logL(g) − logL(g + a) = +892.4) |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | D | 1413 | 0.513 | 0.505 | +0.75 (z) | 0.707 / 0.710 | 0.95 (p=0.5) | weight of a: 1.05 (should be 1; LR p = 0.48; logL(U) − logL(g∘h only) = +357.5) |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | O | 87 | 0.529 | 0.545 | -0.75 (MC) | 0.954 / 0.943 | 1.44 (p=0.27) | weight of a: 0.07 (should be 0; LR p = 0.084; logL(g) − logL(g + a) = +131.8) |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1_exacth | D | 1424 | 0.507 | 0.509 | -0.16 (z) | 0.694 / 0.700 | 0.96 (p=0.61) | weight of a: 1.05 (should be 1; LR p = 0.48; logL(U) − logL(g∘h only) = +297.8) |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1_exacth | O | 76 | 0.474 | 0.496 | -0.86 (MC) | 0.921 / 0.928 | 0.94 (p=0.83) | weight of a: -0.08 (should be 0; LR p = 0.12; logL(g) − logL(g + a) = +162.1) |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | pbo_eubo | D | 1500 | 0.485 | 0.500 | -2.12 (z) | 0.895 / 0.893 | 1.00 (p=0.96) | weight of a: 0.92 (should be 1; LR p = 0.38; logL(U) − logL(g∘h only) = +156.2) |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 0.523 | 0.517 | +0.56 (z) | 0.702 / 0.714 | 0.96 (p=0.59) | weight of a: 1.01 (should be 1; LR p = 0.83; logL(U) − logL(g∘h only) = +303.1) |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 0.502 | 0.504 | -0.17 (z) | 0.707 / 0.705 | 1.06 (p=0.44) | weight of a: 1.03 (should be 1; LR p = 0.68; logL(U) − logL(g∘h only) = +378.2) |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 0.510 | 0.516 | -0.55 (z) | 0.713 / 0.719 | 0.92 (p=0.28) | weight of a: 1.01 (should be 1; LR p = 0.88; logL(U) − logL(g∘h only) = +406.0) |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | bope | O | 1500 | 0.484 | 0.493 | -2.11 (z) | 0.961 / 0.960 | 0.98 (p=0.84) | weight of a: 0.03 (should be 0; LR p = 0.078; logL(g) − logL(g + a) = +1790.3) |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | D | 1403 | 0.511 | 0.510 | +0.12 (z) | 0.703 / 0.706 | 0.98 (p=0.84) | weight of a: 0.97 (should be 1; LR p = 0.65; logL(U) − logL(g∘h only) = +323.5) |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | O | 97 | 0.619 | 0.607 | +0.43 (MC) | 0.969 / 0.907 | 2.04 (p=0.024) | weight of a: 0.06 (should be 0; LR p = 0.036; logL(g) − logL(g + a) = +149.7) |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1_exacth | D | 1369 | 0.526 | 0.515 | +0.96 (z) | 0.714 / 0.706 | 1.01 (p=0.89) | weight of a: 0.99 (should be 1; LR p = 0.86; logL(U) − logL(g∘h only) = +305.8) |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1_exacth | O | 131 | 0.496 | 0.455 | +2.14 (MC) | 0.939 / 0.929 | 1.04 (p=0.84) | weight of a: -0.01 (should be 0; LR p = 0.75; logL(g) − logL(g + a) = +234.9) |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | pbo_eubo | D | 1500 | 0.513 | 0.512 | +0.18 (z) | 0.810 / 0.806 | 1.05 (p=0.48) | weight of a: 1.05 (should be 1; LR p = 0.55; logL(U) − logL(g∘h only) = +265.0) |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 0.526 | 0.526 | -0.00 (z) | 0.713 / 0.697 | 1.03 (p=0.76) | weight of a: 1.03 (should be 1; LR p = 0.66; logL(U) − logL(g∘h only) = +271.3) |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 0.520 | 0.517 | +0.32 (z) | 0.693 / 0.703 | 0.90 (p=0.21) | weight of a: 1.07 (should be 1; LR p = 0.39; logL(U) − logL(g∘h only) = +326.3) |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 0.525 | 0.520 | +0.52 (z) | 0.694 / 0.709 | 1.04 (p=0.65) | weight of a: 1.05 (should be 1; LR p = 0.53; logL(U) − logL(g∘h only) = +298.6) |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | bope | O | 1500 | 0.497 | 0.493 | +0.92 (z) | 0.956 / 0.950 | 1.11 (p=0.49) | weight of a: -0.01 (should be 0; LR p = 0.54; logL(g) − logL(g + a) = +466.1) |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | ours_v2_beta1 | D | 1460 | 0.505 | 0.505 | +0.06 (z) | 0.647 / 0.636 | 1.07 (p=0.54) | weight of a: 1.01 (should be 1; LR p = 0.78; logL(U) − logL(g∘h only) = +297.8) |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | ours_v2_beta1 | O | 40 | 0.425 | 0.461 | -0.65 (MC) | 0.925 / 0.794 | 4.43 (p=0.026) | weight of a: 0.02 (should be 0; LR p = 0.91; logL(g) − logL(g + a) = +16.4) |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | ours_v2_beta1_exacth | D | 1470 | 0.518 | 0.516 | +0.16 (z) | 0.648 / 0.643 | 1.03 (p=0.78) | weight of a: 0.98 (should be 1; LR p = 0.74; logL(U) − logL(g∘h only) = +298.5) |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | ours_v2_beta1_exacth | O | 30 | 0.400 | 0.392 | +0.16 (MC) | 0.767 / 0.854 | 0.80 (p=0.8) | weight of a: 0.20 (should be 0; LR p = 0.27; logL(g) − logL(g + a) = +12.9) |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | pbo_eubo | D | 1500 | 0.499 | 0.506 | -1.76 (z) | 0.971 / 0.967 | 1.24 (p=0.17) | weight of a: 1.17 (should be 1; LR p = 0.22; logL(U) − logL(g∘h only) = +99.2) |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 0.521 | 0.515 | +0.60 (z) | 0.653 / 0.661 | 0.98 (p=0.87) | weight of a: 0.99 (should be 1; LR p = 0.9; logL(U) − logL(g∘h only) = +326.0) |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 0.511 | 0.514 | -0.29 (z) | 0.643 / 0.639 | 0.99 (p=0.95) | weight of a: 1.06 (should be 1; LR p = 0.32; logL(U) − logL(g∘h only) = +286.8) |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 0.505 | 0.504 | +0.10 (z) | 0.705 / 0.706 | 0.92 (p=0.46) | weight of a: 1.00 (should be 1; LR p = 0.95; logL(U) − logL(g∘h only) = +309.8) |

**Query quality**

| task | method | type | n | foregone (|gap| > 3 s) | median |gap| / s | near-duplicate | repeated pair | comparison designs on a cube vertex |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | bope | O | 1500 | 87 % | 15.4 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1 | D | 1451 | 18 % | 0.5 | 0.0 % | 21 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1 | O | 49 | 78 % | 6.4 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1_exacth | D | 1442 | 16 % | 0.3 | 0.0 % | 22 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1_exacth | O | 58 | 88 % | 8.6 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | pbo_eubo | D | 1500 | 69 % | 8.9 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 19 % | 0.6 | 0.0 % | 20 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 19 % | 0.5 | 0.0 % | 20 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 20 % | 0.5 | 0.0 % | 21 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | bope | O | 1500 | 89 % | 15.5 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | D | 1413 | 18 % | 0.6 | 0.0 % | 7 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | O | 87 | 75 % | 5.3 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1_exacth | D | 1424 | 17 % | 0.6 | 0.0 % | 6 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1_exacth | O | 76 | 74 % | 5.0 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | pbo_eubo | D | 1500 | 60 % | 4.7 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 18 % | 0.7 | 0.0 % | 11 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 19 % | 0.6 | 0.0 % | 9 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 20 % | 0.7 | 0.0 % | 8 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | bope | O | 1500 | 85 % | 13.9 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | D | 1403 | 19 % | 0.6 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | O | 97 | 64 % | 4.0 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1_exacth | D | 1369 | 19 % | 0.6 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1_exacth | O | 131 | 74 % | 4.5 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | pbo_eubo | D | 1500 | 38 % | 1.6 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 18 % | 0.5 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 19 % | 0.6 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 18 % | 0.6 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | bope | O | 1500 | 86 % | 14.0 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | ours_v2_beta1 | D | 1460 | 12 % | 0.2 | 0.0 % | 33 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | ours_v2_beta1 | O | 40 | 50 % | 2.7 | 0.0 % | 8 % | – |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | ours_v2_beta1_exacth | D | 1470 | 14 % | 0.3 | 0.0 % | 32 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | ours_v2_beta1_exacth | O | 30 | 63 % | 8.9 | 0.0 % | 3 % | – |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | pbo_eubo | D | 1500 | 89 % | 33.5 | 0.0 % | 0 % | 9 % |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | pbo_v2_beta1 | D | 1500 | 16 % | 0.3 | 0.0 % | 29 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1 | D | 1500 | 13 % | 0.3 | 0.0 % | 33 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | D | 1500 | 28 % | 0.4 | 0.0 % | 37 % | 0 % |

**Binned reliability, all O-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 2728 | 0.001 | 0.001 | +1.04 |
| [0.02, 0.10) | 162 | 0.053 | 0.025 | -1.63 |
| [0.10, 0.30) | 158 | 0.191 | 0.171 | -0.64 |
| [0.30, 0.50) | 236 | 0.414 | 0.373 | -1.29 |
| [0.50, 0.70) | 265 | 0.581 | 0.604 | +0.76 |
| [0.70, 0.90) | 136 | 0.810 | 0.831 | +0.63 |
| [0.90, 0.98) | 153 | 0.949 | 0.967 | +1.04 |
| [0.98, 1.00) | 2730 | 0.999 | 0.999 | -0.36 |

**Binned reliability, all D-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 3650 | 0.002 | 0.003 | +1.05 |
| [0.02, 0.10) | 1076 | 0.055 | 0.046 | -1.21 |
| [0.10, 0.30) | 2646 | 0.211 | 0.206 | -0.64 |
| [0.30, 0.50) | 9881 | 0.427 | 0.434 | +1.29 |
| [0.50, 0.70) | 9953 | 0.572 | 0.576 | +0.88 |
| [0.70, 0.90) | 2598 | 0.789 | 0.775 | -1.81 |
| [0.90, 0.98) | 1108 | 0.945 | 0.944 | -0.09 |
| [0.98, 1.00) | 4520 | 0.998 | 0.998 | -0.05 |

## C. Information access and budgets — WARN

- **WARN** exact_h runs present ({'ours_v2_beta1_exacth': 40, 'sim_design_composite_v2_beta1_exacth': 40}): these read the TRUE h(x) at any design without a simulation being counted (N_S = 0 in the log). They are diagnostics with unlimited simulator access, not methods at the protocol's budget; never rank them with the others
- **WARN** RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150: simulation counts differ across simulator-based methods (mean N_S: {'bope': '97.0', 'ours_v2_beta1': '52.9', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '61.0', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: simulation counts differ across simulator-based methods (mean N_S: {'bope': '117.0', 'ours_v2_beta1': '56.0', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '55.0', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: simulation counts differ across simulator-based methods (mean N_S: {'bope': '177.0', 'ours_v2_beta1': '104.7', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '104.0', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150: simulation counts differ across simulator-based methods (mean N_S: {'bope': '85.0', 'ours_v2_beta1': '56.6', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '35.0', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **NA** λ-invariance of methods without design comparisons: no such method was run independently at two values of λ in this directory
- **PASS** per-run information access, counts and budgets: 0 violation(s) in 280 runs
- **PASS** initial designs identical across methods (and λ) for the same problem/dimension/seed: 40/40 (problem, seed) cells consistent

**Query counts per task and method (mean [min–max] over seeds)**

| task | method | runs | N_S | N_O | N_D |
| --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | bope | 10 | 97.0 [97–97] | 150.0 [150–150] | 0.0 [0–0] |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1 | 10 | 52.9 [35–86] | 4.9 [3–11] | 145.1 [139–147] |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 5.8 [4–9] | 144.2 [141–146] |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | pbo_eubo | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 61.0 [35–97] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | bope | 10 | 117.0 [117–117] | 150.0 [150–150] | 0.0 [0–0] |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | 10 | 56.0 [43–74] | 8.7 [3–16] | 141.3 [134–147] |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 7.6 [3–12] | 142.4 [138–147] |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | pbo_eubo | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 55.0 [47–63] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | bope | 10 | 177.0 [177–177] | 150.0 [150–150] | 0.0 [0–0] |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | 10 | 104.7 [102–109] | 9.7 [4–22] | 140.3 [128–146] |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 13.1 [4–30] | 136.9 [120–146] |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | pbo_eubo | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 104.0 [102–112] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | bope | 10 | 85.0 [85–85] | 150.0 [150–150] | 0.0 [0–0] |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | ours_v2_beta1 | 10 | 56.6 [25–85] | 4.0 [0–11] | 146.0 [139–150] |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0.0 [0–0] | 3.0 [1–5] | 147.0 [145–149] |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | pbo_eubo | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 35.0 [21–85] | 0.0 [0–0] | 150.0 [150–150] |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0.0 [0–0] | 0.0 [0–0] | 150.0 [150–150] |

## D. Completeness, balance, mixtures — WARN

- **WARN** mixed engines in one directory: {'pilot': ['bope', 'pbo_eubo'], 'v2': ['ours_v2_beta1', 'ours_v2_beta1_exacth', 'pbo_v2_beta1', 'sim_design_composite_v2_beta1', 'sim_design_composite_v2_beta1_exacth']}
- **PASS** 280/280 logs have the full checkpoint sequence
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150: 7 methods, identical seed set (10 seeds) for all
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: 7 methods, identical seed set (10 seeds) for all
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: 7 methods, identical seed set (10 seeds) for all
- **PASS** RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150: 7 methods, identical seed set (10 seeds) for all
- **PASS** all 280 runs of the task list (lines for this directory) have a log
- **PASS** library versions: 1 distinct set(s)
- **PASS** one thread count (1) for all runs
- **PASS** one code version for all logs: 584c521550c7dbea (written over 56 min)

**Seeds present per task and method**

| task | method | n | seeds | missing vs union |
| --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | – |

## E. Model health — WARN

- **WARN** RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150: amplitude shrinkage at the final checkpoint for 6 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.41; ours_v2_beta1: slope_U = 0.39, slope_gh = 0.39, slope_a = 0.37; ours_v2_beta1_exacth: slope_U = 0.50, slope_gh = 0.49, slope_a = 0.48; pbo_v2_beta1: slope_U = 0.24; sim_design_composite_v2_beta1: slope_gh = 0.43; sim_design_composite_v2_beta1_exacth: slope_gh = 0.42
- **WARN** RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150: amplitude shrinkage at the final checkpoint for 6 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.44; ours_v2_beta1: slope_U = 0.45, slope_a = 0.43; ours_v2_beta1_exacth: slope_U = 0.29, slope_gh = 0.43, slope_a = 0.27; pbo_v2_beta1: slope_U = 0.29; sim_design_composite_v2_beta1: slope_U = 0.43, slope_gh = 0.43, slope_a = 0.41; sim_design_composite_v2_beta1_exacth: slope_gh = 0.30
- **WARN** RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150: amplitude shrinkage at the final checkpoint for 5 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.32, slope_a = 0.30; ours_v2_beta1_exacth: slope_U = 0.28, slope_a = 0.25; pbo_v2_beta1: slope_U = 0.32; sim_design_composite_v2_beta1: slope_U = 0.37, slope_gh = 0.41, slope_a = 0.36; sim_design_composite_v2_beta1_exacth: slope_U = 0.32, slope_a = 0.31
- **WARN** RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150: amplitude shrinkage at the final checkpoint for 6 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.31; ours_v2_beta1: slope_U = 0.44, slope_gh = 0.38, slope_a = 0.40; ours_v2_beta1_exacth: slope_U = 0.36, slope_gh = 0.35, slope_a = 0.33; pbo_v2_beta1: slope_U = 0.23; sim_design_composite_v2_beta1: slope_U = 0.40, slope_gh = 0.27, slope_a = 0.41; sim_design_composite_v2_beta1_exacth: slope_U = 0.45, slope_gh = 0.27, slope_a = 0.46
- **WARN** RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 1/10 seeds and identical recommendations at every checkpoint in 1/10 — the two settings do not differ in effect
- **NA** hyperparameter bounds/priors are not logged: pile-up at the directory-wide extreme is used as a proxy for 'at bound'
- **NA** identical-queries-across-λ: only one λ per method in this directory
- **NA** fields absent from the logs that would make model-health checks direct: `hyperparameters` (kernel hyperparameters after every fit, with their bounds/priors); `fit_log` (per-fit convergence flag, iterations, gradient norm); `env` (OMP/MKL thread env, hostname, device)
- **INFO** identical-trajectory test across methods done for every method pair with common seeds
- **PASS** non-finite values: 0 log(s) affected

**Fit status (as logged)**

| method | runs | non-converged fits / run | per human comparison | fit exceptions | other events |
| --- | --- | --- | --- | --- | --- |
| bope | 40 | 0.0 | 0.00 | 0 | – |
| ours_v2_beta1 | 40 | 5.6 | 0.04 | 0 | – |
| ours_v2_beta1_exacth | 40 | 4.7 | 0.03 | 0 | – |
| pbo_eubo | 40 | 5.8 | 0.04 | 0 | – |
| pbo_v2_beta1 | 40 | 2.7 | 0.02 | 0 | – |
| sim_design_composite_v2_beta1 | 40 | 7.1 | 0.05 | 0 | – |
| sim_design_composite_v2_beta1_exacth | 40 | 7.4 | 0.05 | 0 | – |

**Logged hyperparameters (checkpoint diagnostics); pile-up = share within 1 % of the directory-wide min / max**

| hyperparameter | method | n values | min | median | max | at min | at max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ls_a | ours_v2_beta1 | 12600 | 0.102 | 2.102 | 26.798 | 0 % | 0 % |
| ls_a | ours_v2_beta1_exacth | 12600 | 0.084 | 1.963 | 8.113 | 0 % | 0 % |
| ls_a | pbo_v2_beta1 | 12600 | 0.040 | 2.288 | 10.221 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_beta1 | 12600 | 0.074 | 2.222 | 10.070 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_beta1_exacth | 12600 | 0.061 | 2.158 | 8.965 | 0 % | 0 % |
| rho | ours_v2_beta1 | 600 | 0.291 | 1.682 | 60.264 | 0 % | 0 % |
| rho | ours_v2_beta1_exacth | 600 | 0.319 | 1.568 | 79.014 | 0 % | 0 % |
| rho | sim_design_composite_v2_beta1 | 600 | 0.267 | 1.843 | 35.359 | 0 % | 0 % |
| rho | sim_design_composite_v2_beta1_exacth | 600 | 0.249 | 1.971 | 96.794 | 0 % | 0 % |
| s2 | ours_v2_beta1 | 600 | 2.353 | 16.864 | 730.372 | 0 % | 0 % |
| s2 | ours_v2_beta1_exacth | 600 | 1.883 | 17.285 | 424.023 | 0 % | 0 % |
| s2 | pbo_v2_beta1 | 600 | 3.217 | 17.714 | 563.943 | 0 % | 0 % |
| s2 | sim_design_composite_v2_beta1 | 600 | 2.529 | 15.591 | 326.136 | 0 % | 0 % |
| s2 | sim_design_composite_v2_beta1_exacth | 600 | 2.691 | 16.681 | 830.131 | 0 % | 1 % |

**Logged model diagnostics at the final checkpoint (mean over seeds; computed by pmpbo, not re-derived)**

| task | method | slope Û | slope ĝĥ | slope â | corr â | corr Û | corr ĝĥ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | bope | – | 0.41 | – | – | 0.33 | 0.69 |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1 | 0.39 | 0.39 | 0.37 | 0.76 | 0.78 | 0.67 |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1_exacth | 0.50 | 0.49 | 0.48 | 0.80 | 0.83 | 0.85 |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | pbo_eubo | – | – | – | – | 0.37 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | pbo_v2_beta1 | 0.24 | – | – | – | 0.80 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1 | 0.56 | 0.43 | 0.54 | 0.78 | 0.81 | 0.71 |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 0.65 | 0.42 | 0.65 | 0.79 | 0.82 | 0.76 |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | bope | – | 0.44 | – | – | 0.27 | 0.58 |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | 0.45 | 0.60 | 0.43 | 0.73 | 0.76 | 0.87 |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1_exacth | 0.29 | 0.43 | 0.27 | 0.74 | 0.75 | 0.81 |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | pbo_eubo | – | – | – | – | 0.43 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | pbo_v2_beta1 | 0.29 | – | – | – | 0.80 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1 | 0.43 | 0.43 | 0.41 | 0.74 | 0.76 | 0.74 |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 0.64 | 0.30 | 0.64 | 0.65 | 0.70 | 0.64 |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | bope | – | 0.79 | – | – | 0.26 | 0.82 |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | 0.32 | 0.71 | 0.30 | 0.64 | 0.68 | 0.93 |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1_exacth | 0.28 | 1.01 | 0.25 | 0.52 | 0.54 | 0.80 |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | pbo_eubo | – | – | – | – | 0.42 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | pbo_v2_beta1 | 0.32 | – | – | – | 0.68 | – |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | 0.37 | 0.41 | 0.36 | 0.66 | 0.68 | 0.69 |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 0.32 | 0.60 | 0.31 | 0.60 | 0.61 | 0.68 |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | bope | – | 0.31 | – | – | 0.49 | 0.70 |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | ours_v2_beta1 | 0.44 | 0.38 | 0.40 | 0.73 | 0.82 | 0.71 |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | ours_v2_beta1_exacth | 0.36 | 0.35 | 0.33 | 0.81 | 0.88 | 0.79 |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | pbo_eubo | – | – | – | – | 0.46 | – |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | pbo_v2_beta1 | 0.23 | – | – | – | 0.86 | – |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1 | 0.40 | 0.27 | 0.41 | 0.74 | 0.82 | 0.64 |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 0.45 | 0.27 | 0.46 | 0.74 | 0.82 | 0.64 |

**Recommendations: cube corners and frozen recommendations**

| task | method | runs | final rec on exact vertex | final-rec coords exactly 0/1 | x* coords on bound | compared designs on vertex | frozen over 2nd half | never changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | bope | 10 | 0/10 | 55 % | 6/10 | – | 0 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1 | 10 | 0/10 | 60 % | 6/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0/10 | 52 % | 6/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | pbo_eubo | 10 | 0/10 | 51 % | 6/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | pbo_v2_beta1 | 10 | 0/10 | 54 % | 6/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0/10 | 55 % | 6/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0/10 | 54 % | 6/10 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | bope | 10 | 0/10 | 64 % | 14/20 | – | 0 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1 | 10 | 0/10 | 62 % | 14/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0/10 | 58 % | 14/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | pbo_eubo | 10 | 0/10 | 36 % | 14/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | pbo_v2_beta1 | 10 | 0/10 | 59 % | 14/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0/10 | 62 % | 14/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0/10 | 46 % | 14/20 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | bope | 10 | 0/10 | 65 % | 26/50 | – | 0 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1 | 10 | 0/10 | 42 % | 26/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0/10 | 45 % | 26/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | pbo_eubo | 10 | 0/10 | 6 % | 26/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | pbo_v2_beta1 | 10 | 0/10 | 42 % | 26/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0/10 | 45 % | 26/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0/10 | 45 % | 26/50 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | bope | 10 | 0/10 | 57 % | 1/4 | – | 0 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | ours_v2_beta1 | 10 | 0/10 | 38 % | 1/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | ours_v2_beta1_exacth | 10 | 0/10 | 42 % | 1/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | pbo_eubo | 10 | 0/10 | 38 % | 1/4 | 9 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | pbo_v2_beta1 | 10 | 0/10 | 38 % | 1/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1 | 10 | 0/10 | 32 % | 1/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | sim_design_composite_v2_beta1_exacth | 10 | 0/10 | 35 % | 1/4 | 0 % | 0 % | 0 % |

**Methods sharing a prefix of identical comparisons (same seed); expected when they share a code path and schedule**

| task | method 1 | method 2 | seeds | mean identical prefix (comparisons) | fully identical | identical recommendations |
| --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 1.1 | 0 | 0 |
| RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 | sim_design_composite_v2_beta1 | sim_design_composite_v2_beta1_exacth | 10 | 1.0 | 0 | 0 |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 10 | 21.5 | 1 | 1 |
| RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 | ours_v2_beta1_exacth | sim_design_composite_v2_beta1_exacth | 10 | 2.2 | 0 | 0 |

## F. Determinism (reruns) — NA

- **NA** determinism not checked in this invocation (use --rerun K --code-dir DIR)

## G. Statistics (independent recomputation) — WARN

- **WARN** 4 different tasks in this directory share λ = 2 (RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150; RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150; RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150; RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150): a summary or figure keyed by (λ, method) would overwrite or pool runs of different tasks — check the project's summary with --diff-summary
- **NA** no project summary given (--diff-summary FILE): the audit's tables were not diffed against the project's
- **INFO** statistics written to reports/v2E/v2_E5_da2_stats.csv (one row per task × method × checkpoint, and per method pair)
- **PASS** independent statistics computed per task for 4 task(s); nothing is pooled across tasks; paired differences use the seed intersection

**RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @50 | @100 | final @150 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1226 ± 0.0432 | 0.1229 ± 0.0398 | 0.1194 ± 0.0352 | 7.26 | 0.0804 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0114 ± 0.0015 | 0.0102 ± 0.0020 | 0.0087 ± 0.0011 | 0.53 | 0.0084 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0173 ± 0.0039 | 0.0088 ± 0.0019 | 0.0082 ± 0.0019 | 0.50 | 0.0086 |
| pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0363 ± 0.0114 | 0.0339 ± 0.0087 | 0.0251 ± 0.0050 | 1.53 | 0.0227 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0226 ± 0.0051 | 0.0153 ± 0.0046 | 0.0110 ± 0.0023 | 0.67 | 0.0090 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0166 ± 0.0035 | 0.0120 ± 0.0027 | 0.0113 ± 0.0028 | 0.69 | 0.0105 |
| sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0213 ± 0.0045 | 0.0192 ± 0.0067 | 0.0165 ± 0.0053 | 1.00 | 0.0078 |

**RE37/chebyshev/bump[0,1]/lam=2/lift10/err=0.3/b150 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.1107 ± 0.0349 | +6.73 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.1112 ± 0.0351 | +6.76 | 0/10 |
| bope − pbo_eubo | 10 | +0.0943 ± 0.0346 | +5.73 | 1/10 |
| bope − pbo_v2_beta1 | 10 | +0.1084 ± 0.0342 | +6.59 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.1081 ± 0.0339 | +6.57 | 1/10 |
| bope − sim_design_composite_v2_beta1_exacth | 10 | +0.1029 ± 0.0338 | +6.25 | 1/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | +0.0005 ± 0.0023 | +0.03 | 6/10 |
| ours_v2_beta1 − pbo_eubo | 10 | -0.0164 ± 0.0056 | -1.00 | 8/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | -0.0023 ± 0.0028 | -0.14 | 4/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0027 ± 0.0028 | -0.16 | 6/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0079 ± 0.0052 | -0.48 | 8/10 |
| ours_v2_beta1_exacth − pbo_eubo | 10 | -0.0169 ± 0.0053 | -1.03 | 8/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | -0.0028 ± 0.0021 | -0.17 | 6/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | -0.0031 ± 0.0034 | -0.19 | 7/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 10 | -0.0083 ± 0.0064 | -0.51 | 5/10 |
| pbo_eubo − pbo_v2_beta1 | 10 | +0.0141 ± 0.0042 | +0.86 | 2/10 |
| pbo_eubo − sim_design_composite_v2_beta1 | 10 | +0.0138 ± 0.0062 | +0.84 | 2/10 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 10 | +0.0086 ± 0.0081 | +0.52 | 3/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0003 ± 0.0029 | -0.02 | 5/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0055 ± 0.0064 | -0.34 | 4/10 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0052 ± 0.0061 | -0.32 | 5/10 |

**RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @50 | @100 | final @150 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0949 ± 0.0160 | 0.1121 ± 0.0172 | 0.0997 ± 0.0149 | 6.06 | 0.1086 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0364 ± 0.0074 | 0.0296 ± 0.0055 | 0.0290 ± 0.0054 | 1.76 | 0.0223 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0333 ± 0.0050 | 0.0268 ± 0.0039 | 0.0271 ± 0.0052 | 1.65 | 0.0262 |
| pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0660 ± 0.0078 | 0.0449 ± 0.0075 | 0.0365 ± 0.0079 | 2.22 | 0.0277 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0530 ± 0.0060 | 0.0383 ± 0.0065 | 0.0294 ± 0.0065 | 1.79 | 0.0265 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0440 ± 0.0061 | 0.0269 ± 0.0037 | 0.0234 ± 0.0050 | 1.42 | 0.0216 |
| sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0441 ± 0.0062 | 0.0302 ± 0.0037 | 0.0283 ± 0.0060 | 1.72 | 0.0232 |

**RE37/chebyshev/bump[0,1]/lam=2/lift20/err=0.3/b150 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.0708 ± 0.0172 | +4.30 | 1/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.0726 ± 0.0176 | +4.42 | 1/10 |
| bope − pbo_eubo | 10 | +0.0632 ± 0.0192 | +3.84 | 1/10 |
| bope − pbo_v2_beta1 | 10 | +0.0703 ± 0.0133 | +4.28 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.0763 ± 0.0173 | +4.64 | 1/10 |
| bope − sim_design_composite_v2_beta1_exacth | 10 | +0.0715 ± 0.0163 | +4.35 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | +0.0019 ± 0.0047 | +0.11 | 4/10 |
| ours_v2_beta1 − pbo_eubo | 10 | -0.0075 ± 0.0095 | -0.46 | 6/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | -0.0004 ± 0.0088 | -0.02 | 4/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0056 ± 0.0050 | +0.34 | 2/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0007 ± 0.0089 | +0.04 | 5/10 |
| ours_v2_beta1_exacth − pbo_eubo | 10 | -0.0094 ± 0.0091 | -0.57 | 4/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | -0.0023 ± 0.0099 | -0.14 | 6/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | +0.0037 ± 0.0060 | +0.23 | 4/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 10 | -0.0012 ± 0.0084 | -0.07 | 6/10 |
| pbo_eubo − pbo_v2_beta1 | 10 | +0.0071 ± 0.0098 | +0.43 | 5/10 |
| pbo_eubo − sim_design_composite_v2_beta1 | 10 | +0.0131 ± 0.0091 | +0.80 | 3/10 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 10 | +0.0083 ± 0.0124 | +0.50 | 5/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | +0.0060 ± 0.0099 | +0.36 | 4/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0011 ± 0.0103 | +0.07 | 5/10 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0049 ± 0.0090 | -0.30 | 5/10 |

**RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @50 | @100 | final @150 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.1813 ± 0.0401 | 0.1563 ± 0.0385 | 0.1707 ± 0.0392 | 10.38 | 0.1020 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0681 ± 0.0033 | 0.0509 ± 0.0055 | 0.0517 ± 0.0062 | 3.14 | 0.0481 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0674 ± 0.0078 | 0.0480 ± 0.0059 | 0.0403 ± 0.0051 | 2.45 | 0.0373 |
| pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0983 ± 0.0082 | 0.0808 ± 0.0049 | 0.0793 ± 0.0048 | 4.82 | 0.0773 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0842 ± 0.0028 | 0.0659 ± 0.0037 | 0.0599 ± 0.0047 | 3.65 | 0.0629 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0727 ± 0.0074 | 0.0619 ± 0.0055 | 0.0622 ± 0.0076 | 3.78 | 0.0655 |
| sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0653 ± 0.0046 | 0.0578 ± 0.0053 | 0.0525 ± 0.0057 | 3.19 | 0.0557 |

**RE37/chebyshev/bump[0,1]/lam=2/lift50/err=0.3/b150 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.1190 ± 0.0409 | +7.23 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.1304 ± 0.0408 | +7.93 | 0/10 |
| bope − pbo_eubo | 10 | +0.0913 ± 0.0385 | +5.55 | 2/10 |
| bope − pbo_v2_beta1 | 10 | +0.1107 ± 0.0378 | +6.73 | 1/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.1085 ± 0.0408 | +6.60 | 1/10 |
| bope − sim_design_composite_v2_beta1_exacth | 10 | +0.1181 ± 0.0385 | +7.18 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | +0.0114 ± 0.0071 | +0.70 | 2/10 |
| ours_v2_beta1 − pbo_eubo | 10 | -0.0276 ± 0.0089 | -1.68 | 8/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | -0.0082 ± 0.0091 | -0.50 | 6/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0104 ± 0.0110 | -0.64 | 6/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0008 ± 0.0062 | -0.05 | 4/10 |
| ours_v2_beta1_exacth − pbo_eubo | 10 | -0.0391 ± 0.0068 | -2.38 | 10/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | -0.0197 ± 0.0080 | -1.20 | 8/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | -0.0219 ± 0.0108 | -1.33 | 7/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 10 | -0.0123 ± 0.0087 | -0.75 | 7/10 |
| pbo_eubo − pbo_v2_beta1 | 10 | +0.0194 ± 0.0063 | +1.18 | 2/10 |
| pbo_eubo − sim_design_composite_v2_beta1 | 10 | +0.0172 ± 0.0089 | +1.05 | 3/10 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 10 | +0.0268 ± 0.0086 | +1.63 | 2/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0022 ± 0.0081 | -0.13 | 6/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0074 ± 0.0083 | +0.45 | 4/10 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | +0.0096 ± 0.0094 | +0.58 | 4/10 |

**RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @50 | @100 | final @150 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0490 ± 0.0050 | 0.0460 ± 0.0056 | 0.0448 ± 0.0060 | 2.73 | 0.0406 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0026 ± 0.0003 | 0.0025 ± 0.0004 | 0.0021 ± 0.0005 | 0.13 | 0.0025 |
| ours_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0036 ± 0.0007 | 0.0034 ± 0.0006 | 0.0030 ± 0.0006 | 0.18 | 0.0027 |
| pbo_eubo | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0161 ± 0.0066 | 0.0173 ± 0.0065 | 0.0167 ± 0.0064 | 1.01 | 0.0101 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0065 ± 0.0023 | 0.0028 ± 0.0008 | 0.0023 ± 0.0005 | 0.14 | 0.0024 |
| sim_design_composite_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0027 ± 0.0006 | 0.0022 ± 0.0007 | 0.0023 ± 0.0007 | 0.14 | 0.0021 |
| sim_design_composite_v2_beta1_exacth | 10 | 0,1,2,3,4,5,6,7,8,9 | 0.0034 ± 0.0011 | 0.0028 ± 0.0008 | 0.0028 ± 0.0008 | 0.17 | 0.0028 |

**RE37/chebyshev/bump[0,1]/lam=2/native/err=0.3/b150 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 10 | +0.0428 ± 0.0060 | +2.60 | 0/10 |
| bope − ours_v2_beta1_exacth | 10 | +0.0418 ± 0.0060 | +2.54 | 0/10 |
| bope − pbo_eubo | 10 | +0.0282 ± 0.0072 | +1.71 | 1/10 |
| bope − pbo_v2_beta1 | 10 | +0.0426 ± 0.0060 | +2.59 | 0/10 |
| bope − sim_design_composite_v2_beta1 | 10 | +0.0425 ± 0.0063 | +2.58 | 0/10 |
| bope − sim_design_composite_v2_beta1_exacth | 10 | +0.0421 ± 0.0062 | +2.56 | 0/10 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 10 | -0.0009 ± 0.0007 | -0.06 | 7/10 |
| ours_v2_beta1 − pbo_eubo | 10 | -0.0146 ± 0.0063 | -0.89 | 10/10 |
| ours_v2_beta1 − pbo_v2_beta1 | 10 | -0.0002 ± 0.0008 | -0.01 | 5/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0003 ± 0.0008 | -0.02 | 4/10 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0007 ± 0.0007 | -0.04 | 6/10 |
| ours_v2_beta1_exacth − pbo_eubo | 10 | -0.0136 ± 0.0068 | -0.83 | 9/10 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 10 | +0.0007 ± 0.0005 | +0.04 | 3/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 10 | +0.0007 ± 0.0009 | +0.04 | 4/10 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 10 | +0.0002 ± 0.0006 | +0.02 | 4/10 |
| pbo_eubo − pbo_v2_beta1 | 10 | +0.0144 ± 0.0067 | +0.87 | 1/10 |
| pbo_eubo − sim_design_composite_v2_beta1 | 10 | +0.0143 ± 0.0066 | +0.87 | 0/10 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 10 | +0.0139 ± 0.0068 | +0.84 | 1/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 10 | -0.0001 ± 0.0009 | -0.00 | 5/10 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0005 ± 0.0009 | -0.03 | 5/10 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 10 | -0.0004 ± 0.0006 | -0.03 | 5/10 |

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
