# Audit report — /pscratch/sd/i/istewart/prefbo_runs/v2_E4_cost4

Generated 2026-11-30 14:21 by `audit/audit.py` (audit seed 20261130). Logs: 80 runs, 2 task(s). Code dir: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521`. Wall time 52 s.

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
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 0 has U = -0.0320806679 above the cached optimum -0.271428692
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 1 has U = -0.0614482764 above the cached optimum -0.271428692
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 10 has U = -0.0461813276 above the cached optimum -0.271428692
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 11 has U = -0.0548002162 above the cached optimum -0.271428692
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 12 has U = -0.0530424776 above the cached optimum -0.271428692
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.415
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.166 (6.14 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.545
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.295 (10.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.435
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.208 (7.72 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.293
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.203 (7.54 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.347
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.177 (6.57 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.383
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.171 (6.35 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.37
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.193 (7.17 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.376
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.181 (6.73 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.35
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.192 (7.12 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.413
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.194 (7.2 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.243
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.225 (8.35 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.359
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.161 (5.97 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.383
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.133 (4.94 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.405
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.218 (8.07 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.334
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.199 (7.39 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.365
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.209 (7.76 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.391
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.223 (8.26 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.343
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.208 (7.7 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.188
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.188 (6.97 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.281
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.196 (7.27 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.151
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.199 (7.37 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.21
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.185 (6.87 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.277
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.175 (6.48 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.301
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.183 (6.79 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.219
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.213 (7.92 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.283
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.216 (8.01 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.287
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.225 (8.33 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.207
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.232 (8.59 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.441
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.241 (8.95 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.463
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.214 (7.93 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.348
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.17 (6.31 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.268
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.195 (7.24 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.336
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.215 (7.96 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.328
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.195 (7.23 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.211
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.204 (7.58 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.315
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.198 (7.33 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.21
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.191 (7.08 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.224
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.216 (8.01 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.181
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.232 (8.6 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.261
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.102 (3.77 s)
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: logged c_a differs from the audit's recomputation (0) — logged values: [1.1150251489674992]
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: cached u_opt is NOT attained at the cached x_opt under the audit's U (diff 2.60e-02)
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: logged optimum is beaten: u_opt(log) = -0.224723497 < -0.189986679 found by audit optimiser (lbfgs) (gap 0.0347 = 2.11 s); every regret of this task is too small by that amount
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 0 has U = -0.197417261 above the cached optimum -0.224723497
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 1 has U = -0.196864399 above the cached optimum -0.224723497
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 10 has U = -0.19293865 above the cached optimum -0.224723497
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 11 has U = -0.191782069 above the cached optimum -0.224723497
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 12 has U = -0.198329695 above the cached optimum -0.224723497
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.109
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0744 (4.52 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.278
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.243 (14.8 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.17
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.135 (8.2 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.168
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.133 (8.09 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.0588
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0241 (1.46 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.179
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.144 (8.78 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.193
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.158 (9.62 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.145
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.11 (6.69 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.162
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.128 (7.76 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.0648
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0301 (1.83 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.073
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0382 (2.33 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.162
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.127 (7.72 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.107
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0719 (4.37 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.193
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.158 (9.62 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.2
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.165 (10 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.048
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0132 (0.805 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.181
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.147 (8.91 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.0776
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0429 (2.61 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.143
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.108 (6.59 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0631
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0284 (1.72 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.0729
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0382 (2.32 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0918
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0571 (3.47 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.0958
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.061 (3.71 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.0793
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0445 (2.71 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.0811
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0464 (2.82 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.0635
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0288 (1.75 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.0801
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0453 (2.76 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.132
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0969 (5.89 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.0715
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0368 (2.23 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.0476
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0188 (1.14 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.0658
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.031 (1.89 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.0542
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0195 (1.18 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.042
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0245 (1.49 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.0608
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0261 (1.59 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.0628
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0281 (1.71 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.0477
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0129 (0.786 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0843
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0495 (3.01 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.0627
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0279 (1.7 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.11
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.075 (4.56 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0789
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0441 (2.68 s)
- **B** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: ours_v2_beta1 [D] n = 918: calibration borderline (z = +3.0, Bonferroni p = 0.016); noise scale inconsistent with s: fitted 1/s multiplier 0.08 (LR p = 0.0e+00)
- **B** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: sim_design_composite_v2_beta1 [D] n = 1200: noise scale inconsistent with s: fitted 1/s multiplier 0.09 (LR p = 0.0e+00)
- **B** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: ours_v2_beta1 [D] n = 884: noise scale inconsistent with s: fitted 1/s multiplier 0.38 (LR p = 8.0e-32)
- **B** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: sim_design_composite_v2_beta1 [D] n = 1200: noise scale inconsistent with s: fitted 1/s multiplier 0.33 (LR p = 6.7e-59)
- **B** all D-comparisons pooled (n = 4202): z = +4.45, p = 8.51e-06

## A. Ground truth (U, regret, optimum, reference levels) — FAIL

- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: logged c_a differs from the audit's recomputation (0)
  - logged values: [1.4606212565991588]
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: cached u_opt is NOT attained at the cached x_opt under the audit's U (diff 6.15e-02)
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: logged optimum is beaten: u_opt(log) = -0.271428692 < -0.0218526135 found by audit optimiser (corner) (gap 0.25 = 9.26 s); every regret of this task is too small by that amount
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 0 has U = -0.0320806679 above the cached optimum -0.271428692
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 1 has U = -0.0614482764 above the cached optimum -0.271428692
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 10 has U = -0.0461813276 above the cached optimum -0.271428692
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 11 has U = -0.0548002162 above the cached optimum -0.271428692
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 12 has U = -0.0530424776 above the cached optimum -0.271428692
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.415
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.166 (6.14 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.545
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.295 (10.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.435
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.208 (7.72 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.293
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.203 (7.54 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.347
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.177 (6.57 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.383
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.171 (6.35 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.37
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.193 (7.17 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.376
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.181 (6.73 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.35
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.192 (7.12 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.413
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.194 (7.2 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.243
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.225 (8.35 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.359
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.161 (5.97 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.383
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.133 (4.94 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.405
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.218 (8.07 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.334
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.199 (7.39 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.365
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.209 (7.76 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.391
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.223 (8.26 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.343
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.208 (7.7 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.188
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.188 (6.97 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.281
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.196 (7.27 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.151
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.199 (7.37 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.21
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.185 (6.87 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.277
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.175 (6.48 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.301
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.183 (6.79 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.219
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.213 (7.92 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.283
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.216 (8.01 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.287
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.225 (8.33 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.207
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.232 (8.59 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.441
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.241 (8.95 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.463
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.214 (7.93 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.348
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.17 (6.31 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.268
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.195 (7.24 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.336
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.215 (7.96 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.328
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.195 (7.23 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.211
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.204 (7.58 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.315
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.198 (7.33 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.21
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.191 (7.08 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.224
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.216 (8.01 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.181
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.232 (8.6 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.261
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.102 (3.77 s)
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: logged c_a differs from the audit's recomputation (0)
  - logged values: [1.1150251489674992]
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: cached u_opt is NOT attained at the cached x_opt under the audit's U (diff 2.60e-02)
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: logged optimum is beaten: u_opt(log) = -0.224723497 < -0.189986679 found by audit optimiser (lbfgs) (gap 0.0347 = 2.11 s); every regret of this task is too small by that amount
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 0 has U = -0.197417261 above the cached optimum -0.224723497
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 1 has U = -0.196864399 above the cached optimum -0.224723497
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 10 has U = -0.19293865 above the cached optimum -0.224723497
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 11 has U = -0.191782069 above the cached optimum -0.224723497
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 12 has U = -0.198329695 above the cached optimum -0.224723497
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.109
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0744 (4.52 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.278
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.243 (14.8 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.17
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.135 (8.2 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.168
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.133 (8.09 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.0588
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0241 (1.46 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.179
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.144 (8.78 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.193
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.158 (9.62 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.145
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.11 (6.69 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.162
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.128 (7.76 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.0648
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0301 (1.83 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.073
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0382 (2.33 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.162
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.127 (7.72 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.107
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0719 (4.37 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.193
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.158 (9.62 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.2
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.165 (10 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.048
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0132 (0.805 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.181
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.147 (8.91 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.0776
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0429 (2.61 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.143
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.108 (6.59 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0631
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0284 (1.72 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.0729
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0382 (2.32 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0918
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0571 (3.47 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.0958
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.061 (3.71 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.0793
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0445 (2.71 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.0811
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0464 (2.82 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.0635
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0288 (1.75 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.0801
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0453 (2.76 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.132
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0969 (5.89 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.0715
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0368 (2.23 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.0476
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0188 (1.14 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.0658
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.031 (1.89 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.0542
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0195 (1.18 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.042
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0245 (1.49 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.0608
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0261 (1.59 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.0628
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0281 (1.71 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.0477
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0129 (0.786 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0843
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0495 (3.01 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.0627
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0279 (1.7 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.11
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.075 (4.56 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0789
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0441 (2.68 s)
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: no BOPE floor — argmax of g∘h has regret 0.00 s under U; this task cannot separate methods that learn a from BOPE
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: boundary optimum — 4/4 coordinates of x* on a bound; best cube corner has regret 0.0 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: 2 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0000, centre 0.2091, BOPE floor 0.0000)
  - ours_v2_beta1 (0.1865, n = 20): best corner, best of 112 random, BOPE floor; sim_design_composite_v2_beta1 (0.1945, n = 20): best corner, best of 139 random, BOPE floor
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: no BOPE floor — argmax of g∘h has regret 0.00 s under U; this task cannot separate methods that learn a from BOPE
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: boundary optimum — 2/4 coordinates of x* on a bound; best cube corner has regret 1.8 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: 2 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0295, centre 0.0985, BOPE floor 0.0000)
  - ours_v2_beta1 (0.0112, n = 20): BOPE floor; sim_design_composite_v2_beta1 (0.0145, n = 20): BOPE floor
- **NA** normalisation ranges (lo, hi), the lift matrix and the cached x_opt are not in the logs; ranges were read from the config file given to the audit
- **INFO** recomputed: U at 960 recommendations (max |diff| 5.4e-01), 960 regrets (max 3.0e-01), 1680 simulation outputs (max 0.0e+00), 0 oracle values (max 0.0e+00)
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
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0.1865 | 112 | 0.0592 | 0/20 | 0/20 | best corner, best of 112 random, BOPE floor |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0.1945 | 139 | 0.0559 | 0/20 | 0/20 | best corner, best of 139 random, BOPE floor |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0.0112 | 111 | 0.0171 | 20/20 | 0/20 | BOPE floor |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0.0145 | 143 | 0.0154 | 18/20 | 0/20 | BOPE floor |

## B. Simulated human (calibration, orientation, dependence, query quality) — FAIL

- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: ours_v2_beta1 [D] n = 918: calibration borderline (z = +3.0, Bonferroni p = 0.016); noise scale inconsistent with s: fitted 1/s multiplier 0.08 (LR p = 0.0e+00)
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: sim_design_composite_v2_beta1 [D] n = 1200: noise scale inconsistent with s: fitted 1/s multiplier 0.09 (LR p = 0.0e+00)
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: ours_v2_beta1 [D] n = 884: noise scale inconsistent with s: fitted 1/s multiplier 0.38 (LR p = 8.0e-32)
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: sim_design_composite_v2_beta1 [D] n = 1200: noise scale inconsistent with s: fitted 1/s multiplier 0.33 (LR p = 6.7e-59)
- **FAIL** all D-comparisons pooled (n = 4202): z = +4.45, p = 8.51e-06
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1 [O] 79 % (median |gap| 7.5 s)
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1 [O] 75 % (median |gap| 7.8 s)
- **PASS** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: ours_v2_beta1 [O] n = 282: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.30, agreement 0.968 vs expected 0.960, scale multiplier 1.38)
- **PASS** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: ours_v2_beta1 [O] n = 316: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -0.84, agreement 0.946 vs expected 0.928, scale multiplier 1.09)
- **PASS** all O-comparisons pooled (n = 598): z = -0.49, p = 0.676

**Simulated human: calibration, orientation, dependence (per task, method, query type)**

| task | method | type | n | observed P(first) | expected | z | agreement with true order (obs / exp) | fitted 1/s multiplier | dependence on a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 918 | 0.516 | 0.486 | +3.00 (z) | 0.541 / 0.862 | 0.08 (p=0) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 282 | 0.411 | 0.408 | +0.30 (MC) | 0.968 / 0.960 | 1.38 (p=0.11) | weight of a: 10.00 (should be 0; LR p = 1; logL(g) − logL(g + a) = +0.0) |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 0.498 | 0.476 | +2.58 (z) | 0.570 / 0.866 | 0.09 (p=0) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 884 | 0.531 | 0.497 | +2.46 (z) | 0.656 / 0.746 | 0.38 (p=8e-32) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 316 | 0.592 | 0.602 | -0.84 (MC) | 0.946 / 0.928 | 1.09 (p=0.63) | weight of a: 10.00 (should be 0; LR p = 1; logL(g) − logL(g + a) = +0.0) |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 0.514 | 0.500 | +1.25 (z) | 0.664 / 0.763 | 0.33 (p=6.7e-59) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |

**Query quality**

| task | method | type | n | foregone (|gap| > 3 s) | median |gap| / s | near-duplicate | repeated pair | comparison designs on a cube vertex |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 918 | 45 % | 2.6 | 0.0 % | 0 % | 0 % |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 282 | 79 % | 7.5 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 46 % | 2.6 | 0.0 % | 2 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 884 | 20 % | 1.0 | 0.0 % | 1 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 316 | 75 % | 7.8 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 26 % | 1.1 | 0.0 % | 4 % | 0 % |

**Binned reliability, all O-comparisons in the directory**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 208 | 0.001 | 0.000 | -0.55 |
| [0.02, 0.10) | 29 | 0.050 | 0.034 | -0.38 |
| [0.10, 0.30) | 31 | 0.177 | 0.097 | -1.18 |
| [0.30, 0.50) | 27 | 0.407 | 0.333 | -0.78 |
| [0.50, 0.70) | 24 | 0.603 | 0.708 | +1.06 |
| [0.70, 0.90) | 24 | 0.836 | 0.792 | -0.60 |
| [0.90, 0.98) | 42 | 0.951 | 0.976 | +0.76 |
| [0.98, 1.00) | 213 | 0.999 | 1.000 | +0.55 |

**Binned reliability, all D-comparisons in the directory**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 643 | 0.003 | 0.294 | +125.34 |
| [0.02, 0.10) | 305 | 0.055 | 0.423 | +28.32 |
| [0.10, 0.30) | 531 | 0.197 | 0.437 | +14.09 |
| [0.30, 0.50) | 689 | 0.415 | 0.485 | +3.73 |
| [0.50, 0.70) | 631 | 0.584 | 0.542 | -2.16 |
| [0.70, 0.90) | 530 | 0.803 | 0.564 | -14.01 |
| [0.90, 0.98) | 341 | 0.946 | 0.642 | -24.89 |
| [0.98, 1.00) | 532 | 0.997 | 0.778 | -91.45 |

## C. Information access and budgets — WARN

- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'ours_v2_beta1': '19.9', 'sim_design_composite_v2_beta1': '18.8'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'ours_v2_beta1': '22.1', 'sim_design_composite_v2_beta1': '23.1'}); a regret comparison at equal human budget is not at equal simulation budget
- **NA** λ-invariance of methods without design comparisons: no such method was run independently at two values of λ in this directory
- **PASS** per-run information access, counts and budgets: 0 violation(s) in 80 runs
- **PASS** initial designs identical across methods (and λ) for the same problem/dimension/seed: 40/40 (problem, seed) cells consistent

**Query counts per task and method (mean [min–max] over seeds)**

| task | method | runs | N_S | N_O | N_D |
| --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 19.9 [14–28] | 14.1 [6–21] | 45.9 [39–54] |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 18.8 [13–24] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 22.1 [18–29] | 15.8 [11–25] | 44.2 [35–49] |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 23.1 [15–40] | 0.0 [0–0] | 60.0 [60–60] |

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
  - ours_v2_beta1: slope_gh = 0.49; sim_design_composite_v2_beta1: slope_gh = 0.33, slope_a = 0.50
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: amplitude shrinkage at the final checkpoint for 2 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.40, slope_gh = 0.48, slope_a = 0.35; sim_design_composite_v2_beta1: slope_gh = 0.40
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
| ls_a | ours_v2_beta1 | 1920 | 0.092 | 0.480 | 3.769 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_beta1 | 1920 | 0.078 | 0.599 | 3.914 | 0 % | 0 % |
| rho | ours_v2_beta1 | 480 | 0.326 | 1.022 | 6.796 | 0 % | 0 % |
| rho | sim_design_composite_v2_beta1 | 480 | 0.337 | 1.244 | 19.566 | 0 % | 0 % |
| s2 | ours_v2_beta1 | 480 | 2.590 | 11.190 | 345.955 | 0 % | 0 % |
| s2 | sim_design_composite_v2_beta1 | 480 | 1.506 | 9.446 | 1000.000 | 0 % | 1 % |

**Logged model diagnostics at the final checkpoint (mean over seeds; computed by pmpbo, not re-derived)**

| task | method | slope Û | slope ĝĥ | slope â | corr â | corr Û | corr ĝĥ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 0.71 | 0.49 | 0.57 | 0.68 | 0.76 | 0.92 |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.90 | 0.33 | 0.50 | 0.49 | 0.74 | 0.63 |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 0.40 | 0.48 | 0.35 | 0.61 | 0.83 | 0.92 |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.52 | 0.40 | 0.59 | 0.74 | 0.84 | 0.80 |

**Recommendations: cube corners and frozen recommendations**

| task | method | runs | final rec on exact vertex | final-rec coords exactly 0/1 | x* coords on bound | compared designs on vertex | frozen over 2nd half | never changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0/20 | 1 % | 4/4 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0/20 | 2 % | 4/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0/20 | 22 % | 2/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0/20 | 20 % | 2/4 | 0 % | 0 % | 0 % |

## F. Determinism (reruns) — PASS

- **INFO** determinism: 2/2 randomly chosen logs reproduced bit-identically with a snapshot of /pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521 (content hash bdad7f6e3f9c); candidates: 80 of 80 logs
- **PASS** rerun of RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s5.json: 79 queries and 12 checkpoint regrets bit-identical (threads 1)
- **PASS** rerun of RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s0.json: 81 queries and 12 checkpoint regrets bit-identical (threads 1)

## G. Statistics (independent recomputation) — WARN

- **WARN** 2 different tasks in this directory share λ = 1 (RE33/chebyshev/bump/lam=1/native/err=0.3/b60; RE37/chebyshev/bump/lam=1/native/err=0.3/b60): a summary or figure keyed by (λ, method) would overwrite or pool runs of different tasks — check the project's summary with --diff-summary
- **NA** no project summary given (--diff-summary FILE): the audit's tables were not diffed against the project's
- **INFO** statistics written to reports/v2E/v2_E4_cost4_stats.csv (one row per task × method × checkpoint, and per method pair)
- **PASS** independent statistics computed per task for 2 task(s); nothing is pooled across tasks; paired differences use the seed intersection

**RE33/chebyshev/bump/lam=1/native/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.02696**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.1173 ± 0.0141 | 0.1665 ± 0.0092 | 0.1865 ± 0.0065 | 6.92 | 0.1845 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.2147 ± 0.0163 | 0.1843 ± 0.0065 | 0.1945 ± 0.0055 | 7.21 | 0.1973 |

**RE33/chebyshev/bump/lam=1/native/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0080 ± 0.0099 | -0.30 | 10/20 |

**RE37/chebyshev/bump/lam=1/native/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0138 ± 0.0018 | 0.0150 ± 0.0023 | 0.0112 ± 0.0012 | 0.68 | 0.0093 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0248 ± 0.0030 | 0.0146 ± 0.0019 | 0.0145 ± 0.0023 | 0.88 | 0.0098 |

**RE37/chebyshev/bump/lam=1/native/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0033 ± 0.0026 | -0.20 | 11/20 |

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
