# Audit report — /pscratch/sd/i/istewart/prefbo_runs/v2_E4_cost2

Generated 2026-11-30 14:20 by `audit/audit.py` (audit seed 20261130). Logs: 80 runs, 2 task(s). Code dir: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521`. Wall time 51 s.

## Verdict: **FAIL**

| check | status | FAIL | WARN | not checkable |
| --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | FAIL | 176 | 6 | 1 |
| B. Simulated human (calibration, orientation, dependence, query quality) | FAIL | 5 | 2 | 0 |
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
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 0 has U = -0.0366003256 above the cached optimum -0.271428692
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 1 has U = -0.0761934921 above the cached optimum -0.271428692
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 10 has U = -0.0733282652 above the cached optimum -0.271428692
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 11 has U = -0.0775456562 above the cached optimum -0.271428692
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 12 has U = -0.0535563635 above the cached optimum -0.271428692
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.315
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.165 (6.11 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.269
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.224 (8.32 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.252
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.191 (7.08 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.224
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.222 (8.23 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.439
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.189 (7.02 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.307
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.136 (5.04 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.405
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.19 (7.06 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.381
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.214 (7.94 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.569
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.239
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.21 (7.8 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.249
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.23 (8.53 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.236
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.211 (7.83 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.314
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.215 (7.96 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.202
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.216 (8 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.364
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.224 (8.31 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.305
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.206 (7.64 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.351
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.172 (6.39 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.516
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.266 (9.87 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.171
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.221 (8.19 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.292
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.224 (8.32 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.151
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.19 (7.05 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.21
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.185 (6.87 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.277
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.195 (7.24 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.301
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.188 (6.96 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.219
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.194 (7.19 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.283
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.23 (8.51 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.287
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.225 (8.33 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.207
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.196 (7.28 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.441
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.241 (8.95 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.463
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.214 (7.93 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.348
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.187 (6.92 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.268
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.215 (7.96 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.336
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.15 (5.57 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.328
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.169 (6.26 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.298
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.167 (6.19 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.315
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.146 (5.42 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.21
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.216 (8 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.224
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.216 (8.01 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.181
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.232 (8.6 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.26
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.202 (7.49 s)
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: logged c_a differs from the audit's recomputation (0) — logged values: [1.1150251489674992]
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: cached u_opt is NOT attained at the cached x_opt under the audit's U (diff 2.60e-02)
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: logged optimum is beaten: u_opt(log) = -0.224723497 < -0.189986679 found by audit optimiser (lbfgs) (gap 0.0347 = 2.11 s); every regret of this task is too small by that amount
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 0 has U = -0.196205519 above the cached optimum -0.224723497
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 1 has U = -0.195798007 above the cached optimum -0.224723497
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 10 has U = -0.198980008 above the cached optimum -0.224723497
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 11 has U = -0.19474715 above the cached optimum -0.224723497
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 12 has U = -0.197644633 above the cached optimum -0.224723497
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.082
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0472 (2.87 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.278
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.243 (14.8 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.17
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.135 (8.2 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.151
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.117 (7.1 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.0459
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0296 (1.8 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.0697
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0349 (2.12 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.184
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.149 (9.05 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.0593
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0246 (1.5 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.17
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.135 (8.23 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.0648
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0301 (1.83 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.038
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0251 (1.52 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.133
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0985 (5.99 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.107
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0718 (4.36 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.149
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.115 (6.97 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.2
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.165 (10 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.0757
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.041 (2.49 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0973
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0626 (3.8 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.0703
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0355 (2.16 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.149
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.114 (6.92 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0462
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0124 (0.757 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.0729
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0382 (2.32 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0918
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0571 (3.47 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.0889
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0542 (3.3 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.0376
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0232 (1.41 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.0811
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0464 (2.82 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.0685
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0338 (2.05 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.0801
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0453 (2.76 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.132
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0969 (5.89 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.0908
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.056 (3.41 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.073
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0383 (2.33 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.0658
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.031 (1.89 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.0623
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0276 (1.68 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.0514
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0251 (1.53 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.0547
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.02 (1.22 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.0628
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0281 (1.71 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.0534
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0187 (1.13 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0843
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0495 (3.01 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.0627
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0279 (1.7 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.11
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.075 (4.56 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0599
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0252 (1.53 s)
- **B** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: ours_v2_beta1 [D] n = 1058: noise scale inconsistent with s: fitted 1/s multiplier 0.08 (LR p = 0.0e+00)
- **B** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: sim_design_composite_v2_beta1 [D] n = 1200: labels not calibrated to the stated model (obs 0.496 vs exp 0.463, z = +3.8, p = 1.6e-04); noise scale inconsistent with s: fitted 1/s multiplier 0.11 (LR p = 0.0e+00)
- **B** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: ours_v2_beta1 [D] n = 1042: noise scale inconsistent with s: fitted 1/s multiplier 0.30 (LR p = 6.2e-65)
- **B** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: sim_design_composite_v2_beta1 [D] n = 1200: noise scale inconsistent with s: fitted 1/s multiplier 0.32 (LR p = 1.7e-62)
- **B** all D-comparisons pooled (n = 4500): z = +4.44, p = 8.82e-06

## A. Ground truth (U, regret, optimum, reference levels) — FAIL

- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: logged c_a differs from the audit's recomputation (0)
  - logged values: [1.4606212565991588]
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: cached u_opt is NOT attained at the cached x_opt under the audit's U (diff 6.15e-02)
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: logged optimum is beaten: u_opt(log) = -0.271428692 < -0.0218526135 found by audit optimiser (corner) (gap 0.25 = 9.26 s); every regret of this task is too small by that amount
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 0 has U = -0.0366003256 above the cached optimum -0.271428692
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 1 has U = -0.0761934921 above the cached optimum -0.271428692
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 10 has U = -0.0733282652 above the cached optimum -0.271428692
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 11 has U = -0.0775456562 above the cached optimum -0.271428692
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 12 has U = -0.0535563635 above the cached optimum -0.271428692
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.315
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.165 (6.11 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.269
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.224 (8.32 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.252
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.191 (7.08 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.224
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.222 (8.23 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.439
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.189 (7.02 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.307
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.136 (5.04 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.405
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.19 (7.06 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.381
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.214 (7.94 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.569
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.239
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.21 (7.8 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.249
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.23 (8.53 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.236
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.211 (7.83 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.314
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.215 (7.96 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.202
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.216 (8 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.364
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.224 (8.31 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.305
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.206 (7.64 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.351
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.172 (6.39 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.516
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.266 (9.87 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.171
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.221 (8.19 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.292
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.224 (8.32 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.151
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.19 (7.05 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.21
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.185 (6.87 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.277
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.195 (7.24 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.301
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.188 (6.96 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.219
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.194 (7.19 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.283
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.23 (8.51 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.287
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.225 (8.33 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.207
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.196 (7.28 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.441
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.241 (8.95 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.463
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.214 (7.93 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.348
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.187 (6.92 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.268
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.215 (7.96 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.336
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.15 (5.57 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.328
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.169 (6.26 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.298
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.167 (6.19 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.315
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.146 (5.42 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.21
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.216 (8 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.224
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.216 (8.01 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.181
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.232 (8.6 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.26
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.202 (7.49 s)
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: logged c_a differs from the audit's recomputation (0)
  - logged values: [1.1150251489674992]
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: cached u_opt is NOT attained at the cached x_opt under the audit's U (diff 2.60e-02)
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: logged optimum is beaten: u_opt(log) = -0.224723497 < -0.189986679 found by audit optimiser (lbfgs) (gap 0.0347 = 2.11 s); every regret of this task is too small by that amount
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 0 has U = -0.196205519 above the cached optimum -0.224723497
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 1 has U = -0.195798007 above the cached optimum -0.224723497
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 10 has U = -0.198980008 above the cached optimum -0.224723497
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 11 has U = -0.19474715 above the cached optimum -0.224723497
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 12 has U = -0.197644633 above the cached optimum -0.224723497
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.082
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0472 (2.87 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.278
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.243 (14.8 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.17
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.135 (8.2 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.151
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.117 (7.1 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.0459
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0296 (1.8 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.0697
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0349 (2.12 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.184
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.149 (9.05 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.0593
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0246 (1.5 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.17
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.135 (8.23 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.0648
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0301 (1.83 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.038
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0251 (1.52 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.133
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0985 (5.99 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.107
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0718 (4.36 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.149
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.115 (6.97 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.2
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.165 (10 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.0757
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.041 (2.49 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0973
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0626 (3.8 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.0703
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0355 (2.16 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.149
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.114 (6.92 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0462
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0124 (0.757 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.0729
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0382 (2.32 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0918
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0571 (3.47 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.0889
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0542 (3.3 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.0376
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0232 (1.41 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.0811
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0464 (2.82 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.0685
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0338 (2.05 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.0801
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0453 (2.76 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.132
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0969 (5.89 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.0908
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.056 (3.41 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.073
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0383 (2.33 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.0658
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.031 (1.89 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.0623
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0276 (1.68 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.0514
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0251 (1.53 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.0547
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.02 (1.22 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.0628
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0281 (1.71 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.0534
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0187 (1.13 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0843
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0495 (3.01 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.0627
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0279 (1.7 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.11
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.075 (4.56 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0599
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0252 (1.53 s)
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: no BOPE floor — argmax of g∘h has regret 0.00 s under U; this task cannot separate methods that learn a from BOPE
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: boundary optimum — 4/4 coordinates of x* on a bound; best cube corner has regret 0.0 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: 2 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0000, centre 0.2091, BOPE floor 0.0000)
  - ours_v2_beta1 (0.1968, n = 20): best corner, best of 123 random, BOPE floor; sim_design_composite_v2_beta1 (0.1858, n = 20): best corner, best of 137 random, BOPE floor
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: no BOPE floor — argmax of g∘h has regret 0.00 s under U; this task cannot separate methods that learn a from BOPE
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: boundary optimum — 2/4 coordinates of x* on a bound; best cube corner has regret 1.8 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: 2 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0295, centre 0.0985, BOPE floor 0.0000)
  - ours_v2_beta1 (0.0177, n = 20): best of 124 random, BOPE floor; sim_design_composite_v2_beta1 (0.0117, n = 20): BOPE floor
- **NA** normalisation ranges (lo, hi), the lift matrix and the cached x_opt are not in the logs; ranges were read from the config file given to the audit
- **INFO** recomputed: U at 960 recommendations (max |diff| 5.7e-01), 960 regrets (max 3.2e-01), 1519 simulation outputs (max 0.0e+00), 0 oracle values (max 0.0e+00)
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
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0.1968 | 123 | 0.0577 | 0/20 | 0/20 | best corner, best of 123 random, BOPE floor |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0.1858 | 137 | 0.0561 | 0/20 | 0/20 | best corner, best of 137 random, BOPE floor |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0.0177 | 124 | 0.0163 | 17/20 | 0/20 | best of 124 random, BOPE floor |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0.0117 | 142 | 0.0154 | 20/20 | 0/20 | BOPE floor |

## B. Simulated human (calibration, orientation, dependence, query quality) — FAIL

- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: ours_v2_beta1 [D] n = 1058: noise scale inconsistent with s: fitted 1/s multiplier 0.08 (LR p = 0.0e+00)
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: sim_design_composite_v2_beta1 [D] n = 1200: labels not calibrated to the stated model (obs 0.496 vs exp 0.463, z = +3.8, p = 1.6e-04); noise scale inconsistent with s: fitted 1/s multiplier 0.11 (LR p = 0.0e+00)
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: ours_v2_beta1 [D] n = 1042: noise scale inconsistent with s: fitted 1/s multiplier 0.30 (LR p = 6.2e-65)
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: sim_design_composite_v2_beta1 [D] n = 1200: noise scale inconsistent with s: fitted 1/s multiplier 0.32 (LR p = 1.7e-62)
- **FAIL** all D-comparisons pooled (n = 4500): z = +4.44, p = 8.82e-06
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1 [O] 70 % (median |gap| 6.7 s)
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1 [O] 73 % (median |gap| 7.6 s)
- **PASS** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: ours_v2_beta1 [O] n = 142: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.06, agreement 0.944 vs expected 0.945, scale multiplier 1.38)
- **PASS** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: ours_v2_beta1 [O] n = 158: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -0.63, agreement 0.924 vs expected 0.937, scale multiplier 1.04)
- **PASS** all O-comparisons pooled (n = 300): z = -0.42, p = 0.68

**Simulated human: calibration, orientation, dependence (per task, method, query type)**

| task | method | type | n | observed P(first) | expected | z | agreement with true order (obs / exp) | fitted 1/s multiplier | dependence on a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 1058 | 0.508 | 0.483 | +2.56 (z) | 0.573 / 0.858 | 0.08 (p=0) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 142 | 0.261 | 0.260 | +0.06 (MC) | 0.944 / 0.945 | 1.38 (p=0.19) | weight of a: 10.00 (should be 0; LR p = 1; logL(g) − logL(g + a) = +0.0) |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 0.496 | 0.463 | +3.77 (z) | 0.568 / 0.866 | 0.11 (p=0) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 1042 | 0.526 | 0.501 | +2.06 (z) | 0.648 / 0.768 | 0.30 (p=6.2e-65) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 158 | 0.563 | 0.574 | -0.63 (MC) | 0.924 / 0.937 | 1.04 (p=0.87) | weight of a: 10.00 (should be 0; LR p = 1; logL(g) − logL(g + a) = +0.0) |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 0.500 | 0.490 | +0.93 (z) | 0.670 / 0.761 | 0.32 (p=1.7e-62) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |

**Query quality**

| task | method | type | n | foregone (|gap| > 3 s) | median |gap| / s | near-duplicate | repeated pair | comparison designs on a cube vertex |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 1058 | 42 % | 2.4 | 0.0 % | 1 % | 0 % |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 142 | 70 % | 6.7 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 46 % | 2.7 | 0.0 % | 2 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 1042 | 25 % | 1.2 | 0.0 % | 2 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 158 | 73 % | 7.6 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 28 % | 1.1 | 0.0 % | 4 % | 0 % |

**Binned reliability, all O-comparisons in the directory**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 116 | 0.002 | 0.000 | -0.44 |
| [0.02, 0.10) | 23 | 0.057 | 0.000 | -1.19 |
| [0.10, 0.30) | 25 | 0.165 | 0.160 | -0.07 |
| [0.30, 0.50) | 10 | 0.397 | 0.600 | +1.32 |
| [0.50, 0.70) | 10 | 0.593 | 0.300 | -1.90 |
| [0.70, 0.90) | 14 | 0.802 | 0.857 | +0.52 |
| [0.90, 0.98) | 23 | 0.952 | 0.957 | +0.10 |
| [0.98, 1.00) | 79 | 0.998 | 1.000 | +0.36 |

**Binned reliability, all D-comparisons in the directory**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 690 | 0.003 | 0.254 | +111.74 |
| [0.02, 0.10) | 382 | 0.053 | 0.469 | +36.29 |
| [0.10, 0.30) | 563 | 0.197 | 0.440 | +14.71 |
| [0.30, 0.50) | 679 | 0.414 | 0.459 | +2.41 |
| [0.50, 0.70) | 719 | 0.586 | 0.544 | -2.33 |
| [0.70, 0.90) | 539 | 0.805 | 0.553 | -14.94 |
| [0.90, 0.98) | 361 | 0.944 | 0.679 | -22.04 |
| [0.98, 1.00) | 567 | 0.996 | 0.762 | -93.69 |

## C. Information access and budgets — WARN

- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'ours_v2_beta1': '17.6', 'sim_design_composite_v2_beta1': '16.9'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'ours_v2_beta1': '19.8', 'sim_design_composite_v2_beta1': '21.7'}); a regret comparison at equal human budget is not at equal simulation budget
- **NA** λ-invariance of methods without design comparisons: no such method was run independently at two values of λ in this directory
- **PASS** per-run information access, counts and budgets: 0 violation(s) in 80 runs
- **PASS** initial designs identical across methods (and λ) for the same problem/dimension/seed: 40/40 (problem, seed) cells consistent

**Query counts per task and method (mean [min–max] over seeds)**

| task | method | runs | N_S | N_O | N_D |
| --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 17.6 [13–23] | 7.1 [4–12] | 52.9 [48–56] |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 16.9 [12–40] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 19.8 [15–24] | 7.9 [5–11] | 52.1 [49–55] |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 21.7 [15–40] | 0.0 [0–0] | 60.0 [60–60] |

## D. Completeness, balance, mixtures — PASS

- **NA** no task list given (--tasks): cells or whole methods/problems that never produced a log cannot be detected, only imbalance among what is present
- **NA** code version (commit/hash of pmpbo) is not in the logs: mixed code versions can only be inferred from schema/engine/config differences. Log files were written over 1 min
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
  - ours_v2_beta1: slope_gh = 0.45; sim_design_composite_v2_beta1: slope_gh = 0.32, slope_a = 0.48
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: amplitude shrinkage at the final checkpoint for 2 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.38, slope_gh = 0.36, slope_a = 0.39; sim_design_composite_v2_beta1: slope_gh = 0.38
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
| ls_a | ours_v2_beta1 | 1920 | 0.063 | 0.524 | 3.480 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_beta1 | 1920 | 0.119 | 0.605 | 3.914 | 0 % | 0 % |
| rho | ours_v2_beta1 | 480 | 0.313 | 1.158 | 10.909 | 0 % | 0 % |
| rho | sim_design_composite_v2_beta1 | 480 | 0.321 | 1.285 | 20.642 | 0 % | 0 % |
| s2 | ours_v2_beta1 | 480 | 2.590 | 9.751 | 196.466 | 0 % | 0 % |
| s2 | sim_design_composite_v2_beta1 | 480 | 1.506 | 9.010 | 780.953 | 0 % | 0 % |

**Logged model diagnostics at the final checkpoint (mean over seeds; computed by pmpbo, not re-derived)**

| task | method | slope Û | slope ĝĥ | slope â | corr â | corr Û | corr ĝĥ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 0.87 | 0.45 | 0.63 | 0.64 | 0.78 | 0.83 |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.95 | 0.32 | 0.48 | 0.43 | 0.74 | 0.63 |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 0.38 | 0.36 | 0.39 | 0.64 | 0.81 | 0.88 |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.51 | 0.38 | 0.61 | 0.78 | 0.85 | 0.85 |

**Recommendations: cube corners and frozen recommendations**

| task | method | runs | final rec on exact vertex | final-rec coords exactly 0/1 | x* coords on bound | compared designs on vertex | frozen over 2nd half | never changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0/20 | 1 % | 4/4 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0/20 | 1 % | 4/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0/20 | 19 % | 2/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0/20 | 22 % | 2/4 | 0 % | 0 % | 0 % |

## F. Determinism (reruns) — PASS

- **INFO** determinism: 2/2 randomly chosen logs reproduced bit-identically with a snapshot of /pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521 (content hash bdad7f6e3f9c); candidates: 80 of 80 logs
- **PASS** rerun of RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s1.json: 75 queries and 12 checkpoint regrets bit-identical (threads 1)
- **PASS** rerun of RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s15.json: 76 queries and 12 checkpoint regrets bit-identical (threads 1)

## G. Statistics (independent recomputation) — WARN

- **WARN** 2 different tasks in this directory share λ = 1 (RE33/chebyshev/bump/lam=1/native/err=0.3/b60; RE37/chebyshev/bump/lam=1/native/err=0.3/b60): a summary or figure keyed by (λ, method) would overwrite or pool runs of different tasks — check the project's summary with --diff-summary
- **NA** no project summary given (--diff-summary FILE): the audit's tables were not diffed against the project's
- **INFO** statistics written to reports/v2E/v2_E4_cost2_stats.csv (one row per task × method × checkpoint, and per method pair)
- **PASS** independent statistics computed per task for 2 task(s); nothing is pooled across tasks; paired differences use the seed intersection

**RE33/chebyshev/bump/lam=1/native/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.02696**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.1840 ± 0.0162 | 0.2003 ± 0.0088 | 0.1968 ± 0.0061 | 7.30 | 0.1901 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.2154 ± 0.0168 | 0.1784 ± 0.0071 | 0.1858 ± 0.0052 | 6.89 | 0.1872 |

**RE33/chebyshev/bump/lam=1/native/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0110 ± 0.0072 | +0.41 | 8/20 |

**RE37/chebyshev/bump/lam=1/native/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0288 ± 0.0031 | 0.0256 ± 0.0044 | 0.0177 ± 0.0028 | 1.08 | 0.0112 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0255 ± 0.0032 | 0.0124 ± 0.0011 | 0.0117 ± 0.0013 | 0.71 | 0.0092 |

**RE37/chebyshev/bump/lam=1/native/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0060 ± 0.0034 | +0.37 | 7/20 |

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
