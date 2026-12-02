# Audit report — ../results/pilot_re37

Generated 2026-11-30 13:13 by `audit/audit.py` (audit seed 20261130). Logs: 90 runs, 2 task(s). Code dir: `../code`. Wall time 9 s.

## Verdict: **FAIL**

| check | status | FAIL | WARN | not checkable |
| --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | WARN | 0 | 6 | 1 |
| B. Simulated human (calibration, orientation, dependence, query quality) | WARN | 0 | 5 | 0 |
| C. Information access and budgets | PASS | 0 | 0 | 0 |
| D. Completeness, balance, mixtures | PASS | 0 | 0 | 2 |
| E. Model health | FAIL | 5 | 9 | 2 |
| F. Determinism (reruns) | NA | 0 | 0 | 1 |
| G. Statistics (independent recomputation) | PASS | 0 | 0 | 0 |
| H. Metamorphic tests on the code | NA | 0 | 0 | 1 |

## All FAIL findings

- **E** bope: 46 hyperparameter fits per run end 'not converged' (0.76 per human comparison) — the model fits are not at an optimum; typical of a hyperparameter pinned at a bound/prior cliff
- **E** ours_joint: 43 hyperparameter fits per run end 'not converged' (0.72 per human comparison) — the model fits are not at an optimum; typical of a hyperparameter pinned at a bound/prior cliff
- **E** ours_joint_interleaved: 39 hyperparameter fits per run end 'not converged' (0.65 per human comparison) — the model fits are not at an optimum; typical of a hyperparameter pinned at a bound/prior cliff
- **E** pbo_eubo: 33 hyperparameter fits per run end 'not converged' (0.55 per human comparison) — the model fits are not at an optimum; typical of a hyperparameter pinned at a bound/prior cliff
- **E** sim_design_composite: 39 hyperparameter fits per run end 'not converged' (0.65 per human comparison) — the model fits are not at an optimum; typical of a hyperparameter pinned at a bound/prior cliff

## A. Ground truth (U, regret, optimum, reference levels) — WARN

- **WARN** RE37/chebyshev/held_back/lam=0/native/err=0.2/b60: boundary optimum — 2/4 coordinates of x* on a bound; best cube corner has regret 3.5 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/held_back/lam=0/native/err=0.2/b60: near-deterministic human — sd(U)/s = 9.1, range(U)/s = 50, random pairs answered against the true order 4.2 % of the time; latent variance 83 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE37/chebyshev/held_back/lam=0/native/err=0.2/b60: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0295, centre 0.0985, BOPE floor 0.0000)
  - pbo_eubo (0.0216, n = 5): best of 120 random
- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.2/b60: boundary optimum — 3/4 coordinates of x* on a bound; best cube corner has regret 3.0 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.2/b60: near-deterministic human — sd(U)/s = 12.5, range(U)/s = 84, random pairs answered against the true order 3.1 % of the time; latent variance 155 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.2/b60: 6 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0249, centre 0.3264, BOPE floor 0.0948)
  - bope (0.1015, n = 5): best corner; ours_joint (0.0278, n = 5): best corner; ours_two_phase (0.0828, n = 5): best corner; ours_two_phase_fixedhp (0.0760, n = 5): best corner; separate_sum (0.0310, n = 5): best corner; sim_design_composite (0.0609, n = 5): best corner
- **NA** normalisation ranges (lo, hi), the lift matrix and the cached x_opt are not in the logs; ranges were read from the config file given to the audit
- **INFO** recomputed: U at 1080 recommendations (max |diff| 2.2e-16), 1080 regrets (max 2.2e-16), 2800 simulation outputs (max 0.0e+00), 700 oracle values (max 2.2e-16)
- **PASS** RE37: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00)
- **PASS** RE37/chebyshev/held_back/lam=0/native/err=0.2/b60: logged noise_scale_s equals the audit's recomputation (0.008429630845)
- **PASS** RE37/chebyshev/held_back/lam=0/native/err=0.2/b60: logged c_a equals the audit's recomputation (0.3412275861)
- **PASS** RE37/chebyshev/held_back/lam=0/native/err=0.2/b60: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/held_back/lam=0/native/err=0.2/b60: cached u_opt is attained at the cached x_opt under the audit's U (diff 0.00e+00)
- **PASS** RE37/chebyshev/held_back/lam=0/native/err=0.2/b60: logged u_opt agrees with the audit's own optimum (audit − log = 0.00e+00 = 0.0e+00 s; best by audit optimiser (lbfgs))
- **PASS** RE37/chebyshev/held_back/lam=1/native/err=0.2/b60: logged noise_scale_s equals the audit's recomputation (0.008429630845)
- **PASS** RE37/chebyshev/held_back/lam=1/native/err=0.2/b60: logged c_a equals the audit's recomputation (0.3412275861)
- **PASS** RE37/chebyshev/held_back/lam=1/native/err=0.2/b60: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/held_back/lam=1/native/err=0.2/b60: cached u_opt is attained at the cached x_opt under the audit's U (diff 1.11e-16)
- **PASS** RE37/chebyshev/held_back/lam=1/native/err=0.2/b60: logged u_opt agrees with the audit's own optimum (audit − log = 1.67e-16 = 2.0e-14 s; best by audit optimiser (lbfgs))

**Reference levels per task (regret in U units and in noise scales s; all from the audit's own optimum)**

| task | s | sd(U)/s | BT error, random pairs | x* coords on bound | BOPE floor | best corner | centre |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | 0.00843 | 9.1 | 4.2 % | 2/4 | 0.0000 (0.0 s) | 0.0295 (3.5 s) | 0.0985 (12 s) |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | 0.00843 | 12.5 | 3.1 % | 3/4 | 0.0948 (11.3 s) | 0.0249 (3.0 s) | 0.3264 (39 s) |

**Methods against the reference levels (design count N = N_S + 2 N_D; 'seeds below' = seeds whose final regret is below the level)**

| task | method | seeds | mean final regret | N | E[best of N random] | seeds below best corner | seeds below BOPE floor | levels NOT beaten in mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | bope | 5 | 0.0016 | 40 | 0.0267 | 5/5 | – | – |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | oracle | 5 | 2.5e-05 | 70 | 0.0208 | 5/5 | – | – |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_joint | 5 | 0.0022 | 100 | 0.0178 | 5/5 | – | – |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_joint_interleaved | 5 | 0.0047 | 100 | 0.0178 | 5/5 | – | – |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_two_phase | 5 | 0.0021 | 100 | 0.0178 | 5/5 | – | – |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_two_phase_fixedhp | 5 | 0.0036 | 100 | 0.0178 | 5/5 | – | – |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | pbo_eubo | 5 | 0.0216 | 120 | 0.0165 | 2/5 | – | best of 120 random |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | separate_sum | 5 | 0.0093 | 100 | 0.0178 | 5/5 | – | – |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | sim_design_composite | 5 | 0.0062 | 160 | 0.0147 | 5/5 | – | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | bope | 5 | 0.1015 | 40 | 0.1278 | 0/5 | 0/5 | best corner |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | oracle | 5 | 1.3e-05 | 70 | 0.1079 | 5/5 | 5/5 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_joint | 5 | 0.0278 | 100 | 0.0969 | 3/5 | 5/5 | best corner |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_joint_interleaved | 5 | 0.0155 | 100 | 0.0969 | 3/5 | 5/5 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_two_phase | 5 | 0.0828 | 100 | 0.0969 | 1/5 | 1/5 | best corner |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_two_phase_fixedhp | 5 | 0.0760 | 100 | 0.0969 | 0/5 | 4/5 | best corner |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | pbo_eubo | 5 | 0.0222 | 120 | 0.0917 | 1/5 | 5/5 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | separate_sum | 5 | 0.0310 | 100 | 0.0969 | 2/5 | 5/5 | best corner |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | sim_design_composite | 5 | 0.0609 | 160 | 0.0840 | 1/5 | 4/5 | best corner |

## B. Simulated human (calibration, orientation, dependence, query quality) — WARN

- **WARN** RE37/chebyshev/held_back/lam=0/native/err=0.2/b60: pbo_eubo [D] 38 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.2/b60: pbo_eubo [D] 56 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.2/b60: separate_sum [D] 40 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/held_back/lam=0/native/err=0.2/b60: for 12 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 94 % (median |gap| 32.2 s); ours_joint [D] 75 % (median |gap| 33.2 s); ours_joint [O] 96 % (median |gap| 33.4 s); ours_joint_interleaved [D] 71 % (median |gap| 32.6 s); ours_joint_interleaved [O] 91 % (median |gap| 31.9 s); ours_two_phase [D] 98 % (median |gap| 18.4 s); ours_two_phase [O] 93 % (median |gap| 29.9 s); ours_two_phase_fixedhp [O] 93 % (median |gap| 29.9 s); pbo_eubo [D] 94 % (median |gap| 26.6 s); separate_sum [D] 85 % (median |gap| 19.0 s); separate_sum [O] 93 % (median |gap| 29.9 s); sim_design_composite [D] 96 % (median |gap| 42.6 s)
- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.2/b60: for 13 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 94 % (median |gap| 32.2 s); ours_joint [D] 96 % (median |gap| 36.9 s); ours_joint [O] 96 % (median |gap| 33.4 s); ours_joint_interleaved [D] 93 % (median |gap| 39.8 s); ours_joint_interleaved [O] 94 % (median |gap| 32.3 s); ours_two_phase [D] 96 % (median |gap| 32.3 s); ours_two_phase [O] 93 % (median |gap| 29.9 s); ours_two_phase_fixedhp [D] 87 % (median |gap| 17.1 s); ours_two_phase_fixedhp [O] 93 % (median |gap| 29.9 s); pbo_eubo [D] 92 % (median |gap| 49.2 s); separate_sum [D] 92 % (median |gap| 37.6 s); separate_sum [O] 93 % (median |gap| 29.9 s); sim_design_composite [D] 94 % (median |gap| 39.0 s)
- PASS × 28 (e.g. RE37/chebyshev/held_back/lam=0/native/err=0.2/b60: bope [O] n = 300: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -0.14, agreement 0.980 vs expected 0.977, scale multiplier 3.90))
- **PASS** all O-comparisons pooled (n = 2100): z = -0.33, p = 0.738
- **PASS** all D-comparisons pooled (n = 2700): z = +0.75, p = 0.456

**Simulated human: calibration, orientation, dependence (per task, method, query type)**

| task | method | type | n | observed P(first) | expected | z | agreement with true order (obs / exp) | fitted 1/s multiplier | dependence on a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | bope | O | 300 | 0.520 | 0.521 | -0.14 (MC) | 0.980 / 0.977 | 3.90 (p=0.082) | λ = 0: a ≡ 0, not testable |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_joint | D | 150 | 0.553 | 0.555 | -0.07 (MC) | 0.927 / 0.928 | 1.19 (p=0.61) | λ = 0: a ≡ 0, not testable |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_joint | O | 150 | 0.460 | 0.461 | -0.17 (MC) | 0.993 / 0.991 | 1.73 (p=0.42) | λ = 0: a ≡ 0, not testable |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_joint_interleaved | D | 150 | 0.487 | 0.516 | -1.61 (MC) | 0.920 / 0.926 | 0.83 (p=0.47) | λ = 0: a ≡ 0, not testable |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_joint_interleaved | O | 150 | 0.527 | 0.530 | -0.32 (MC) | 0.980 / 0.978 | 0.90 (p=0.8) | λ = 0: a ≡ 0, not testable |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_two_phase | D | 150 | 0.440 | 0.445 | -0.98 (MC) | 1.000 / 0.993 | 20.00 (p=0.15) | λ = 0: a ≡ 0, not testable |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_two_phase | O | 150 | 0.553 | 0.553 | +0.04 (MC) | 0.987 / 0.981 | 3.50 (p=0.15) | λ = 0: a ≡ 0, not testable |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_two_phase_fixedhp | D | 150 | 0.440 | 0.447 | -0.24 (MC) | 0.820 / 0.801 | 1.12 (p=0.69) | λ = 0: a ≡ 0, not testable |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_two_phase_fixedhp | O | 150 | 0.553 | 0.553 | +0.04 (MC) | 0.987 / 0.981 | 3.50 (p=0.15) | λ = 0: a ≡ 0, not testable |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | pbo_eubo | D | 300 | 0.530 | 0.521 | +1.57 (MC) | 0.983 / 0.985 | 0.94 (p=0.87) | λ = 0: a ≡ 0, not testable |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | separate_sum | D | 150 | 0.500 | 0.487 | +0.91 (MC) | 0.987 / 0.957 | 1.61 (p=0.21) | λ = 0: a ≡ 0, not testable |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | separate_sum | O | 150 | 0.553 | 0.553 | +0.04 (MC) | 0.987 / 0.981 | 3.50 (p=0.15) | λ = 0: a ≡ 0, not testable |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | sim_design_composite | D | 300 | 0.533 | 0.530 | +0.86 (MC) | 0.987 / 0.993 | 0.61 (p=0.12) | λ = 0: a ≡ 0, not testable |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | bope | O | 300 | 0.520 | 0.521 | -0.14 (MC) | 0.980 / 0.977 | 3.90 (p=0.082) | weight of a: 0.02 (should be 0; LR p = 0.67; logL(g) − logL(g + a) = +89.6) |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_joint | D | 150 | 0.473 | 0.482 | -1.24 (MC) | 0.980 / 0.989 | 0.68 (p=0.4) | weight of a: 0.84 (should be 1; LR p = 0.21; logL(U) − logL(g∘h only) = +34.2) |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_joint | O | 150 | 0.460 | 0.461 | -0.17 (MC) | 0.993 / 0.991 | 1.73 (p=0.42) | weight of a: 0.05 (should be 0; LR p = 0.51; logL(g) − logL(g + a) = +52.1) |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_joint_interleaved | D | 150 | 0.507 | 0.512 | -0.60 (MC) | 0.993 / 0.986 | 1.36 (p=0.55) | weight of a: 1.02 (should be 1; LR p = 0.83; logL(U) − logL(g∘h only) = +230.5) |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_joint_interleaved | O | 150 | 0.533 | 0.537 | -0.45 (MC) | 0.973 / 0.984 | 0.64 (p=0.25) | weight of a: 0.00 (should be 0; LR p = 0.97; logL(g) − logL(g + a) = +57.4) |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_two_phase | D | 150 | 0.427 | 0.419 | +0.99 (MC) | 0.980 / 0.987 | 1.65 (p=0.58) | weight of a: 0.99 (should be 1; LR p = 0.83; logL(U) − logL(g∘h only) = +30.9) |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_two_phase | O | 150 | 0.553 | 0.553 | +0.04 (MC) | 0.987 / 0.981 | 3.50 (p=0.15) | weight of a: 0.02 (should be 0; LR p = 0.76; logL(g) − logL(g + a) = +87.5) |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_two_phase_fixedhp | D | 150 | 0.500 | 0.477 | +2.05 (MC) | 0.967 / 0.976 | 0.88 (p=0.6) | weight of a: 1.00 (should be 1; LR p = 0.98; logL(U) − logL(g∘h only) = +71.4) |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_two_phase_fixedhp | O | 150 | 0.553 | 0.553 | +0.04 (MC) | 0.987 / 0.981 | 3.50 (p=0.15) | weight of a: 0.02 (should be 0; LR p = 0.76; logL(g) − logL(g + a) = +87.5) |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | pbo_eubo | D | 300 | 0.520 | 0.516 | +0.56 (MC) | 0.990 / 0.981 | 1.49 (p=0.27) | weight of a: 0.98 (should be 1; LR p = 0.53; logL(U) − logL(g∘h only) = +729.4) |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | separate_sum | D | 150 | 0.527 | 0.518 | +0.95 (MC) | 0.973 / 0.980 | 0.92 (p=0.87) | weight of a: 1.00 (should be 1; LR p = 0.96; logL(U) − logL(g∘h only) = +309.0) |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | separate_sum | O | 150 | 0.553 | 0.553 | +0.04 (MC) | 0.987 / 0.981 | 3.50 (p=0.15) | weight of a: 0.02 (should be 0; LR p = 0.76; logL(g) − logL(g + a) = +87.5) |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | sim_design_composite | D | 300 | 0.507 | 0.502 | +0.84 (MC) | 0.980 / 0.986 | 1.20 (p=0.62) | weight of a: 0.88 (should be 1; LR p = 0.024; logL(U) − logL(g∘h only) = +75.1) |

**Query quality**

| task | method | type | n | foregone (|gap| > 3 s) | median |gap| / s | near-duplicate | repeated pair | comparison designs on a cube vertex |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | bope | O | 300 | 94 % | 32.2 | 0.0 % | 0 % | – |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_joint | D | 150 | 75 % | 33.2 | 0.0 % | 1 % | 11 % |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_joint | O | 150 | 96 % | 33.4 | 0.0 % | 0 % | – |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_joint_interleaved | D | 150 | 71 % | 32.6 | 0.0 % | 0 % | 7 % |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_joint_interleaved | O | 150 | 91 % | 31.9 | 0.0 % | 0 % | – |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_two_phase | D | 150 | 98 % | 18.4 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_two_phase | O | 150 | 93 % | 29.9 | 0.0 % | 1 % | – |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_two_phase_fixedhp | D | 150 | 42 % | 1.5 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_two_phase_fixedhp | O | 150 | 93 % | 29.9 | 0.0 % | 1 % | – |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | pbo_eubo | D | 300 | 94 % | 26.6 | 0.0 % | 38 % | 62 % |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | separate_sum | D | 150 | 85 % | 19.0 | 0.0 % | 0 % | 24 % |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | separate_sum | O | 150 | 93 % | 29.9 | 0.0 % | 1 % | – |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | sim_design_composite | D | 300 | 96 % | 42.6 | 0.0 % | 0 % | 14 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | bope | O | 300 | 94 % | 32.2 | 0.0 % | 0 % | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_joint | D | 150 | 96 % | 36.9 | 0.0 % | 1 % | 15 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_joint | O | 150 | 96 % | 33.4 | 0.0 % | 0 % | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_joint_interleaved | D | 150 | 93 % | 39.8 | 0.0 % | 0 % | 8 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_joint_interleaved | O | 150 | 94 % | 32.3 | 0.0 % | 0 % | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_two_phase | D | 150 | 96 % | 32.3 | 0.0 % | 0 % | 1 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_two_phase | O | 150 | 93 % | 29.9 | 0.0 % | 1 % | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_two_phase_fixedhp | D | 150 | 87 % | 17.1 | 0.0 % | 0 % | 1 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_two_phase_fixedhp | O | 150 | 93 % | 29.9 | 0.0 % | 1 % | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | pbo_eubo | D | 300 | 92 % | 49.2 | 0.0 % | 56 % | 73 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | separate_sum | D | 150 | 92 % | 37.6 | 0.0 % | 40 % | 70 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | separate_sum | O | 150 | 93 % | 29.9 | 0.0 % | 1 % | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | sim_design_composite | D | 300 | 94 % | 39.0 | 0.0 % | 0 % | 14 % |

**Binned reliability, all O-comparisons in the directory**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 914 | 0.000 | 0.000 | -0.48 |
| [0.02, 0.10) | 23 | 0.054 | 0.000 | -1.15 |
| [0.10, 0.30) | 14 | 0.155 | 0.143 | -0.13 |
| [0.30, 0.50) | 53 | 0.423 | 0.377 | -0.67 |
| [0.50, 0.70) | 19 | 0.581 | 0.526 | -0.48 |
| [0.70, 0.90) | 14 | 0.782 | 0.929 | +1.36 |
| [0.90, 0.98) | 31 | 0.939 | 0.968 | +0.67 |
| [0.98, 1.00) | 1032 | 1.000 | 1.000 | +0.70 |

**Binned reliability, all D-comparisons in the directory**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 1162 | 0.000 | 0.002 | +2.44 |
| [0.02, 0.10) | 49 | 0.052 | 0.061 | +0.29 |
| [0.10, 0.30) | 70 | 0.183 | 0.143 | -0.87 |
| [0.30, 0.50) | 70 | 0.402 | 0.443 | +0.70 |
| [0.50, 0.70) | 75 | 0.596 | 0.600 | +0.08 |
| [0.70, 0.90) | 51 | 0.799 | 0.843 | +0.79 |
| [0.90, 0.98) | 50 | 0.946 | 0.960 | +0.45 |
| [0.98, 1.00) | 1173 | 1.000 | 1.000 | +0.57 |

## C. Information access and budgets — PASS

- **PASS** per-run information access, counts and budgets: 0 violation(s) in 90 runs
- **PASS** RE37/chebyshev/held_back/lam=0/native/err=0.2/b60: simulation and comparison counts equal across methods that should match
- **PASS** RE37/chebyshev/held_back/lam=1/native/err=0.2/b60: simulation and comparison counts equal across methods that should match
- **PASS** initial designs identical across methods (and λ) for the same problem/dimension/seed: 5/5 (problem, seed) cells consistent
- **PASS** methods without design comparisons are λ-invariant: 5/5 (method, seed) pairs have identical query sequences and labels across λ

**Query counts per task and method (mean [min–max] over seeds)**

| task | method | runs | N_S | N_O | N_D |
| --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | bope | 5 | 40.0 [40–40] | 60.0 [60–60] | 0.0 [0–0] |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | oracle | 5 | 70.0 [70–70] | 0.0 [0–0] | 0.0 [0–0] |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_joint | 5 | 40.0 [40–40] | 30.0 [30–30] | 30.0 [30–30] |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_joint_interleaved | 5 | 40.0 [40–40] | 30.0 [30–30] | 30.0 [30–30] |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_two_phase | 5 | 40.0 [40–40] | 30.0 [30–30] | 30.0 [30–30] |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_two_phase_fixedhp | 5 | 40.0 [40–40] | 30.0 [30–30] | 30.0 [30–30] |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | pbo_eubo | 5 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | separate_sum | 5 | 40.0 [40–40] | 30.0 [30–30] | 30.0 [30–30] |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | sim_design_composite | 5 | 40.0 [40–40] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | bope | 5 | 40.0 [40–40] | 60.0 [60–60] | 0.0 [0–0] |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | oracle | 5 | 70.0 [70–70] | 0.0 [0–0] | 0.0 [0–0] |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_joint | 5 | 40.0 [40–40] | 30.0 [30–30] | 30.0 [30–30] |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_joint_interleaved | 5 | 40.0 [40–40] | 30.0 [30–30] | 30.0 [30–30] |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_two_phase | 5 | 40.0 [40–40] | 30.0 [30–30] | 30.0 [30–30] |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_two_phase_fixedhp | 5 | 40.0 [40–40] | 30.0 [30–30] | 30.0 [30–30] |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | pbo_eubo | 5 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | separate_sum | 5 | 40.0 [40–40] | 30.0 [30–30] | 30.0 [30–30] |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | sim_design_composite | 5 | 40.0 [40–40] | 0.0 [0–0] | 60.0 [60–60] |

## D. Completeness, balance, mixtures — PASS

- **NA** no task list given (--tasks): cells or whole methods/problems that never produced a log cannot be detected, only imbalance among what is present
- **NA** code version (commit/hash of pmpbo) is not in the logs: mixed code versions can only be inferred from schema/engine/config differences. Log files were written over 30 min
- **PASS** 90/90 logs have the full checkpoint sequence
- **PASS** RE37/chebyshev/held_back/lam=0/native/err=0.2/b60: 9 methods, identical seed set (5 seeds) for all
- **PASS** RE37/chebyshev/held_back/lam=1/native/err=0.2/b60: 9 methods, identical seed set (5 seeds) for all
- **PASS** library versions: 1 distinct set(s)
- **PASS** one thread count (1) for all runs

**Seeds present per task and method**

| task | method | n | seeds | missing vs union |
| --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | bope | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | oracle | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_joint | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_joint_interleaved | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_two_phase | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_two_phase_fixedhp | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | pbo_eubo | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | separate_sum | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | sim_design_composite | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | bope | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | oracle | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_joint | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_joint_interleaved | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_two_phase | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_two_phase_fixedhp | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | pbo_eubo | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | separate_sum | 5 | 0,1,2,3,4 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | sim_design_composite | 5 | 0,1,2,3,4 | – |

## E. Model health — FAIL

- **FAIL** bope: 46 hyperparameter fits per run end 'not converged' (0.76 per human comparison) — the model fits are not at an optimum; typical of a hyperparameter pinned at a bound/prior cliff
- **FAIL** ours_joint: 43 hyperparameter fits per run end 'not converged' (0.72 per human comparison) — the model fits are not at an optimum; typical of a hyperparameter pinned at a bound/prior cliff
- **FAIL** ours_joint_interleaved: 39 hyperparameter fits per run end 'not converged' (0.65 per human comparison) — the model fits are not at an optimum; typical of a hyperparameter pinned at a bound/prior cliff
- **FAIL** pbo_eubo: 33 hyperparameter fits per run end 'not converged' (0.55 per human comparison) — the model fits are not at an optimum; typical of a hyperparameter pinned at a bound/prior cliff
- **FAIL** sim_design_composite: 39 hyperparameter fits per run end 'not converged' (0.65 per human comparison) — the model fits are not at an optimum; typical of a hyperparameter pinned at a bound/prior cliff
- **WARN** ours_two_phase: 19.8 non-converged fits per run (0.33 per comparison)
- **WARN** ours_two_phase_fixedhp: 17.4 non-converged fits per run (0.29 per comparison)
- **WARN** separate_sum: 25.2 non-converged fits per run (0.42 per comparison)
- **WARN** RE37/chebyshev/held_back/lam=0/native/err=0.2/b60: amplitude shrinkage at the final checkpoint for 7 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.26; ours_joint: slope_gh = 0.21; ours_joint_interleaved: slope_gh = 0.29; ours_two_phase: slope_gh = 0.25; ours_two_phase_fixedhp: slope_gh = 0.26; separate_sum: slope_gh = 0.25; sim_design_composite: slope_gh = 0.19
- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.2/b60: amplitude shrinkage at the final checkpoint for 7 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.26; ours_joint: slope_gh = 0.24; ours_joint_interleaved: slope_gh = 0.24; ours_two_phase: slope_gh = 0.25; ours_two_phase_fixedhp: slope_gh = 0.25; separate_sum: slope_gh = 0.25; sim_design_composite: slope_gh = 0.19
- **WARN** RE37/chebyshev/held_back/lam=0/native/err=0.2/b60: pbo_eubo — final recommendation is an exact cube vertex in 3/5 runs (true optimum is not a vertex: 2/4 coordinates on a bound); its regret is then the regret of a corner (best corner: 0.0295), not evidence of learning
- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.2/b60: pbo_eubo — final recommendation is an exact cube vertex in 4/5 runs (true optimum is not a vertex: 3/4 coordinates on a bound); its regret is then the regret of a corner (best corner: 0.0249), not evidence of learning
- **WARN** RE37/chebyshev/held_back/lam=1/native/err=0.2/b60: pbo_eubo — recommendation frozen (bit-identical) over the second half of the run in 60 % of runs
- **WARN** ours_two_phase (budget 60): 4/5 seeds ask exactly the same queries and get the same labels at different λ — the design comparisons carried no information about a in those runs
- **NA** hyperparameter bounds/priors are not logged: pile-up at the directory-wide extreme is used as a proxy for 'at bound'; NOT logged at all: output scale, lengthscales — 'output scale at its bound' can only be seen through its symptoms (non-converged fits, amplitude slopes, λ-identical query sequences)
- **NA** fields absent from the logs that would make model-health checks direct: `code_version` (commit / content hash of pmpbo); `outcome_ranges` (normalisation ranges lo/hi used by the run); `x_opt` (the cached optimiser, not only u_opt); `hyperparameters` (kernel hyperparameters after every fit, with their bounds/priors); `fit_log` (per-fit convergence flag, iterations, gradient norm); `env` (OMP/MKL thread env, hostname, device)
- **INFO** identical-trajectory test across methods done for every method pair with common seeds
- **PASS** non-finite values: 0 log(s) affected
- **PASS** oracle (budget 60): query sequences differ across λ in all 5 seed pairs
- **PASS** ours_joint (budget 60): query sequences differ across λ in all 5 seed pairs
- **PASS** ours_joint_interleaved (budget 60): query sequences differ across λ in all 5 seed pairs
- **PASS** ours_two_phase_fixedhp (budget 60): query sequences differ across λ in all 5 seed pairs
- **PASS** pbo_eubo (budget 60): query sequences differ across λ in all 5 seed pairs
- **PASS** separate_sum (budget 60): query sequences differ across λ in all 5 seed pairs
- **PASS** sim_design_composite (budget 60): query sequences differ across λ in all 5 seed pairs

**Fit status (as logged)**

| method | runs | non-converged fits / run | per human comparison | fit exceptions | other events |
| --- | --- | --- | --- | --- | --- |
| bope | 10 | 45.8 | 0.76 | 0 | – |
| ours_joint | 10 | 43.1 | 0.72 | 0 | – |
| ours_joint_interleaved | 10 | 38.8 | 0.65 | 0 | – |
| ours_two_phase | 10 | 19.8 | 0.33 | 0 | – |
| ours_two_phase_fixedhp | 10 | 17.4 | 0.29 | 0 | – |
| pbo_eubo | 10 | 32.8 | 0.55 | 0 | – |
| separate_sum | 10 | 25.2 | 0.42 | 0 | – |
| sim_design_composite | 10 | 39.1 | 0.65 | 0 | – |

**Logged hyperparameters (checkpoint diagnostics); pile-up = share within 1 % of the directory-wide min / max**

| hyperparameter | method | n values | min | median | max | at min | at max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| rho | ours_joint | 120 | 0.032 | 0.105 | 0.281 | 0 % | 0 % |
| rho | ours_joint_interleaved | 120 | 0.030 | 0.090 | 0.294 | 1 % | 3 % |
| rho | sim_design_composite | 120 | 0.046 | 0.079 | 0.278 | 0 % | 0 % |

**Logged model diagnostics at the final checkpoint (mean over seeds; computed by pmpbo, not re-derived)**

| task | method | slope Û | slope ĝĥ | slope â | corr â | corr Û | corr ĝĥ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | bope | – | 0.26 | – | – | 0.90 | 0.90 |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_joint | – | 0.21 | – | – | 0.76 | 0.76 |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_joint_interleaved | – | 0.29 | – | – | 0.86 | 0.86 |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_two_phase | – | 0.25 | – | – | 0.90 | 0.90 |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_two_phase_fixedhp | – | 0.26 | – | – | 0.90 | 0.90 |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | pbo_eubo | – | – | – | – | 0.57 | – |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | separate_sum | – | 0.25 | – | – | 0.86 | 0.89 |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | sim_design_composite | – | 0.19 | – | – | 0.77 | 0.77 |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | bope | – | 0.26 | – | – | 0.61 | 0.90 |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_joint | – | 0.24 | – | 0.72 | 0.72 | 0.86 |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_joint_interleaved | – | 0.24 | – | 0.84 | 0.77 | 0.84 |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_two_phase | – | 0.25 | – | 0.39 | 0.65 | 0.90 |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_two_phase_fixedhp | – | 0.25 | – | 0.64 | 0.65 | 0.90 |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | pbo_eubo | – | – | – | – | 0.62 | – |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | separate_sum | – | 0.25 | – | – | 0.81 | 0.89 |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | sim_design_composite | – | 0.19 | – | 0.71 | 0.67 | 0.76 |

**Recommendations: cube corners and frozen recommendations**

| task | method | runs | final rec on exact vertex | final-rec coords exactly 0/1 | x* coords on bound | compared designs on vertex | frozen over 2nd half | never changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | bope | 5 | 0/5 | 50 % | 2/4 | – | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_joint | 5 | 0/5 | 45 % | 2/4 | 11 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_joint_interleaved | 5 | 0/5 | 60 % | 2/4 | 7 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_two_phase | 5 | 0/5 | 60 % | 2/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_two_phase_fixedhp | 5 | 0/5 | 50 % | 2/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | pbo_eubo | 5 | 3/5 | 85 % | 2/4 | 62 % | 40 % | 0 % |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | separate_sum | 5 | 0/5 | 40 % | 2/4 | 24 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | sim_design_composite | 5 | 0/5 | 50 % | 2/4 | 14 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | bope | 5 | 0/5 | 50 % | 3/4 | – | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_joint | 5 | 0/5 | 75 % | 3/4 | 15 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_joint_interleaved | 5 | 0/5 | 65 % | 3/4 | 8 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_two_phase | 5 | 0/5 | 55 % | 3/4 | 1 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_two_phase_fixedhp | 5 | 0/5 | 75 % | 3/4 | 1 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | pbo_eubo | 5 | 4/5 | 95 % | 3/4 | 73 % | 60 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | separate_sum | 5 | 1/5 | 80 % | 3/4 | 70 % | 0 % | 0 % |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | sim_design_composite | 5 | 0/5 | 65 % | 3/4 | 14 % | 0 % | 0 % |

**Methods sharing a prefix of identical comparisons (same seed); expected when they share a code path and schedule**

| task | method 1 | method 2 | seeds | mean identical prefix (comparisons) | fully identical | identical recommendations |
| --- | --- | --- | --- | --- | --- | --- |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | bope | ours_joint | 5 | 2.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | bope | ours_joint_interleaved | 5 | 1.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | bope | ours_two_phase | 5 | 30.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | bope | ours_two_phase_fixedhp | 5 | 30.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | bope | separate_sum | 5 | 30.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_joint | ours_joint_interleaved | 5 | 1.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_joint | ours_two_phase | 5 | 2.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_joint | ours_two_phase_fixedhp | 5 | 2.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_joint | separate_sum | 5 | 2.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_joint_interleaved | ours_two_phase | 5 | 1.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_joint_interleaved | ours_two_phase_fixedhp | 5 | 1.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_joint_interleaved | separate_sum | 5 | 1.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_two_phase | ours_two_phase_fixedhp | 5 | 33.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_two_phase | separate_sum | 5 | 32.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | ours_two_phase_fixedhp | separate_sum | 5 | 32.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 | pbo_eubo | sim_design_composite | 5 | 2.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | bope | ours_joint | 5 | 2.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | bope | ours_joint_interleaved | 5 | 1.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | bope | ours_two_phase | 5 | 30.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | bope | ours_two_phase_fixedhp | 5 | 30.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | bope | separate_sum | 5 | 30.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_joint | ours_joint_interleaved | 5 | 1.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_joint | ours_two_phase | 5 | 2.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_joint | ours_two_phase_fixedhp | 5 | 2.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_joint | separate_sum | 5 | 2.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_joint_interleaved | ours_two_phase | 5 | 1.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_joint_interleaved | ours_two_phase_fixedhp | 5 | 1.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_joint_interleaved | separate_sum | 5 | 1.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_two_phase | ours_two_phase_fixedhp | 5 | 33.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_two_phase | separate_sum | 5 | 32.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | ours_two_phase_fixedhp | separate_sum | 5 | 32.0 | 0 | 0 |
| RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 | pbo_eubo | sim_design_composite | 5 | 2.0 | 0 | 0 |

## F. Determinism (reruns) — NA

- **NA** determinism not checked in this invocation (use --rerun K --code-dir DIR)

## G. Statistics (independent recomputation) — PASS

- **INFO** statistics written to ../results/pilot_re37/AUDIT_REPORT_stats.csv (one row per task × method × checkpoint, and per method pair)
- **PASS** independent statistics computed per task for 2 task(s); nothing is pooled across tasks; paired differences use the seed intersection
- **PASS** diff against summary.md: 18/18 rows reproduced (n, mean and SE of final regret)

**RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 — regret (mean ± SE over seeds), s = 0.00843**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 5 | 0,1,2,3,4 | 0.0035 ± 0.0022 | 0.0016 ± 0.0010 | 0.0016 ± 0.0010 | 0.20 | 0.0010 |
| oracle | 5 | 0,1,2,3,4 | 0.0011 ± 0.0006 | 0.0001 ± 0.0000 | 0.0000 ± 0.0000 | 0.00 | 2.2e-05 |
| ours_joint | 5 | 0,1,2,3,4 | 0.0035 ± 0.0015 | 0.0022 ± 0.0012 | 0.0022 ± 0.0006 | 0.26 | 0.0023 |
| ours_joint_interleaved | 5 | 0,1,2,3,4 | 0.0094 ± 0.0030 | 0.0056 ± 0.0018 | 0.0047 ± 0.0015 | 0.56 | 0.0059 |
| ours_two_phase | 5 | 0,1,2,3,4 | 0.0035 ± 0.0022 | 0.0020 ± 0.0010 | 0.0021 ± 0.0010 | 0.25 | 0.0013 |
| ours_two_phase_fixedhp | 5 | 0,1,2,3,4 | 0.0035 ± 0.0022 | 0.0060 ± 0.0021 | 0.0036 ± 0.0013 | 0.42 | 0.0050 |
| pbo_eubo | 5 | 0,1,2,3,4 | 0.0231 ± 0.0064 | 0.0219 ± 0.0070 | 0.0216 ± 0.0069 | 2.56 | 0.0295 |
| separate_sum | 5 | 0,1,2,3,4 | 0.0035 ± 0.0022 | 0.0100 ± 0.0034 | 0.0093 ± 0.0031 | 1.11 | 0.0069 |
| sim_design_composite | 5 | 0,1,2,3,4 | 0.0102 ± 0.0068 | 0.0086 ± 0.0040 | 0.0062 ± 0.0024 | 0.74 | 0.0041 |

**RE37/chebyshev/held_back/lam=0/native/err=0.2/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − oracle | 5 | +0.0016 ± 0.0010 | +0.19 | 0/5 |
| bope − ours_joint | 5 | -0.0006 ± 0.0013 | -0.07 | 3/5 |
| bope − ours_joint_interleaved | 5 | -0.0031 ± 0.0023 | -0.37 | 4/5 |
| bope − ours_two_phase | 5 | -0.0005 ± 0.0003 | -0.05 | 4/5 |
| bope − ours_two_phase_fixedhp | 5 | -0.0019 ± 0.0013 | -0.23 | 3/5 |
| bope − pbo_eubo | 5 | -0.0199 ± 0.0068 | -2.37 | 5/5 |
| bope − separate_sum | 5 | -0.0077 ± 0.0031 | -0.91 | 5/5 |
| bope − sim_design_composite | 5 | -0.0046 ± 0.0018 | -0.54 | 5/5 |
| oracle − ours_joint | 5 | -0.0022 ± 0.0006 | -0.26 | 5/5 |
| oracle − ours_joint_interleaved | 5 | -0.0047 ± 0.0015 | -0.56 | 5/5 |
| oracle − ours_two_phase | 5 | -0.0021 ± 0.0010 | -0.25 | 5/5 |
| oracle − ours_two_phase_fixedhp | 5 | -0.0035 ± 0.0013 | -0.42 | 5/5 |
| oracle − pbo_eubo | 5 | -0.0216 ± 0.0069 | -2.56 | 5/5 |
| oracle − separate_sum | 5 | -0.0093 ± 0.0031 | -1.10 | 5/5 |
| oracle − sim_design_composite | 5 | -0.0062 ± 0.0024 | -0.74 | 5/5 |
| ours_joint − ours_joint_interleaved | 5 | -0.0025 ± 0.0015 | -0.30 | 3/5 |
| ours_joint − ours_two_phase | 5 | +0.0001 ± 0.0014 | +0.01 | 2/5 |
| ours_joint − ours_two_phase_fixedhp | 5 | -0.0014 ± 0.0011 | -0.16 | 3/5 |
| ours_joint − pbo_eubo | 5 | -0.0194 ± 0.0070 | -2.30 | 4/5 |
| ours_joint − separate_sum | 5 | -0.0071 ± 0.0036 | -0.84 | 5/5 |
| ours_joint − sim_design_composite | 5 | -0.0040 ± 0.0029 | -0.48 | 4/5 |
| ours_joint_interleaved − ours_two_phase | 5 | +0.0026 ± 0.0022 | +0.31 | 1/5 |
| ours_joint_interleaved − ours_two_phase_fixedhp | 5 | +0.0012 ± 0.0017 | +0.14 | 1/5 |
| ours_joint_interleaved − pbo_eubo | 5 | -0.0169 ± 0.0079 | -2.00 | 4/5 |
| ours_joint_interleaved − separate_sum | 5 | -0.0046 ± 0.0036 | -0.55 | 3/5 |
| ours_joint_interleaved − sim_design_composite | 5 | -0.0015 ± 0.0032 | -0.18 | 2/5 |
| ours_two_phase − ours_two_phase_fixedhp | 5 | -0.0015 ± 0.0014 | -0.17 | 3/5 |
| ours_two_phase − pbo_eubo | 5 | -0.0195 ± 0.0070 | -2.31 | 5/5 |
| ours_two_phase − separate_sum | 5 | -0.0072 ± 0.0028 | -0.86 | 5/5 |
| ours_two_phase − sim_design_composite | 5 | -0.0041 ± 0.0016 | -0.49 | 5/5 |
| ours_two_phase_fixedhp − pbo_eubo | 5 | -0.0180 ± 0.0072 | -2.14 | 4/5 |
| ours_two_phase_fixedhp − separate_sum | 5 | -0.0058 ± 0.0040 | -0.68 | 3/5 |
| ours_two_phase_fixedhp − sim_design_composite | 5 | -0.0027 ± 0.0027 | -0.31 | 2/5 |
| pbo_eubo − separate_sum | 5 | +0.0123 ± 0.0086 | +1.46 | 2/5 |
| pbo_eubo − sim_design_composite | 5 | +0.0154 ± 0.0079 | +1.82 | 2/5 |
| separate_sum − sim_design_composite | 5 | +0.0031 ± 0.0021 | +0.37 | 1/5 |

**RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 — regret (mean ± SE over seeds), s = 0.00843**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 5 | 0,1,2,3,4 | 0.1405 ± 0.0379 | 0.1010 ± 0.0019 | 0.1015 ± 0.0018 | 12.04 | 0.1000 |
| oracle | 5 | 0,1,2,3,4 | 0.0002 ± 0.0002 | 0.0000 ± 0.0000 | 0.0000 ± 0.0000 | 0.00 | 3.0e-06 |
| ours_joint | 5 | 0,1,2,3,4 | 0.1031 ± 0.0073 | 0.0454 ± 0.0176 | 0.0278 ± 0.0149 | 3.29 | 0.0057 |
| ours_joint_interleaved | 5 | 0,1,2,3,4 | 0.0230 ± 0.0093 | 0.0167 ± 0.0063 | 0.0155 ± 0.0062 | 1.83 | 0.0197 |
| ours_two_phase | 5 | 0,1,2,3,4 | 0.1405 ± 0.0379 | 0.0819 ± 0.0202 | 0.0828 ± 0.0180 | 9.83 | 0.0967 |
| ours_two_phase_fixedhp | 5 | 0,1,2,3,4 | 0.1405 ± 0.0379 | 0.0882 ± 0.0073 | 0.0760 ± 0.0084 | 9.01 | 0.0813 |
| pbo_eubo | 5 | 0,1,2,3,4 | 0.0571 ± 0.0361 | 0.0222 ± 0.0060 | 0.0222 ± 0.0060 | 2.64 | 0.0249 |
| separate_sum | 5 | 0,1,2,3,4 | 0.1405 ± 0.0379 | 0.0497 ± 0.0152 | 0.0310 ± 0.0123 | 3.67 | 0.0301 |
| sim_design_composite | 5 | 0,1,2,3,4 | 0.1120 ± 0.0370 | 0.0640 ± 0.0175 | 0.0609 ± 0.0172 | 7.23 | 0.0628 |

**RE37/chebyshev/held_back/lam=1/native/err=0.2/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − oracle | 5 | +0.1015 ± 0.0018 | +12.04 | 0/5 |
| bope − ours_joint | 5 | +0.0737 ± 0.0146 | +8.75 | 0/5 |
| bope − ours_joint_interleaved | 5 | +0.0860 ± 0.0048 | +10.20 | 0/5 |
| bope − ours_two_phase | 5 | +0.0187 ± 0.0175 | +2.21 | 1/5 |
| bope − ours_two_phase_fixedhp | 5 | +0.0255 ± 0.0089 | +3.02 | 0/5 |
| bope − pbo_eubo | 5 | +0.0793 ± 0.0073 | +9.40 | 0/5 |
| bope − separate_sum | 5 | +0.0705 ± 0.0126 | +8.37 | 0/5 |
| bope − sim_design_composite | 5 | +0.0406 ± 0.0185 | +4.81 | 1/5 |
| oracle − ours_joint | 5 | -0.0277 ± 0.0149 | -3.29 | 5/5 |
| oracle − ours_joint_interleaved | 5 | -0.0155 ± 0.0062 | -1.83 | 5/5 |
| oracle − ours_two_phase | 5 | -0.0828 ± 0.0180 | -9.82 | 5/5 |
| oracle − ours_two_phase_fixedhp | 5 | -0.0760 ± 0.0084 | -9.01 | 5/5 |
| oracle − pbo_eubo | 5 | -0.0222 ± 0.0060 | -2.64 | 5/5 |
| oracle − separate_sum | 5 | -0.0310 ± 0.0123 | -3.67 | 5/5 |
| oracle − sim_design_composite | 5 | -0.0609 ± 0.0172 | -7.22 | 5/5 |
| ours_joint − ours_joint_interleaved | 5 | +0.0123 ± 0.0157 | +1.46 | 2/5 |
| ours_joint − ours_two_phase | 5 | -0.0551 ± 0.0174 | -6.53 | 5/5 |
| ours_joint − ours_two_phase_fixedhp | 5 | -0.0482 ± 0.0153 | -5.72 | 5/5 |
| ours_joint − pbo_eubo | 5 | +0.0055 ± 0.0194 | +0.66 | 3/5 |
| ours_joint − separate_sum | 5 | -0.0032 ± 0.0188 | -0.38 | 2/5 |
| ours_joint − sim_design_composite | 5 | -0.0331 ± 0.0294 | -3.93 | 3/5 |
| ours_joint_interleaved − ours_two_phase | 5 | -0.0674 ± 0.0194 | -7.99 | 4/5 |
| ours_joint_interleaved − ours_two_phase_fixedhp | 5 | -0.0605 ± 0.0114 | -7.18 | 5/5 |
| ours_joint_interleaved − pbo_eubo | 5 | -0.0068 ± 0.0100 | -0.80 | 4/5 |
| ours_joint_interleaved − separate_sum | 5 | -0.0155 ± 0.0130 | -1.84 | 4/5 |
| ours_joint_interleaved − sim_design_composite | 5 | -0.0454 ± 0.0200 | -5.39 | 4/5 |
| ours_two_phase − ours_two_phase_fixedhp | 5 | +0.0068 ± 0.0240 | +0.81 | 1/5 |
| ours_two_phase − pbo_eubo | 5 | +0.0606 ± 0.0200 | +7.19 | 1/5 |
| ours_two_phase − separate_sum | 5 | +0.0519 ± 0.0291 | +6.15 | 1/5 |
| ours_two_phase − sim_design_composite | 5 | +0.0219 ± 0.0332 | +2.60 | 1/5 |
| ours_two_phase_fixedhp − pbo_eubo | 5 | +0.0538 ± 0.0124 | +6.38 | 0/5 |
| ours_two_phase_fixedhp − separate_sum | 5 | +0.0450 ± 0.0063 | +5.34 | 0/5 |
| ours_two_phase_fixedhp − sim_design_composite | 5 | +0.0151 ± 0.0176 | +1.79 | 2/5 |
| pbo_eubo − separate_sum | 5 | -0.0087 ± 0.0154 | -1.04 | 3/5 |
| pbo_eubo − sim_design_composite | 5 | -0.0387 ± 0.0134 | -4.59 | 5/5 |
| separate_sum − sim_design_composite | 5 | -0.0299 ± 0.0169 | -3.55 | 4/5 |

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
