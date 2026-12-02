# Audit report — /pscratch/sd/i/istewart/prefbo_runs/v2_E1_confirm

Generated 2026-11-30 15:24 by `audit/audit.py` (audit seed 20261130). Logs: 480 runs, 4 task(s). Code dir: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521` (snapshot bdad7f6e3f9c). Wall time 22 s.

## Verdict: **WARN**

| check | status | FAIL | CANNOT AUDIT | WARN | not checkable |
| --- | --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | WARN | 0 | 0 | 7 | 0 |
| B. Simulated human (calibration, orientation, dependence, query quality) | WARN | 0 | 0 | 8 | 0 |
| C. Information access and budgets | WARN | 0 | 0 | 4 | 0 |
| D. Completeness, balance, mixtures | WARN | 0 | 0 | 1 | 0 |
| E. Model health | WARN | 0 | 0 | 11 | 2 |
| F. Determinism (reruns) | NA | 0 | 0 | 0 | 1 |
| G. Statistics (independent recomputation) | WARN | 0 | 0 | 2 | 1 |
| H. Metamorphic tests on the code | NA | 0 | 0 | 0 | 1 |

## A. Ground truth (U, regret, optimum, reference levels) — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: boundary optimum — 4/4 coordinates of x* on a bound; best cube corner has regret 0.0 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: trivial design nearly optimal — a cube vertex has regret 0.00 s (< 1 s): a method can score well on this task without learning anything
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: boundary optimum — 2/4 coordinates of x* on a bound; best cube corner has regret 1.8 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: trivial design nearly optimal — the cube centre has regret 0.67 s (< 1 s): a method can score well on this task without learning anything
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: 3 method(s) do not beat a trivial reference level in mean final regret (best corner 0.3201, centre 0.0180, BOPE floor 0.3201)
  - bope (0.3157, n = 20): centre, best of 40 random; pbo_eubo (0.0319, n = 20): centre, best of 120 random; pbo_v2_beta1 (0.0188, n = 20): centre, best of 120 random
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: near-deterministic human — sd(U)/s = 8.2, range(U)/s = 52, random pairs answered against the true order 4.7 % of the time; latent variance 68 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1406, centre 0.1084, BOPE floor 0.1486)
  - bope (0.1484, n = 20): centre, best of 40 random, best corner
- **INFO** recomputed: U at 5760 recommendations (max |diff| 1.1e-16), 5760 regrets (max 1.4e-16), 6735 simulation outputs (max 0.0e+00), 5600 oracle values (max 2.2e-16)
- **PASS** RE33: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00)
- **PASS** RE37: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: logged noise_scale_s equals the audit's recomputation (0.02696442769)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: logged c_a equals the audit's recomputation (1.460621257)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: logged std_g equals the audit's recomputation (0.1003787061)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.1e-16)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = 0.00e+00)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: logged u_opt agrees with the audit's own optimum (audit − log = 0.00e+00 = 0.0e+00 s; best by audit optimiser (corner))
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: reference levels written in the logs (`refs`: BOPE floor 0.0, best corner 0.0) agree with the audit's (0.00000, 0.00000)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: logged c_a equals the audit's recomputation (1.115025149)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.1e-16)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = 0.00e+00)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: logged u_opt agrees with the audit's own optimum (audit − log = 0.00e+00 = 0.0e+00 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: reference levels written in the logs (`refs`: BOPE floor 0.0, best corner 0.02948) agree with the audit's (0.00000, 0.02948)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: logged noise_scale_s equals the audit's recomputation (0.02696442769)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: logged c_a equals the audit's recomputation (1.460621257)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: logged std_g equals the audit's recomputation (0.1003787061)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.1e-16)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = 0.00e+00)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: logged u_opt agrees with the audit's own optimum (audit − log = 0.00e+00 = 0.0e+00 s; best by audit optimiser (lbfgs))
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: reference levels written in the logs (`refs`: BOPE floor 0.32007, best corner 0.32007) agree with the audit's (0.32007, 0.32007)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: logged c_a equals the audit's recomputation (1.115025149)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: audit's U equals the code's U (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 2.2e-16)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: audit's h equals the code's h (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 0.0e+00)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: audit's a equals the code's a (snapshot bdad7f6e3f9c) at 64 random designs incl. 8 vertices (max |diff| 1.1e-16)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: logged u_opt is attained at the logged x_opt under the audit's U (audit U(x_opt) − logged u_opt = -2.78e-17)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: audit optimiser started at the logged x_opt improves it by 0.00e+00 (0.0e+00 s)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: normalisation ranges written in the logs equal the ranges used by the audit (1 distinct in the logs)
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: logged u_opt agrees with the audit's own optimum (audit − log = 2.78e-17 = 1.7e-15 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: reference levels written in the logs (`refs`: BOPE floor 0.14857, best corner 0.14057) agree with the audit's (0.14857, 0.14057)

**Reference levels per task (regret in U units and in noise scales s; all from the audit's own optimum)**

| task | s | sd(U)/s | BT error, random pairs | x* coords on bound | BOPE floor | best corner | centre |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | 0.02696 | 3.7 | 10.1 % | 4/4 | 0.0000 (0.0 s) | 0.0000 (0.0 s) | 0.2091 (8 s) |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | 0.01644 | 4.7 | 8.1 % | 2/4 | 0.0000 (0.0 s) | 0.0295 (1.8 s) | 0.0985 (6 s) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | 0.02696 | 3.8 | 10.7 % | 0/4 | 0.3201 (11.9 s) | 0.3201 (11.9 s) | 0.0180 (1 s) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | 0.01644 | 8.2 | 4.7 % | 1/4 | 0.1486 (9.0 s) | 0.1406 (8.5 s) | 0.1084 (7 s) |

**Methods against the reference levels (design count N = N_S + 2 N_D; 'seeds below' = seeds whose final regret is below the level)**

| task | method | seeds | mean final regret | N | E[best of N random] | seeds below best corner | seeds below BOPE floor | levels NOT beaten in mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | bope | 20 | 0.0011 | 40 | 0.0784 | 0/20 | – | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | oracle | 20 | 0.0000 | 70 | 0.0671 | 0/20 | – | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0.0028 | 147 | 0.0551 | 0/20 | – | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | pbo_eubo | 20 | 0.0036 | 120 | 0.0581 | 0/20 | – | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | pbo_v2_beta1 | 20 | 0.0011 | 120 | 0.0581 | 0/20 | – | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0.0009 | 153 | 0.0545 | 0/20 | – | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | bope | 20 | 0.0015 | 40 | 0.0267 | 20/20 | – | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | oracle | 20 | 2.9e-05 | 70 | 0.0208 | 20/20 | – | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0.0034 | 140 | 0.0155 | 20/20 | – | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | pbo_eubo | 20 | 0.0071 | 120 | 0.0165 | 19/20 | – | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | pbo_v2_beta1 | 20 | 0.0073 | 120 | 0.0165 | 20/20 | – | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0.0037 | 143 | 0.0154 | 20/20 | – | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | bope | 20 | 0.3157 | 40 | 0.0295 | 1/20 | 1/20 | centre, best of 40 random |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | oracle | 20 | 0.0002 | 70 | 0.0223 | 20/20 | 20/20 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0.0132 | 131 | 0.0162 | 20/20 | 20/20 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | pbo_eubo | 20 | 0.0319 | 120 | 0.0169 | 20/20 | 20/20 | centre, best of 120 random |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | pbo_v2_beta1 | 20 | 0.0188 | 120 | 0.0169 | 20/20 | 20/20 | centre, best of 120 random |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0.0108 | 134 | 0.0160 | 20/20 | 20/20 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | bope | 20 | 0.1484 | 40 | 0.0370 | 3/20 | 11/20 | centre, best of 40 random, best corner |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | oracle | 20 | 6.6e-05 | 70 | 0.0278 | 20/20 | 20/20 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0.0033 | 134 | 0.0201 | 20/20 | 20/20 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | pbo_eubo | 20 | 0.0153 | 120 | 0.0213 | 20/20 | 20/20 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | pbo_v2_beta1 | 20 | 0.0050 | 120 | 0.0213 | 20/20 | 20/20 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0.0060 | 139 | 0.0198 | 20/20 | 20/20 | – |

## B. Simulated human (calibration, orientation, dependence, query quality) — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: ours_v2_beta1 [D] 0.3 % near-duplicate pairs (max-norm distance < 0.001); PairwiseGP merges points closer than 1e-4
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: pbo_eubo [D] 30 % of pairs repeat an earlier pair of the same run
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: pbo_v2_beta1 [D] 6.4 % near-duplicate pairs (max-norm distance < 0.001); PairwiseGP merges points closer than 1e-4
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: sim_design_composite_v2_beta1 [D] 0.7 % near-duplicate pairs (max-norm distance < 0.001); PairwiseGP merges points closer than 1e-4
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 84 % (median |gap| 16.5 s); ours_v2_beta1 [O] 85 % (median |gap| 9.2 s); pbo_eubo [D] 70 % (median |gap| 9.5 s)
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 78 % (median |gap| 13.8 s); ours_v2_beta1 [O] 65 % (median |gap| 8.2 s); pbo_eubo [D] 63 % (median |gap| 8.4 s)
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: for 2 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 84 % (median |gap| 16.5 s); ours_v2_beta1 [O] 79 % (median |gap| 8.2 s)
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 78 % (median |gap| 13.8 s); ours_v2_beta1 [O] 89 % (median |gap| 9.5 s); pbo_eubo [D] 58 % (median |gap| 5.8 s)
- PASS × 26 (e.g. RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: bope [O] n = 1200: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.77, agreement 0.976 vs expected 0.970, scale multiplier 1.20))
- **PASS** all O-comparisons pooled (n = 4962, 1200 independent human draws (seed × comparison index) shared across runs): cluster-robust z = +0.22, p = 0.823 (naive z assuming independent runs: +0.33)
- **PASS** all D-comparisons pooled (n = 19038, 1200 independent human draws (seed × comparison index) shared across runs): cluster-robust z = -0.02, p = 0.987 (naive z assuming independent runs: -0.04)

**Simulated human: calibration, orientation, dependence (per task, method, query type)**

| task | method | type | n | observed P(first) | expected | z | agreement with true order (obs / exp) | fitted 1/s multiplier | dependence on a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | bope | O | 1200 | 0.494 | 0.491 | +0.77 (z) | 0.976 / 0.970 | 1.20 (p=0.11) | λ = 0: a ≡ 0, not testable |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | ours_v2_beta1 | D | 1161 | 0.481 | 0.485 | -0.38 (z) | 0.755 / 0.737 | 1.10 (p=0.25) | λ = 0: a ≡ 0, not testable |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | ours_v2_beta1 | O | 39 | 0.538 | 0.542 | -0.15 (MC) | 0.923 / 0.962 | 0.66 (p=0.35) | λ = 0: a ≡ 0, not testable |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | pbo_eubo | D | 1200 | 0.489 | 0.488 | +0.19 (z) | 0.936 / 0.925 | 1.07 (p=0.48) | λ = 0: a ≡ 0, not testable |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | pbo_v2_beta1 | D | 1200 | 0.477 | 0.478 | -0.10 (z) | 0.759 / 0.746 | 1.09 (p=0.28) | λ = 0: a ≡ 0, not testable |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 0.486 | 0.483 | +0.25 (z) | 0.753 / 0.743 | 1.14 (p=0.13) | λ = 0: a ≡ 0, not testable |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | bope | O | 1200 | 0.483 | 0.484 | -0.05 (z) | 0.930 / 0.929 | 1.01 (p=0.94) | λ = 0: a ≡ 0, not testable |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | ours_v2_beta1 | D | 1163 | 0.497 | 0.501 | -0.35 (z) | 0.738 / 0.734 | 1.00 (p=0.98) | λ = 0: a ≡ 0, not testable |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | ours_v2_beta1 | O | 37 | 0.405 | 0.489 | -1.89 (MC) | 0.892 / 0.886 | 1.02 (p=0.97) | λ = 0: a ≡ 0, not testable |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | pbo_eubo | D | 1200 | 0.499 | 0.504 | -0.65 (z) | 0.901 / 0.891 | 1.17 (p=0.1) | λ = 0: a ≡ 0, not testable |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | pbo_v2_beta1 | D | 1200 | 0.511 | 0.512 | -0.15 (z) | 0.785 / 0.776 | 1.08 (p=0.28) | λ = 0: a ≡ 0, not testable |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 0.500 | 0.509 | -0.75 (z) | 0.728 / 0.739 | 0.92 (p=0.3) | λ = 0: a ≡ 0, not testable |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | bope | O | 1200 | 0.494 | 0.491 | +0.77 (z) | 0.976 / 0.970 | 1.20 (p=0.11) | weight of a: -0.02 (should be 0; LR p = 0.56; logL(g) − logL(g + a) = +763.1) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 1158 | 0.513 | 0.493 | +1.88 (z) | 0.801 / 0.800 | 1.03 (p=0.64) | weight of a: 0.98 (should be 1; LR p = 0.24; logL(U) − logL(g∘h only) = +1281.9) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 42 | 0.429 | 0.433 | -0.15 (MC) | 0.905 / 0.934 | 0.87 (p=0.77) | weight of a: 0.13 (should be 0; LR p = 0.45; logL(g) − logL(g + a) = +46.5) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | pbo_eubo | D | 1200 | 0.500 | 0.508 | -0.84 (z) | 0.808 / 0.805 | 0.98 (p=0.76) | weight of a: 0.97 (should be 1; LR p = 0.31; logL(U) − logL(g∘h only) = +649.2) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | pbo_v2_beta1 | D | 1200 | 0.482 | 0.485 | -0.36 (z) | 0.821 / 0.819 | 0.94 (p=0.32) | weight of a: 0.98 (should be 1; LR p = 0.29; logL(U) − logL(g∘h only) = +1672.5) |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 0.502 | 0.508 | -0.56 (z) | 0.783 / 0.792 | 0.97 (p=0.69) | weight of a: 0.97 (should be 1; LR p = 0.097; logL(U) − logL(g∘h only) = +1277.8) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | bope | O | 1200 | 0.483 | 0.484 | -0.05 (z) | 0.930 / 0.929 | 1.01 (p=0.94) | weight of a: -0.01 (should be 0; LR p = 0.75; logL(g) − logL(g + a) = +392.2) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 1156 | 0.523 | 0.518 | +0.52 (z) | 0.780 / 0.790 | 1.03 (p=0.72) | weight of a: 0.99 (should be 1; LR p = 0.81; logL(U) − logL(g∘h only) = +366.5) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 44 | 0.523 | 0.513 | +0.45 (MC) | 1.000 / 0.967 | 20.00 (p=0.086) | weight of a: -0.09 (should be 0; LR p = 0.56; logL(g) − logL(g + a) = +17.8) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | pbo_eubo | D | 1200 | 0.503 | 0.497 | +0.75 (z) | 0.884 / 0.878 | 1.07 (p=0.46) | weight of a: 0.98 (should be 1; LR p = 0.84; logL(U) − logL(g∘h only) = +132.9) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | pbo_v2_beta1 | D | 1200 | 0.531 | 0.525 | +0.58 (z) | 0.807 / 0.815 | 1.00 (p=0.97) | weight of a: 0.94 (should be 1; LR p = 0.16; logL(U) − logL(g∘h only) = +364.6) |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 0.514 | 0.514 | +0.03 (z) | 0.816 / 0.799 | 1.08 (p=0.31) | weight of a: 1.04 (should be 1; LR p = 0.42; logL(U) − logL(g∘h only) = +388.1) |

**Query quality**

| task | method | type | n | foregone (|gap| > 3 s) | median |gap| / s | near-duplicate | repeated pair | comparison designs on a cube vertex |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | bope | O | 1200 | 84 % | 16.5 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | ours_v2_beta1 | D | 1161 | 27 % | 0.8 | 0.3 % | 16 % | 12 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | ours_v2_beta1 | O | 39 | 85 % | 9.2 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | pbo_eubo | D | 1200 | 70 % | 9.5 | 0.0 % | 30 % | 52 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | pbo_v2_beta1 | D | 1200 | 24 % | 0.8 | 6.4 % | 20 % | 19 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 27 % | 0.8 | 0.7 % | 18 % | 14 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | bope | O | 1200 | 78 % | 13.8 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | ours_v2_beta1 | D | 1163 | 22 % | 0.8 | 0.0 % | 9 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | ours_v2_beta1 | O | 37 | 65 % | 8.2 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | pbo_eubo | D | 1200 | 63 % | 8.4 | 0.0 % | 0 % | 18 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | pbo_v2_beta1 | D | 1200 | 27 % | 1.2 | 0.0 % | 9 % | 2 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 23 % | 0.8 | 0.0 % | 8 % | 1 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | bope | O | 1200 | 84 % | 16.5 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 1158 | 30 % | 1.6 | 0.0 % | 1 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 42 | 79 % | 8.2 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | pbo_eubo | D | 1200 | 40 % | 1.8 | 0.0 % | 0 % | 3 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | pbo_v2_beta1 | D | 1200 | 35 % | 1.8 | 0.0 % | 1 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 30 % | 1.5 | 0.0 % | 1 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | bope | O | 1200 | 78 % | 13.8 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 1156 | 32 % | 1.4 | 0.0 % | 2 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 44 | 89 % | 9.5 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | pbo_eubo | D | 1200 | 58 % | 5.8 | 0.0 % | 0 % | 11 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | pbo_v2_beta1 | D | 1200 | 36 % | 1.8 | 0.0 % | 1 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 36 % | 1.6 | 0.0 % | 3 % | 0 % |

**Binned reliability, all O-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 1975 | 0.001 | 0.000 | -1.03 |
| [0.02, 0.10) | 176 | 0.055 | 0.034 | -1.20 |
| [0.10, 0.30) | 201 | 0.196 | 0.209 | +0.47 |
| [0.30, 0.50) | 208 | 0.406 | 0.389 | -0.50 |
| [0.50, 0.70) | 174 | 0.581 | 0.603 | +0.60 |
| [0.70, 0.90) | 188 | 0.811 | 0.840 | +1.04 |
| [0.90, 0.98) | 160 | 0.946 | 0.956 | +0.55 |
| [0.98, 1.00) | 1880 | 1.000 | 0.999 | -1.21 |

**Binned reliability, all D-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 2933 | 0.002 | 0.003 | +0.29 |
| [0.02, 0.10) | 1122 | 0.057 | 0.049 | -1.13 |
| [0.10, 0.30) | 1946 | 0.201 | 0.193 | -0.88 |
| [0.30, 0.50) | 3467 | 0.414 | 0.410 | -0.45 |
| [0.50, 0.70) | 3567 | 0.583 | 0.596 | +1.60 |
| [0.70, 0.90) | 1926 | 0.799 | 0.791 | -0.87 |
| [0.90, 0.98) | 1025 | 0.946 | 0.943 | -0.31 |
| [0.98, 1.00) | 3052 | 0.997 | 0.999 | +1.73 |

## C. Information access and budgets — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'bope': '40.0', 'ours_v2_beta1': '31.1', 'sim_design_composite_v2_beta1': '33.4'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'bope': '40.0', 'ours_v2_beta1': '23.3', 'sim_design_composite_v2_beta1': '22.8'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'bope': '40.0', 'ours_v2_beta1': '15.2', 'sim_design_composite_v2_beta1': '13.9'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'bope': '40.0', 'ours_v2_beta1': '18.2', 'sim_design_composite_v2_beta1': '18.8'}); a regret comparison at equal human budget is not at equal simulation budget
- **PASS** per-run information access, counts and budgets: 0 violation(s) in 480 runs
- **PASS** initial designs identical across methods (and λ) for the same problem/dimension/seed: 40/40 (problem, seed) cells consistent
- **PASS** methods without design comparisons are λ-invariant: 40/40 (method, seed) pairs have identical query sequences and labels across λ

**Query counts per task and method (mean [min–max] over seeds)**

| task | method | runs | N_S | N_O | N_D |
| --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | bope | 20 | 40.0 [40–40] | 60.0 [60–60] | 0.0 [0–0] |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | oracle | 20 | 70.0 [70–70] | 0.0 [0–0] | 0.0 [0–0] |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | ours_v2_beta1 | 20 | 31.1 [14–40] | 1.9 [0–7] | 58.0 [53–60] |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 33.4 [19–40] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | bope | 20 | 40.0 [40–40] | 60.0 [60–60] | 0.0 [0–0] |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | oracle | 20 | 70.0 [70–70] | 0.0 [0–0] | 0.0 [0–0] |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | ours_v2_beta1 | 20 | 23.3 [17–35] | 1.9 [0–8] | 58.1 [52–60] |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 22.8 [18–40] | 0.0 [0–0] | 60.0 [60–60] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | bope | 20 | 40.0 [40–40] | 60.0 [60–60] | 0.0 [0–0] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | oracle | 20 | 70.0 [70–70] | 0.0 [0–0] | 0.0 [0–0] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 15.2 [11–20] | 2.1 [0–4] | 57.9 [56–60] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 13.9 [11–18] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | bope | 20 | 40.0 [40–40] | 60.0 [60–60] | 0.0 [0–0] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | oracle | 20 | 70.0 [70–70] | 0.0 [0–0] | 0.0 [0–0] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 18.2 [14–24] | 2.2 [0–5] | 57.8 [55–60] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 18.8 [13–40] | 0.0 [0–0] | 60.0 [60–60] |

## D. Completeness, balance, mixtures — WARN

- **WARN** mixed engines in one directory: {'pilot': ['bope', 'pbo_eubo'], 'oracle': ['oracle'], 'v2': ['ours_v2_beta1', 'pbo_v2_beta1', 'sim_design_composite_v2_beta1']}
- **PASS** 480/480 logs have the full checkpoint sequence
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: 6 methods, identical seed set (20 seeds) for all
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: 6 methods, identical seed set (20 seeds) for all
- **PASS** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: 6 methods, identical seed set (20 seeds) for all
- **PASS** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: 6 methods, identical seed set (20 seeds) for all
- **PASS** all 480 runs of the task list (lines for this directory) have a log
- **PASS** library versions: 1 distinct set(s)
- **PASS** one thread count (1) for all runs
- **PASS** one code version for all logs: 584c521550c7dbea (written over 4 min)

**Seeds present per task and method**

| task | method | n | seeds | missing vs union |
| --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |

## E. Model health — WARN

- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: amplitude shrinkage at the final checkpoint for 4 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.33; ours_v2_beta1: slope_U = 0.42, slope_gh = 0.31; pbo_v2_beta1: slope_U = 0.29; sim_design_composite_v2_beta1: slope_U = 0.38, slope_gh = 0.28
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: amplitude shrinkage at the final checkpoint for 4 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.28; ours_v2_beta1: slope_U = 0.40, slope_gh = 0.31; pbo_v2_beta1: slope_U = 0.23; sim_design_composite_v2_beta1: slope_U = 0.49, slope_gh = 0.30
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: amplitude shrinkage at the final checkpoint for 4 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.33; ours_v2_beta1: slope_gh = 0.38; pbo_v2_beta1: slope_U = 0.43; sim_design_composite_v2_beta1: slope_gh = 0.34
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: amplitude shrinkage at the final checkpoint for 4 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.28; ours_v2_beta1: slope_U = 0.44, slope_gh = 0.32; pbo_v2_beta1: slope_U = 0.28; sim_design_composite_v2_beta1: slope_gh = 0.30
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: bope — recommendation frozen (bit-identical) over the second half of the run in 90 % of runs
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: bope — final recommendation is an exact cube vertex in 19/20 runs (true optimum is not a vertex: 0/4 coordinates on a bound); its regret is then the regret of a corner (best corner: 0.3201), not evidence of learning
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: bope — recommendation frozen (bit-identical) over the second half of the run in 90 % of runs
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 2/20 seeds and identical recommendations at every checkpoint in 2/20 — the two settings do not differ in effect
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 3/20 seeds and identical recommendations at every checkpoint in 3/20 — the two settings do not differ in effect
- **WARN** RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 3/20 seeds and identical recommendations at every checkpoint in 3/20 — the two settings do not differ in effect
- **WARN** RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 4/20 seeds and identical recommendations at every checkpoint in 4/20 — the two settings do not differ in effect
- **NA** hyperparameter bounds/priors are not logged: pile-up at the directory-wide extreme is used as a proxy for 'at bound'
- **NA** fields absent from the logs that would make model-health checks direct: `hyperparameters` (kernel hyperparameters after every fit, with their bounds/priors); `fit_log` (per-fit convergence flag, iterations, gradient norm); `env` (OMP/MKL thread env, hostname, device)
- **INFO** identical-trajectory test across methods done for every method pair with common seeds
- **PASS** non-finite values: 0 log(s) affected
- **PASS** oracle (budget 60): query sequences differ across λ in all 20 seed pairs
- **PASS** ours_v2_beta1 (budget 60): query sequences differ across λ in all 20 seed pairs
- **PASS** pbo_eubo (budget 60): query sequences differ across λ in all 20 seed pairs
- **PASS** pbo_v2_beta1 (budget 60): query sequences differ across λ in all 20 seed pairs
- **PASS** sim_design_composite_v2_beta1 (budget 60): query sequences differ across λ in all 20 seed pairs
- **PASS** oracle (budget 60): query sequences differ across λ in all 20 seed pairs
- **PASS** ours_v2_beta1 (budget 60): query sequences differ across λ in all 20 seed pairs
- **PASS** pbo_eubo (budget 60): query sequences differ across λ in all 20 seed pairs
- **PASS** pbo_v2_beta1 (budget 60): query sequences differ across λ in all 20 seed pairs
- **PASS** sim_design_composite_v2_beta1 (budget 60): query sequences differ across λ in all 20 seed pairs

**Fit status (as logged)**

| method | runs | non-converged fits / run | per human comparison | fit exceptions | other events |
| --- | --- | --- | --- | --- | --- |
| bope | 80 | 0.0 | 0.00 | 0 | – |
| ours_v2_beta1 | 80 | 0.0 | 0.00 | 0 | – |
| pbo_eubo | 80 | 0.0 | 0.00 | 0 | – |
| pbo_v2_beta1 | 80 | 0.0 | 0.00 | 0 | – |
| sim_design_composite_v2_beta1 | 80 | 0.0 | 0.00 | 0 | – |

**Logged hyperparameters (checkpoint diagnostics); pile-up = share within 1 % of the directory-wide min / max**

| hyperparameter | method | n values | min | median | max | at min | at max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ls_a | ours_v2_beta1 | 3840 | 0.076 | 0.671 | 3.624 | 0 % | 0 % |
| ls_a | pbo_v2_beta1 | 3840 | 0.057 | 0.665 | 4.723 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_beta1 | 3840 | 0.068 | 0.682 | 3.875 | 0 % | 0 % |
| rho | ours_v2_beta1 | 960 | 0.142 | 0.816 | 30.227 | 0 % | 0 % |
| rho | sim_design_composite_v2_beta1 | 960 | 0.202 | 0.856 | 34.374 | 0 % | 0 % |
| s2 | ours_v2_beta1 | 960 | 1.398 | 9.975 | 250.065 | 0 % | 0 % |
| s2 | pbo_v2_beta1 | 960 | 1.875 | 7.931 | 157.635 | 0 % | 0 % |
| s2 | sim_design_composite_v2_beta1 | 960 | 1.398 | 9.443 | 682.665 | 0 % | 0 % |

**Logged model diagnostics at the final checkpoint (mean over seeds; computed by pmpbo, not re-derived)**

| task | method | slope Û | slope ĝĥ | slope â | corr â | corr Û | corr ĝĥ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | bope | – | 0.33 | – | – | 0.74 | 0.74 |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | ours_v2_beta1 | 0.42 | 0.31 | – | – | 0.84 | 0.86 |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | pbo_eubo | – | – | – | – | 0.63 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | pbo_v2_beta1 | 0.29 | – | – | – | 0.74 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.38 | 0.28 | – | – | 0.82 | 0.80 |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | bope | – | 0.28 | – | – | 0.73 | 0.73 |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | ours_v2_beta1 | 0.40 | 0.31 | – | – | 0.83 | 0.85 |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | pbo_eubo | – | – | – | – | 0.50 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | pbo_v2_beta1 | 0.23 | – | – | – | 0.69 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.49 | 0.30 | – | – | 0.87 | 0.86 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | bope | – | 0.33 | – | – | 0.16 | 0.74 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 0.89 | 0.38 | 0.53 | 0.51 | 0.73 | 0.69 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | pbo_eubo | – | – | – | – | 0.49 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | pbo_v2_beta1 | 0.43 | – | – | – | 0.75 | – |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 1.09 | 0.34 | 0.51 | 0.46 | 0.77 | 0.56 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | bope | – | 0.28 | – | – | 0.64 | 0.73 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 0.44 | 0.32 | 0.56 | 0.77 | 0.85 | 0.80 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | pbo_eubo | – | – | – | – | 0.63 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | pbo_v2_beta1 | 0.28 | – | – | – | 0.83 | – |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.50 | 0.30 | 0.65 | 0.74 | 0.83 | 0.84 |

**Recommendations: cube corners and frozen recommendations**

| task | method | runs | final rec on exact vertex | final-rec coords exactly 0/1 | x* coords on bound | compared designs on vertex | frozen over 2nd half | never changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | bope | 20 | 19/20 | 99 % | 4/4 | – | 90 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | ours_v2_beta1 | 20 | 14/20 | 92 % | 4/4 | 12 % | 35 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | pbo_eubo | 20 | 15/20 | 94 % | 4/4 | 52 % | 55 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | pbo_v2_beta1 | 20 | 16/20 | 95 % | 4/4 | 19 % | 40 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 17/20 | 96 % | 4/4 | 14 % | 40 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | bope | 20 | 0/20 | 57 % | 2/4 | – | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0/20 | 59 % | 2/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | pbo_eubo | 20 | 0/20 | 62 % | 2/4 | 18 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | pbo_v2_beta1 | 20 | 0/20 | 61 % | 2/4 | 2 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0/20 | 49 % | 2/4 | 1 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | bope | 20 | 19/20 | 99 % | 0/4 | – | 90 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0/20 | 2 % | 0/4 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | pbo_eubo | 20 | 0/20 | 8 % | 0/4 | 3 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | pbo_v2_beta1 | 20 | 0/20 | 1 % | 0/4 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0/20 | 1 % | 0/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | bope | 20 | 0/20 | 57 % | 1/4 | – | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0/20 | 18 % | 1/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | pbo_eubo | 20 | 0/20 | 29 % | 1/4 | 11 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | pbo_v2_beta1 | 20 | 0/20 | 24 % | 1/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0/20 | 21 % | 1/4 | 0 % | 0 % | 0 % |

**Methods sharing a prefix of identical comparisons (same seed); expected when they share a code path and schedule**

| task | method 1 | method 2 | seeds | mean identical prefix (comparisons) | fully identical | identical recommendations |
| --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 8.8 | 2 | 2 |
| RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 12.8 | 3 | 3 |
| RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 13.4 | 3 | 3 |
| RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 13.4 | 4 | 4 |

## F. Determinism (reruns) — NA

- **NA** determinism not checked in this invocation (use --rerun K --code-dir DIR)

## G. Statistics (independent recomputation) — WARN

- **WARN** 2 different tasks in this directory share λ = 0 (RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60; RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60): a summary or figure keyed by (λ, method) would overwrite or pool runs of different tasks — check the project's summary with --diff-summary
- **WARN** 2 different tasks in this directory share λ = 1 (RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60; RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60): a summary or figure keyed by (λ, method) would overwrite or pool runs of different tasks — check the project's summary with --diff-summary
- **NA** no project summary given (--diff-summary FILE): the audit's tables were not diffed against the project's
- **INFO** statistics written to reports/v2E/v2_E1_confirm_stats.csv (one row per task × method × checkpoint, and per method pair)
- **PASS** independent statistics computed per task for 4 task(s); nothing is pooled across tasks; paired differences use the seed intersection

**RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.02696**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0067 ± 0.0057 | 0.0011 ± 0.0011 | 0.0011 ± 0.0011 | 0.04 | 0.0000 |
| oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0000 ± 0.0000 | 0.0000 ± 0.0000 | 0.0000 ± 0.0000 | 0.00 | 0.0000 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0376 ± 0.0059 | 0.0017 ± 0.0008 | 0.0028 ± 0.0012 | 0.10 | 0.0000 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0166 ± 0.0064 | 0.0065 ± 0.0025 | 0.0036 ± 0.0016 | 0.14 | 0.0000 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0211 ± 0.0057 | 0.0023 ± 0.0010 | 0.0011 ± 0.0007 | 0.04 | 0.0000 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0343 ± 0.0059 | 0.0028 ± 0.0011 | 0.0009 ± 0.0006 | 0.04 | 0.0000 |

**RE33/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − oracle | 20 | +0.0011 ± 0.0011 | +0.04 | 0/20 |
| bope − ours_v2_beta1 | 20 | -0.0017 ± 0.0014 | -0.06 | 5/20 |
| bope − pbo_eubo | 20 | -0.0026 ± 0.0020 | -0.10 | 5/20 |
| bope − pbo_v2_beta1 | 20 | -0.0000 ± 0.0013 | -0.00 | 4/20 |
| bope − sim_design_composite_v2_beta1 | 20 | +0.0001 ± 0.0013 | +0.00 | 3/20 |
| oracle − ours_v2_beta1 | 20 | -0.0028 ± 0.0012 | -0.10 | 6/20 |
| oracle − pbo_eubo | 20 | -0.0036 ± 0.0016 | -0.14 | 5/20 |
| oracle − pbo_v2_beta1 | 20 | -0.0011 ± 0.0007 | -0.04 | 4/20 |
| oracle − sim_design_composite_v2_beta1 | 20 | -0.0009 ± 0.0006 | -0.04 | 3/20 |
| ours_v2_beta1 − pbo_eubo | 20 | -0.0009 ± 0.0021 | -0.03 | 5/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | +0.0017 ± 0.0010 | +0.06 | 3/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0018 ± 0.0012 | +0.07 | 2/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | +0.0026 ± 0.0018 | +0.09 | 3/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | +0.0027 ± 0.0018 | +0.10 | 3/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0001 ± 0.0007 | +0.01 | 3/20 |

**RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0030 ± 0.0007 | 0.0016 ± 0.0004 | 0.0015 ± 0.0004 | 0.09 | 0.0008 |
| oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0009 ± 0.0002 | 0.0001 ± 0.0000 | 0.0000 ± 0.0000 | 0.00 | 1.9e-05 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0087 ± 0.0016 | 0.0053 ± 0.0011 | 0.0034 ± 0.0007 | 0.21 | 0.0025 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0113 ± 0.0027 | 0.0080 ± 0.0021 | 0.0071 ± 0.0017 | 0.43 | 0.0060 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0253 ± 0.0039 | 0.0145 ± 0.0022 | 0.0073 ± 0.0017 | 0.44 | 0.0050 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0134 ± 0.0025 | 0.0048 ± 0.0011 | 0.0037 ± 0.0009 | 0.23 | 0.0026 |

**RE37/chebyshev/bump[0,1,2,3]/lam=0/native/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − oracle | 20 | +0.0015 ± 0.0004 | +0.09 | 0/20 |
| bope − ours_v2_beta1 | 20 | -0.0018 ± 0.0007 | -0.11 | 11/20 |
| bope − pbo_eubo | 20 | -0.0056 ± 0.0018 | -0.34 | 16/20 |
| bope − pbo_v2_beta1 | 20 | -0.0057 ± 0.0018 | -0.35 | 14/20 |
| bope − sim_design_composite_v2_beta1 | 20 | -0.0022 ± 0.0010 | -0.13 | 13/20 |
| oracle − ours_v2_beta1 | 20 | -0.0034 ± 0.0007 | -0.20 | 20/20 |
| oracle − pbo_eubo | 20 | -0.0071 ± 0.0017 | -0.43 | 20/20 |
| oracle − pbo_v2_beta1 | 20 | -0.0073 ± 0.0017 | -0.44 | 20/20 |
| oracle − sim_design_composite_v2_beta1 | 20 | -0.0037 ± 0.0009 | -0.23 | 20/20 |
| ours_v2_beta1 − pbo_eubo | 20 | -0.0038 ± 0.0019 | -0.23 | 13/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | -0.0039 ± 0.0018 | -0.24 | 14/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0004 ± 0.0013 | -0.02 | 8/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | -0.0001 ± 0.0016 | -0.01 | 11/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | +0.0034 ± 0.0019 | +0.21 | 7/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0035 ± 0.0020 | +0.22 | 8/20 |

**RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.02696**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.3129 ± 0.0039 | 0.3158 ± 0.0043 | 0.3157 ± 0.0043 | 11.71 | 0.3201 |
| oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0009 ± 0.0002 | 0.0003 ± 0.0001 | 0.0002 ± 0.0001 | 0.01 | 8.9e-05 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0840 ± 0.0086 | 0.0299 ± 0.0062 | 0.0132 ± 0.0034 | 0.49 | 0.0058 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0511 ± 0.0071 | 0.0339 ± 0.0061 | 0.0319 ± 0.0058 | 1.18 | 0.0241 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.1167 ± 0.0196 | 0.0478 ± 0.0134 | 0.0188 ± 0.0060 | 0.70 | 0.0103 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0913 ± 0.0101 | 0.0221 ± 0.0050 | 0.0108 ± 0.0024 | 0.40 | 0.0076 |

**RE33/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − oracle | 20 | +0.3155 ± 0.0043 | +11.70 | 0/20 |
| bope − ours_v2_beta1 | 20 | +0.3025 ± 0.0050 | +11.22 | 0/20 |
| bope − pbo_eubo | 20 | +0.2839 ± 0.0069 | +10.53 | 0/20 |
| bope − pbo_v2_beta1 | 20 | +0.2970 ± 0.0075 | +11.01 | 0/20 |
| bope − sim_design_composite_v2_beta1 | 20 | +0.3050 ± 0.0047 | +11.31 | 0/20 |
| oracle − ours_v2_beta1 | 20 | -0.0130 ± 0.0034 | -0.48 | 20/20 |
| oracle − pbo_eubo | 20 | -0.0317 ± 0.0058 | -1.17 | 20/20 |
| oracle − pbo_v2_beta1 | 20 | -0.0186 ± 0.0060 | -0.69 | 20/20 |
| oracle − sim_design_composite_v2_beta1 | 20 | -0.0106 ± 0.0024 | -0.39 | 20/20 |
| ours_v2_beta1 − pbo_eubo | 20 | -0.0187 ± 0.0070 | -0.69 | 15/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | -0.0056 ± 0.0058 | -0.21 | 13/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0024 ± 0.0037 | +0.09 | 9/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | +0.0131 ± 0.0070 | +0.49 | 5/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | +0.0211 ± 0.0064 | +0.78 | 5/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0080 ± 0.0067 | +0.30 | 7/20 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.1441 ± 0.0060 | 0.1492 ± 0.0014 | 0.1484 ± 0.0015 | 9.03 | 0.1472 |
| oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0018 ± 0.0016 | 0.0001 ± 0.0000 | 0.0001 ± 0.0000 | 0.00 | 3.6e-05 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0324 ± 0.0039 | 0.0082 ± 0.0022 | 0.0033 ± 0.0006 | 0.20 | 0.0027 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0361 ± 0.0051 | 0.0194 ± 0.0046 | 0.0153 ± 0.0045 | 0.93 | 0.0050 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0556 ± 0.0070 | 0.0140 ± 0.0029 | 0.0050 ± 0.0015 | 0.30 | 0.0038 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0370 ± 0.0046 | 0.0108 ± 0.0028 | 0.0060 ± 0.0024 | 0.37 | 0.0022 |

**RE37/chebyshev/bump[0,1,2,3]/lam=1/native/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − oracle | 20 | +0.1484 ± 0.0015 | +9.02 | 0/20 |
| bope − ours_v2_beta1 | 20 | +0.1451 ± 0.0015 | +8.82 | 0/20 |
| bope − pbo_eubo | 20 | +0.1331 ± 0.0044 | +8.09 | 0/20 |
| bope − pbo_v2_beta1 | 20 | +0.1434 ± 0.0018 | +8.72 | 0/20 |
| bope − sim_design_composite_v2_beta1 | 20 | +0.1424 ± 0.0024 | +8.66 | 0/20 |
| oracle − ours_v2_beta1 | 20 | -0.0033 ± 0.0006 | -0.20 | 20/20 |
| oracle − pbo_eubo | 20 | -0.0153 ± 0.0045 | -0.93 | 20/20 |
| oracle − pbo_v2_beta1 | 20 | -0.0049 ± 0.0015 | -0.30 | 20/20 |
| oracle − sim_design_composite_v2_beta1 | 20 | -0.0060 ± 0.0024 | -0.36 | 20/20 |
| ours_v2_beta1 − pbo_eubo | 20 | -0.0120 ± 0.0043 | -0.73 | 15/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | -0.0016 ± 0.0015 | -0.10 | 10/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0027 ± 0.0023 | -0.16 | 8/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | +0.0104 ± 0.0051 | +0.63 | 7/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | +0.0093 ± 0.0046 | +0.57 | 6/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0011 ± 0.0028 | -0.06 | 11/20 |

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
