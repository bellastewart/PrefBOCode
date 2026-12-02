# Audit report — /pscratch/sd/i/istewart/prefbo_runs/v2_E4_cost8

Generated 2026-11-30 14:22 by `audit/audit.py` (audit seed 20261130). Logs: 80 runs, 2 task(s). Code dir: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521`. Wall time 46 s.

## Verdict: **FAIL**

| check | status | FAIL | WARN | not checkable |
| --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | FAIL | 176 | 6 | 1 |
| B. Simulated human (calibration, orientation, dependence, query quality) | FAIL | 4 | 2 | 0 |
| C. Information access and budgets | WARN | 0 | 2 | 1 |
| D. Completeness, balance, mixtures | PASS | 0 | 0 | 2 |
| E. Model health | WARN | 0 | 2 | 3 |
| F. Determinism (reruns) | PASS | 0 | 0 | 0 |
| G. Statistics (independent recomputation) | WARN | 0 | 1 | 1 |
| H. Metamorphic tests on the code | NA | 0 | 0 | 1 |

## All FAIL findings

- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: logged c_a differs from the audit's recomputation (0) — logged values: [1.4606212565991588]
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: cached u_opt is NOT attained at the cached x_opt under the audit's U (diff 6.15e-02)
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: logged optimum is beaten: u_opt(log) = -0.271428692 < -0.0218526135 found by audit optimiser (corner) (gap 0.25 = 9.26 s); every regret of this task is too small by that amount
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 0 has U = -0.0438913166 above the cached optimum -0.271428692
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 1 has U = -0.067929729 above the cached optimum -0.271428692
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 10 has U = -0.0490827787 above the cached optimum -0.271428692
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 11 has U = -0.0491905455 above the cached optimum -0.271428692
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 12 has U = -0.0382738956 above the cached optimum -0.271428692
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.332
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.189 (7 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.527
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.278 (10.3 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.339
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.21 (7.78 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.35
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.199 (7.38 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.52
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.27 (10 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.52
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.27 (10 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.401
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.182 (6.73 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.4
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.185 (6.87 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.431
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.181 (6.72 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.488
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.239 (8.85 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.476
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.226 (8.39 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.359
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.225 (8.33 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.383
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.158 (5.86 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.432
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.21 (7.79 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.352
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.199 (7.36 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.224
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.212 (7.88 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.391
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.141 (5.23 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.352
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.192 (7.12 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.545
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.295 (11 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.351
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.18 (6.66 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.151
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.202 (7.5 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.195
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.201 (7.46 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.277
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.204 (7.58 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.301
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.197 (7.32 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.348
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.22 (8.15 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.394
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.195 (7.23 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.296
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.18 (6.69 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.207
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.208 (7.7 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.441
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.241 (8.95 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.463
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.236 (8.76 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.348
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.191 (7.07 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.268
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.206 (7.64 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.336
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.181 (6.7 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.343
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.196 (7.27 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.233
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.191 (7.08 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.315
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.121 (4.5 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.21
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.21 (7.79 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.224
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.216 (8.01 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.181
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.232 (8.6 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.26
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.167 (6.21 s)
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: logged c_a differs from the audit's recomputation (0) — logged values: [1.1150251489674992]
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: cached u_opt is NOT attained at the cached x_opt under the audit's U (diff 2.60e-02)
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: logged optimum is beaten: u_opt(log) = -0.224723497 < -0.189986679 found by audit optimiser (lbfgs) (gap 0.0347 = 2.11 s); every regret of this task is too small by that amount
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 0 has U = -0.191649239 above the cached optimum -0.224723497
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 1 has U = -0.190403181 above the cached optimum -0.224723497
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 10 has U = -0.193825077 above the cached optimum -0.224723497
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 11 has U = -0.191689244 above the cached optimum -0.224723497
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 12 has U = -0.194493744 above the cached optimum -0.224723497
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.0912
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0564 (3.43 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.278
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.243 (14.8 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.144
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.109 (6.61 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.151
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.117 (7.1 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.0817
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.047 (2.86 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.179
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.144 (8.78 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.197
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.163 (9.88 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.103
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0687 (4.18 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.162
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.128 (7.76 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.127
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.092 (5.6 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.073
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0382 (2.33 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.0658
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0311 (1.89 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.104
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0688 (4.18 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.193
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.158 (9.62 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.2
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.165 (10 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.0846
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0498 (3.03 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.181
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.147 (8.91 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.0588
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0242 (1.47 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.168
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.133 (8.1 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.113
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0785 (4.77 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.0729
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0382 (2.32 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0918
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0571 (3.47 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.0958
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.061 (3.71 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.0681
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0334 (2.03 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.0811
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0464 (2.82 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.0635
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0288 (1.75 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.0801
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0453 (2.76 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.132
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0969 (5.89 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.0762
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0415 (2.52 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.0476
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0181 (1.1 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.0658
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.031 (1.89 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.0559
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0211 (1.29 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.0692
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0345 (2.1 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.0568
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0221 (1.34 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.0641
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0293 (1.78 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.0596
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0276 (1.68 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0843
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0495 (3.01 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.0627
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0279 (1.7 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.11
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.075 (4.56 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0616
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0268 (1.63 s)
- **B** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: ours_v2_beta1 [D] n = 799: noise scale inconsistent with s: fitted 1/s multiplier 0.07 (LR p = 0.0e+00)
- **B** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: sim_design_composite_v2_beta1 [D] n = 1200: noise scale inconsistent with s: fitted 1/s multiplier 0.10 (LR p = 0.0e+00)
- **B** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: ours_v2_beta1 [D] n = 679: noise scale inconsistent with s: fitted 1/s multiplier 0.34 (LR p = 1.9e-38)
- **B** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: sim_design_composite_v2_beta1 [D] n = 1200: noise scale inconsistent with s: fitted 1/s multiplier 0.32 (LR p = 8.7e-64)

## A. Ground truth (U, regret, optimum, reference levels) — FAIL

- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: logged c_a differs from the audit's recomputation (0)
  - logged values: [1.4606212565991588]
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: cached u_opt is NOT attained at the cached x_opt under the audit's U (diff 6.15e-02)
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: logged optimum is beaten: u_opt(log) = -0.271428692 < -0.0218526135 found by audit optimiser (corner) (gap 0.25 = 9.26 s); every regret of this task is too small by that amount
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 0 has U = -0.0438913166 above the cached optimum -0.271428692
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 1 has U = -0.067929729 above the cached optimum -0.271428692
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 10 has U = -0.0490827787 above the cached optimum -0.271428692
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 11 has U = -0.0491905455 above the cached optimum -0.271428692
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 12 has U = -0.0382738956 above the cached optimum -0.271428692
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.332
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.189 (7 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.527
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.278 (10.3 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.339
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.21 (7.78 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.35
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.199 (7.38 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.52
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.27 (10 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.52
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.27 (10 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.401
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.182 (6.73 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.4
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.185 (6.87 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.431
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.181 (6.72 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.488
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.239 (8.85 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.476
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.226 (8.39 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.359
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.225 (8.33 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.383
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.158 (5.86 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.432
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.21 (7.79 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.352
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.199 (7.36 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.224
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.212 (7.88 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.391
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.141 (5.23 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.352
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.192 (7.12 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.545
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.295 (11 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.351
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.18 (6.66 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.151
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.202 (7.5 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.195
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.201 (7.46 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.277
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.204 (7.58 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.301
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.197 (7.32 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.348
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.22 (8.15 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.394
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.195 (7.23 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.296
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.18 (6.69 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.207
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.208 (7.7 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.441
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.241 (8.95 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.463
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.236 (8.76 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.348
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.191 (7.07 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.268
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.206 (7.64 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.336
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.181 (6.7 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.343
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.196 (7.27 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.233
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.191 (7.08 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.315
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.121 (4.5 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.21
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.21 (7.79 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.224
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.216 (8.01 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.181
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.232 (8.6 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.26
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.167 (6.21 s)
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: logged c_a differs from the audit's recomputation (0)
  - logged values: [1.1150251489674992]
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: cached u_opt is NOT attained at the cached x_opt under the audit's U (diff 2.60e-02)
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: logged optimum is beaten: u_opt(log) = -0.224723497 < -0.189986679 found by audit optimiser (lbfgs) (gap 0.0347 = 2.11 s); every regret of this task is too small by that amount
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 0 has U = -0.191649239 above the cached optimum -0.224723497
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 1 has U = -0.190403181 above the cached optimum -0.224723497
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 10 has U = -0.193825077 above the cached optimum -0.224723497
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 11 has U = -0.191689244 above the cached optimum -0.224723497
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 12 has U = -0.194493744 above the cached optimum -0.224723497
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.0912
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0564 (3.43 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.278
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.243 (14.8 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.144
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.109 (6.61 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.151
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.117 (7.1 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.0817
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.047 (2.86 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.179
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.144 (8.78 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.197
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.163 (9.88 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.103
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0687 (4.18 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.162
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.128 (7.76 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.127
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.092 (5.6 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.073
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0382 (2.33 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.0658
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0311 (1.89 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.104
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0688 (4.18 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.193
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.158 (9.62 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.2
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.165 (10 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.0846
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0498 (3.03 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.181
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.147 (8.91 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.0588
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0242 (1.47 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.168
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.133 (8.1 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.113
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0785 (4.77 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.0729
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0382 (2.32 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0918
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0571 (3.47 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.0958
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.061 (3.71 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.0681
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0334 (2.03 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.0811
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0464 (2.82 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.0635
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0288 (1.75 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.0801
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0453 (2.76 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.132
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0969 (5.89 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.0762
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0415 (2.52 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.0476
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0181 (1.1 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.0658
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.031 (1.89 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.0559
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0211 (1.29 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.0692
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0345 (2.1 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.0568
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0221 (1.34 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.0641
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0293 (1.78 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.0596
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0276 (1.68 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0843
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0495 (3.01 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.0627
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0279 (1.7 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.11
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.075 (4.56 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0616
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0268 (1.63 s)
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: no BOPE floor — argmax of g∘h has regret 0.00 s under U; this task cannot separate methods that learn a from BOPE
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: boundary optimum — 4/4 coordinates of x* on a bound; best cube corner has regret 0.0 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: 2 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0000, centre 0.2091, BOPE floor 0.0000)
  - ours_v2_beta1 (0.1864, n = 20): best corner, best of 99 random, BOPE floor; sim_design_composite_v2_beta1 (0.1924, n = 20): best corner, best of 142 random, BOPE floor
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: no BOPE floor — argmax of g∘h has regret 0.00 s under U; this task cannot separate methods that learn a from BOPE
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: boundary optimum — 2/4 coordinates of x* on a bound; best cube corner has regret 1.8 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: 2 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0295, centre 0.0985, BOPE floor 0.0000)
  - ours_v2_beta1 (0.0129, n = 20): BOPE floor; sim_design_composite_v2_beta1 (0.0109, n = 20): BOPE floor
- **NA** normalisation ranges (lo, hi), the lift matrix and the cached x_opt are not in the logs; ranges were read from the config file given to the audit
- **INFO** recomputed: U at 960 recommendations (max |diff| 5.4e-01), 960 regrets (max 3.0e-01), 1768 simulation outputs (max 0.0e+00), 0 oracle values (max 0.0e+00)
- **PASS** RE33: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00)
- **PASS** RE37: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00)
- **PASS** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: logged noise_scale_s equals the audit's recomputation (0.02696442769)
- **PASS** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: logged std_g equals the audit's recomputation (0.1003787061)
- **PASS** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: logged std_g equals the audit's recomputation (0.07662820271)

**Reference levels per task (regret in U units and in noise scales s; all from the audit's own optimum)**

| task | s | sd(U)/s | BT error, random pairs | x* coords on bound | BOPE floor | best corner | centre |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | 0.02696 | 3.7 | 10.1 % | 4/4 | 0.0000 (0.0 s) | 0.0000 (0.0 s) | 0.2091 (8 s) |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | 0.01644 | 4.7 | 8.1 % | 2/4 | 0.0000 (0.0 s) | 0.0295 (1.8 s) | 0.0985 (6 s) |

**Methods against the reference levels (design count N = N_S + 2 N_D; 'seeds below' = seeds whose final regret is below the level)**

| task | method | seeds | mean final regret | N | E[best of N random] | seeds below best corner | seeds below BOPE floor | levels NOT beaten in mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0.1864 | 99 | 0.0611 | 0/20 | 0/20 | best corner, best of 99 random, BOPE floor |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0.1924 | 142 | 0.0556 | 0/20 | 0/20 | best corner, best of 142 random, BOPE floor |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0.0129 | 90 | 0.0187 | 19/20 | 0/20 | BOPE floor |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0.0109 | 146 | 0.0153 | 20/20 | 0/20 | BOPE floor |

## B. Simulated human (calibration, orientation, dependence, query quality) — FAIL

- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: ours_v2_beta1 [D] n = 799: noise scale inconsistent with s: fitted 1/s multiplier 0.07 (LR p = 0.0e+00)
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: sim_design_composite_v2_beta1 [D] n = 1200: noise scale inconsistent with s: fitted 1/s multiplier 0.10 (LR p = 0.0e+00)
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: ours_v2_beta1 [D] n = 679: noise scale inconsistent with s: fitted 1/s multiplier 0.34 (LR p = 1.9e-38)
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: sim_design_composite_v2_beta1 [D] n = 1200: noise scale inconsistent with s: fitted 1/s multiplier 0.32 (LR p = 8.7e-64)
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: for 2 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1 [D] 55 % (median |gap| 3.4 s); ours_v2_beta1 [O] 85 % (median |gap| 8.6 s)
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1 [O] 76 % (median |gap| 8.1 s)
- **PASS** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: ours_v2_beta1 [O] n = 401: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.89, agreement 0.960 vs expected 0.971, scale multiplier 0.90)
- **PASS** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: ours_v2_beta1 [O] n = 521: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -0.88, agreement 0.935 vs expected 0.938, scale multiplier 0.95)
- **PASS** all O-comparisons pooled (n = 922): z = -0.27, p = 0.787
- **PASS** all D-comparisons pooled (n = 3878): z = +1.70, p = 0.0887

**Simulated human: calibration, orientation, dependence (per task, method, query type)**

| task | method | type | n | observed P(first) | expected | z | agreement with true order (obs / exp) | fitted 1/s multiplier | dependence on a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 799 | 0.502 | 0.492 | +1.02 (z) | 0.561 / 0.894 | 0.07 (p=0) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 401 | 0.444 | 0.437 | +0.89 (MC) | 0.960 / 0.971 | 0.90 (p=0.48) | weight of a: 10.00 (should be 0; LR p = 1; logL(g) − logL(g + a) = +0.0) |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 0.490 | 0.472 | +2.02 (z) | 0.578 / 0.864 | 0.10 (p=0) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 679 | 0.480 | 0.506 | -1.85 (z) | 0.660 / 0.792 | 0.34 (p=1.9e-38) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 521 | 0.568 | 0.576 | -0.88 (MC) | 0.935 / 0.938 | 0.95 (p=0.72) | weight of a: 10.00 (should be 0; LR p = 1; logL(g) − logL(g + a) = +0.0) |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 0.518 | 0.498 | +1.82 (z) | 0.665 / 0.768 | 0.32 (p=8.7e-64) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |

**Query quality**

| task | method | type | n | foregone (|gap| > 3 s) | median |gap| / s | near-duplicate | repeated pair | comparison designs on a cube vertex |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 799 | 55 % | 3.4 | 0.0 % | 0 % | 0 % |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 401 | 85 % | 8.6 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 46 % | 2.7 | 0.0 % | 2 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 679 | 28 % | 1.4 | 0.0 % | 0 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 521 | 76 % | 8.1 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 27 % | 1.1 | 0.0 % | 5 % | 0 % |

**Binned reliability, all O-comparisons in the directory**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 342 | 0.002 | 0.003 | +0.65 |
| [0.02, 0.10) | 37 | 0.052 | 0.054 | +0.07 |
| [0.10, 0.30) | 33 | 0.174 | 0.212 | +0.59 |
| [0.30, 0.50) | 34 | 0.405 | 0.412 | +0.08 |
| [0.50, 0.70) | 28 | 0.596 | 0.607 | +0.12 |
| [0.70, 0.90) | 39 | 0.804 | 0.692 | -1.78 |
| [0.90, 0.98) | 55 | 0.944 | 0.945 | +0.04 |
| [0.98, 1.00) | 354 | 0.999 | 1.000 | +0.65 |

**Binned reliability, all D-comparisons in the directory**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 660 | 0.003 | 0.274 | +118.89 |
| [0.02, 0.10) | 328 | 0.054 | 0.405 | +28.15 |
| [0.10, 0.30) | 422 | 0.196 | 0.434 | +12.43 |
| [0.30, 0.50) | 552 | 0.405 | 0.469 | +3.09 |
| [0.50, 0.70) | 558 | 0.590 | 0.547 | -2.08 |
| [0.70, 0.90) | 472 | 0.804 | 0.566 | -13.21 |
| [0.90, 0.98) | 317 | 0.944 | 0.587 | -27.75 |
| [0.98, 1.00) | 569 | 0.997 | 0.743 | -103.08 |

## C. Information access and budgets — WARN

- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'ours_v2_beta1': '18.9', 'sim_design_composite_v2_beta1': '21.6'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'ours_v2_beta1': '22.3', 'sim_design_composite_v2_beta1': '25.5'}); a regret comparison at equal human budget is not at equal simulation budget
- **NA** λ-invariance of methods without design comparisons: no such method was run independently at two values of λ in this directory
- **PASS** per-run information access, counts and budgets: 0 violation(s) in 80 runs
- **PASS** initial designs identical across methods (and λ) for the same problem/dimension/seed: 40/40 (problem, seed) cells consistent

**Query counts per task and method (mean [min–max] over seeds)**

| task | method | runs | N_S | N_O | N_D |
| --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 18.9 [14–26] | 20.1 [8–33] | 40.0 [27–52] |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 21.6 [14–36] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 22.3 [16–28] | 26.1 [19–38] | 34.0 [22–41] |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 25.5 [17–40] | 0.0 [0–0] | 60.0 [60–60] |

## D. Completeness, balance, mixtures — PASS

- **NA** no task list given (--tasks): cells or whole methods/problems that never produced a log cannot be detected, only imbalance among what is present
- **NA** code version (commit/hash of pmpbo) is not in the logs: mixed code versions can only be inferred from schema/engine/config differences. Log files were written over 0 min
- **PASS** 80/80 logs have the full checkpoint sequence
- **PASS** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: 2 methods, identical seed set (20 seeds) for all
- **PASS** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: 2 methods, identical seed set (20 seeds) for all
- **PASS** library versions: 1 distinct set(s)
- **PASS** one thread count (1) for all runs

**Seeds present per task and method**

| task | method | n | seeds | missing vs union |
| --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |

## E. Model health — WARN

- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: amplitude shrinkage at the final checkpoint for 2 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_gh = 0.44; sim_design_composite_v2_beta1: slope_gh = 0.40, slope_a = 0.47
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: amplitude shrinkage at the final checkpoint for 2 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.36, slope_gh = 0.44, slope_a = 0.31; sim_design_composite_v2_beta1: slope_U = 0.47, slope_gh = 0.25
- **NA** hyperparameter bounds/priors are not logged: pile-up at the directory-wide extreme is used as a proxy for 'at bound'
- **NA** identical-queries-across-λ: only one λ per method in this directory
- **NA** fields absent from the logs that would make model-health checks direct: `hyperparameters` (kernel hyperparameters after every fit, with their bounds/priors); `fit_log` (per-fit convergence flag, iterations, gradient norm); `env` (OMP/MKL thread env, hostname, device)
- **INFO** identical-trajectory test across methods done for every method pair with common seeds
- **PASS** non-finite values: 0 log(s) affected

**Fit status (as logged)**

| method | runs | non-converged fits / run | per human comparison | fit exceptions | other events |
| --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 40 | 0.0 | 0.00 | 0 | – |
| sim_design_composite_v2_beta1 | 40 | 0.0 | 0.00 | 0 | – |

**Logged hyperparameters (checkpoint diagnostics); pile-up = share within 1 % of the directory-wide min / max**

| hyperparameter | method | n values | min | median | max | at min | at max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ls_a | ours_v2_beta1 | 1920 | 0.047 | 0.426 | 2.828 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_beta1 | 1920 | 0.074 | 0.624 | 3.914 | 0 % | 0 % |
| rho | ours_v2_beta1 | 480 | 0.319 | 0.993 | 5.952 | 0 % | 0 % |
| rho | sim_design_composite_v2_beta1 | 480 | 0.352 | 1.239 | 20.348 | 0 % | 1 % |
| s2 | ours_v2_beta1 | 480 | 2.590 | 12.162 | 41.782 | 0 % | 0 % |
| s2 | sim_design_composite_v2_beta1 | 480 | 1.861 | 9.466 | 301.522 | 0 % | 0 % |

**Logged model diagnostics at the final checkpoint (mean over seeds; computed by pmpbo, not re-derived)**

| task | method | slope Û | slope ĝĥ | slope â | corr â | corr Û | corr ĝĥ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 0.68 | 0.44 | 0.55 | 0.67 | 0.76 | 0.91 |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.99 | 0.40 | 0.47 | 0.44 | 0.76 | 0.62 |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 0.36 | 0.44 | 0.31 | 0.68 | 0.87 | 0.95 |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.47 | 0.25 | 0.63 | 0.79 | 0.85 | 0.83 |

**Recommendations: cube corners and frozen recommendations**

| task | method | runs | final rec on exact vertex | final-rec coords exactly 0/1 | x* coords on bound | compared designs on vertex | frozen over 2nd half | never changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0/20 | 1 % | 4/4 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0/20 | 1 % | 4/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0/20 | 19 % | 2/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0/20 | 21 % | 2/4 | 0 % | 0 % | 0 % |

## F. Determinism (reruns) — PASS

- **INFO** determinism: 2/2 randomly chosen logs reproduced bit-identically with a snapshot of /pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521 (content hash bdad7f6e3f9c); candidates: 80 of 80 logs
- **PASS** rerun of RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s18.json: 96 queries and 12 checkpoint regrets bit-identical (threads 1)
- **PASS** rerun of RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s2.json: 78 queries and 12 checkpoint regrets bit-identical (threads 1)

## G. Statistics (independent recomputation) — WARN

- **WARN** 2 different tasks in this directory share λ = 1 (RE33/chebyshev/bump/lam=1/native/err=0.3/b60; RE37/chebyshev/bump/lam=1/native/err=0.3/b60): a summary or figure keyed by (λ, method) would overwrite or pool runs of different tasks — check the project's summary with --diff-summary
- **NA** no project summary given (--diff-summary FILE): the audit's tables were not diffed against the project's
- **INFO** statistics written to reports/v2E/v2_E4_cost8_stats.csv (one row per task × method × checkpoint, and per method pair)
- **PASS** independent statistics computed per task for 2 task(s); nothing is pooled across tasks; paired differences use the seed intersection

**RE33/chebyshev/bump/lam=1/native/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.02696**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.1139 ± 0.0147 | 0.1676 ± 0.0083 | 0.1864 ± 0.0047 | 6.91 | 0.1920 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.2008 ± 0.0138 | 0.1931 ± 0.0056 | 0.1924 ± 0.0048 | 7.13 | 0.1910 |

**RE33/chebyshev/bump/lam=1/native/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0060 ± 0.0051 | -0.22 | 11/20 |

**RE37/chebyshev/bump/lam=1/native/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0151 ± 0.0022 | 0.0183 ± 0.0024 | 0.0129 ± 0.0016 | 0.78 | 0.0111 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0271 ± 0.0029 | 0.0148 ± 0.0017 | 0.0109 ± 0.0010 | 0.66 | 0.0095 |

**RE37/chebyshev/bump/lam=1/native/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0020 ± 0.0020 | +0.12 | 6/20 |

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
