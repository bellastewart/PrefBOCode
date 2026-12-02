# Audit report — /pscratch/sd/i/istewart/prefbo_runs/v2_E4_cost1

Generated 2026-11-30 14:19 by `audit/audit.py` (audit seed 20261130). Logs: 80 runs, 2 task(s). Code dir: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521`. Wall time 45 s.

## Verdict: **FAIL**

| check | status | FAIL | WARN | not checkable |
| --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | FAIL | 176 | 6 | 1 |
| B. Simulated human (calibration, orientation, dependence, query quality) | FAIL | 5 | 2 | 0 |
| C. Information access and budgets | WARN | 0 | 2 | 1 |
| D. Completeness, balance, mixtures | PASS | 0 | 0 | 2 |
| E. Model health | WARN | 0 | 4 | 3 |
| F. Determinism (reruns) | PASS | 0 | 0 | 0 |
| G. Statistics (independent recomputation) | WARN | 0 | 1 | 1 |
| H. Metamorphic tests on the code | NA | 0 | 0 | 1 |

## All FAIL findings

- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: logged c_a differs from the audit's recomputation (0) — logged values: [1.4606212565991588]
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: cached u_opt is NOT attained at the cached x_opt under the audit's U (diff 6.15e-02)
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: logged optimum is beaten: u_opt(log) = -0.271428692 < -0.0218526135 found by audit optimiser (corner) (gap 0.25 = 9.26 s); every regret of this task is too small by that amount
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 0 has U = -0.0443519018 above the cached optimum -0.271428692
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 1 has U = -0.0541319024 above the cached optimum -0.271428692
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 10 has U = -0.056119558 above the cached optimum -0.271428692
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 11 has U = -0.0569678994 above the cached optimum -0.271428692
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 12 has U = -0.0664214034 above the cached optimum -0.271428692
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.361
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.175 (6.5 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.292
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.203 (7.54 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.248
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.188 (6.97 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.301
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.212 (7.87 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.272
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.146 (5.41 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.281
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.224 (8.32 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.318
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.173 (6.42 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.207
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.213 (7.89 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.43
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.235 (8.73 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.209
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.212 (7.88 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.348
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.186 (6.89 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.234
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.218 (8.1 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.336
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.201 (7.46 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.214
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.217 (8.05 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.303
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.199 (7.37 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.265
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.206 (7.64 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.186
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.216 (8.02 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.274
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.17 (6.3 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.115
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.24 (8.91 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.26
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.174 (6.47 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.175
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.19 (7.05 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.292
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.203 (7.54 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.277
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.202 (7.49 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.301
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.153 (5.68 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.219
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.219 (8.13 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.283
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.23 (8.51 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.287
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.225 (8.33 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.207
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.197 (7.3 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.388
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.191 (7.08 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.463
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.214 (7.93 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.348
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.186 (6.89 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.268
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.219 (8.1 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.336
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.187 (6.94 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.328
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.205 (7.59 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.298
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.202 (7.49 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.315
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.18 (6.67 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.129
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.237 (8.79 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.224
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.225 (8.33 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.181
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.232 (8.6 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.26
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.174 (6.47 s)
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: logged c_a differs from the audit's recomputation (0) — logged values: [1.1150251489674992]
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: cached u_opt is NOT attained at the cached x_opt under the audit's U (diff 2.60e-02)
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: logged optimum is beaten: u_opt(log) = -0.224723497 < -0.189986679 found by audit optimiser (lbfgs) (gap 0.0347 = 2.11 s); every regret of this task is too small by that amount
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 0 has U = -0.194203917 above the cached optimum -0.224723497
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 1 has U = -0.196989612 above the cached optimum -0.224723497
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 10 has U = -0.192038837 above the cached optimum -0.224723497
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 11 has U = -0.192718458 above the cached optimum -0.224723497
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 12 has U = -0.1973419 above the cached optimum -0.224723497
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.13
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0954 (5.8 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0918
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0571 (3.47 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.147
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.112 (6.8 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.0873
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0525 (3.19 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.0516
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0217 (1.32 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.056
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.03 (1.82 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.105
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0701 (4.26 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.0776
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0429 (2.61 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.0817
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.047 (2.86 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.114
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0796 (4.84 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.0596
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0249 (1.51 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.0623
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0276 (1.68 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.0907
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0559 (3.4 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.0635
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0288 (1.75 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.0633
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0286 (1.74 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.0534
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0187 (1.13 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0959
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0612 (3.72 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.0954
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0607 (3.69 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.11
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.075 (4.56 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0522
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.02 (1.22 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.0729
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0382 (2.32 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0918
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0571 (3.47 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.0889
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0542 (3.3 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.0387
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0215 (1.31 s)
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
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0166 (1.01 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.0547
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.02 (1.22 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.079
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0443 (2.69 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.0534
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0187 (1.13 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0843
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0495 (3.01 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.0627
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0279 (1.7 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.11
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.075 (4.56 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0695
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0347 (2.11 s)
- **B** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: ours_v2_beta1 [D] n = 1158: labels not calibrated to the stated model (obs 0.513 vs exp 0.435, z = +8.2, p = 2.3e-16); noise scale inconsistent with s: fitted 1/s multiplier 0.09 (LR p = 0.0e+00)
- **B** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: sim_design_composite_v2_beta1 [D] n = 1200: calibration borderline (z = +3.3, Bonferroni p = 0.005); noise scale inconsistent with s: fitted 1/s multiplier 0.09 (LR p = 0.0e+00)
- **B** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: ours_v2_beta1 [D] n = 1156: calibration borderline (z = +3.1, Bonferroni p = 0.013); noise scale inconsistent with s: fitted 1/s multiplier 0.32 (LR p = 8.1e-62)
- **B** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: sim_design_composite_v2_beta1 [D] n = 1200: noise scale inconsistent with s: fitted 1/s multiplier 0.32 (LR p = 3.4e-63)
- **B** all D-comparisons pooled (n = 4714): z = +7.45, p = 8.99e-14

## A. Ground truth (U, regret, optimum, reference levels) — FAIL

- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: logged c_a differs from the audit's recomputation (0)
  - logged values: [1.4606212565991588]
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: cached u_opt is NOT attained at the cached x_opt under the audit's U (diff 6.15e-02)
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: logged optimum is beaten: u_opt(log) = -0.271428692 < -0.0218526135 found by audit optimiser (corner) (gap 0.25 = 9.26 s); every regret of this task is too small by that amount
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 0 has U = -0.0443519018 above the cached optimum -0.271428692
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 1 has U = -0.0541319024 above the cached optimum -0.271428692
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 10 has U = -0.056119558 above the cached optimum -0.271428692
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 11 has U = -0.0569678994 above the cached optimum -0.271428692
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 12 has U = -0.0664214034 above the cached optimum -0.271428692
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.361
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.175 (6.5 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.292
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.203 (7.54 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.248
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.188 (6.97 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.301
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.212 (7.87 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.272
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.146 (5.41 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.281
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.224 (8.32 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.318
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.173 (6.42 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.207
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.213 (7.89 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.43
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.235 (8.73 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.209
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.212 (7.88 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.348
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.186 (6.89 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.234
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.218 (8.1 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.336
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.201 (7.46 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.214
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.217 (8.05 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.303
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.199 (7.37 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.265
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.206 (7.64 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.186
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.216 (8.02 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.274
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.17 (6.3 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.115
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.24 (8.91 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.26
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.174 (6.47 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.175
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.19 (7.05 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.292
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.203 (7.54 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.277
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.202 (7.49 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.301
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.153 (5.68 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.219
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.219 (8.13 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.283
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.23 (8.51 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.287
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.225 (8.33 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.207
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.197 (7.3 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.388
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.191 (7.08 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.463
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.214 (7.93 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.348
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.186 (6.89 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.268
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.219 (8.1 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.336
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.187 (6.94 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.328
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.205 (7.59 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.298
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.202 (7.49 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.315
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.18 (6.67 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.129
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.237 (8.79 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.224
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.225 (8.33 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.181
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.232 (8.6 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.26
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.174 (6.47 s)
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: logged c_a differs from the audit's recomputation (0)
  - logged values: [1.1150251489674992]
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: cached u_opt is NOT attained at the cached x_opt under the audit's U (diff 2.60e-02)
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: logged optimum is beaten: u_opt(log) = -0.224723497 < -0.189986679 found by audit optimiser (lbfgs) (gap 0.0347 = 2.11 s); every regret of this task is too small by that amount
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 0 has U = -0.194203917 above the cached optimum -0.224723497
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 1 has U = -0.196989612 above the cached optimum -0.224723497
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 10 has U = -0.192038837 above the cached optimum -0.224723497
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 11 has U = -0.192718458 above the cached optimum -0.224723497
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by ours_v2_beta1 seed 12 has U = -0.1973419 above the cached optimum -0.224723497
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.13
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0954 (5.8 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0918
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0571 (3.47 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.147
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.112 (6.8 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.0873
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0525 (3.19 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.0516
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0217 (1.32 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.056
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.03 (1.82 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.105
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0701 (4.26 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.0776
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0429 (2.61 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.0817
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.047 (2.86 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.114
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0796 (4.84 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.0596
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0249 (1.51 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.0623
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0276 (1.68 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.0907
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0559 (3.4 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.0635
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0288 (1.75 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.0633
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0286 (1.74 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.0534
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0187 (1.13 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0959
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0612 (3.72 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.0954
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0607 (3.69 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.11
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.075 (4.56 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0522
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.02 (1.22 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.0729
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0382 (2.32 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0918
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0571 (3.47 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.0889
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0542 (3.3 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.0387
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0215 (1.31 s)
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
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0166 (1.01 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.0547
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.02 (1.22 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.079
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0443 (2.69 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.0534
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0187 (1.13 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0843
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0495 (3.01 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.0627
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0279 (1.7 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.11
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.075 (4.56 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0695
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0347 (2.11 s)
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: no BOPE floor — argmax of g∘h has regret 0.00 s under U; this task cannot separate methods that learn a from BOPE
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: boundary optimum — 4/4 coordinates of x* on a bound; best cube corner has regret 0.0 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: 2 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0000, centre 0.2091, BOPE floor 0.0000)
  - ours_v2_beta1 (0.1945, n = 20): best corner, best of 131 random, BOPE floor; sim_design_composite_v2_beta1 (0.1912, n = 20): best corner, best of 134 random, BOPE floor
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: no BOPE floor — argmax of g∘h has regret 0.00 s under U; this task cannot separate methods that learn a from BOPE
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: boundary optimum — 2/4 coordinates of x* on a bound; best cube corner has regret 1.8 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: 2 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0295, centre 0.0985, BOPE floor 0.0000)
  - ours_v2_beta1 (0.0131, n = 20): BOPE floor; sim_design_composite_v2_beta1 (0.0137, n = 20): BOPE floor
- **NA** normalisation ranges (lo, hi), the lift matrix and the cached x_opt are not in the logs; ranges were read from the config file given to the audit
- **INFO** recomputed: U at 960 recommendations (max |diff| 4.6e-01), 960 regrets (max 2.4e-01), 1324 simulation outputs (max 0.0e+00), 0 oracle values (max 0.0e+00)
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
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0.1945 | 131 | 0.0568 | 0/20 | 0/20 | best corner, best of 131 random, BOPE floor |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0.1912 | 134 | 0.0564 | 0/20 | 0/20 | best corner, best of 134 random, BOPE floor |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0.0131 | 134 | 0.0158 | 19/20 | 0/20 | BOPE floor |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0.0137 | 139 | 0.0156 | 18/20 | 0/20 | BOPE floor |

## B. Simulated human (calibration, orientation, dependence, query quality) — FAIL

- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: ours_v2_beta1 [D] n = 1158: labels not calibrated to the stated model (obs 0.513 vs exp 0.435, z = +8.2, p = 2.3e-16); noise scale inconsistent with s: fitted 1/s multiplier 0.09 (LR p = 0.0e+00)
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: sim_design_composite_v2_beta1 [D] n = 1200: calibration borderline (z = +3.3, Bonferroni p = 0.005); noise scale inconsistent with s: fitted 1/s multiplier 0.09 (LR p = 0.0e+00)
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: ours_v2_beta1 [D] n = 1156: calibration borderline (z = +3.1, Bonferroni p = 0.013); noise scale inconsistent with s: fitted 1/s multiplier 0.32 (LR p = 8.1e-62)
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: sim_design_composite_v2_beta1 [D] n = 1200: noise scale inconsistent with s: fitted 1/s multiplier 0.32 (LR p = 3.4e-63)
- **FAIL** all D-comparisons pooled (n = 4714): z = +7.45, p = 8.99e-14
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1 [O] 79 % (median |gap| 8.2 s)
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v2_beta1 [O] 89 % (median |gap| 9.5 s)
- **PASS** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: ours_v2_beta1 [O] n = 42: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -0.15, agreement 0.905 vs expected 0.934, scale multiplier 0.87)
- **PASS** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: ours_v2_beta1 [O] n = 44: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.45, agreement 1.000 vs expected 0.967, scale multiplier 20.00)
- **PASS** all O-comparisons pooled (n = 86): z = +0.14, p = 1

**Simulated human: calibration, orientation, dependence (per task, method, query type)**

| task | method | type | n | observed P(first) | expected | z | agreement with true order (obs / exp) | fitted 1/s multiplier | dependence on a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 1158 | 0.513 | 0.435 | +8.20 (z) | 0.552 / 0.846 | 0.09 (p=0) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 42 | 0.429 | 0.433 | -0.15 (MC) | 0.905 / 0.934 | 0.87 (p=0.77) | weight of a: 10.00 (should be 0; LR p = 1; logL(g) − logL(g + a) = +0.0) |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 0.502 | 0.471 | +3.32 (z) | 0.565 / 0.855 | 0.09 (p=0) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 1156 | 0.523 | 0.489 | +3.07 (z) | 0.657 / 0.764 | 0.32 (p=8.1e-62) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 44 | 0.523 | 0.513 | +0.45 (MC) | 1.000 / 0.967 | 20.00 (p=0.086) | weight of a: 10.00 (should be 0; LR p = 1; logL(g) − logL(g + a) = +0.0) |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 0.514 | 0.503 | +1.05 (z) | 0.669 / 0.770 | 0.32 (p=3.4e-63) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |

**Query quality**

| task | method | type | n | foregone (|gap| > 3 s) | median |gap| / s | near-duplicate | repeated pair | comparison designs on a cube vertex |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 1158 | 43 % | 2.3 | 0.0 % | 1 % | 0 % |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 42 | 79 % | 8.2 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 44 % | 2.5 | 0.0 % | 1 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 1156 | 25 % | 1.1 | 0.0 % | 2 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 44 | 89 % | 9.5 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 28 % | 1.1 | 0.0 % | 3 % | 0 % |

**Binned reliability, all O-comparisons in the directory**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 35 | 0.001 | 0.000 | -0.16 |
| [0.02, 0.10) | 4 | 0.024 | 0.000 | -0.32 |
| [0.10, 0.30) | 2 | 0.226 | 0.500 | +0.94 |
| [0.30, 0.50) | 4 | 0.354 | 0.250 | -0.44 |
| [0.50, 0.70) | 2 | 0.581 | 1.000 | +1.21 |
| [0.70, 0.90) | 6 | 0.786 | 0.667 | -0.72 |
| [0.90, 0.98) | 4 | 0.978 | 1.000 | +0.30 |
| [0.98, 1.00) | 29 | 0.999 | 1.000 | +0.16 |

**Binned reliability, all D-comparisons in the directory**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 773 | 0.003 | 0.269 | +133.51 |
| [0.02, 0.10) | 376 | 0.055 | 0.449 | +33.56 |
| [0.10, 0.30) | 571 | 0.202 | 0.487 | +17.13 |
| [0.30, 0.50) | 747 | 0.412 | 0.466 | +3.02 |
| [0.50, 0.70) | 793 | 0.589 | 0.550 | -2.23 |
| [0.70, 0.90) | 541 | 0.802 | 0.558 | -14.39 |
| [0.90, 0.98) | 362 | 0.944 | 0.641 | -25.27 |
| [0.98, 1.00) | 551 | 0.996 | 0.808 | -74.55 |

## C. Information access and budgets — WARN

- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'ours_v2_beta1': '15.2', 'sim_design_composite_v2_beta1': '13.9'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'ours_v2_beta1': '18.2', 'sim_design_composite_v2_beta1': '18.8'}); a regret comparison at equal human budget is not at equal simulation budget
- **NA** λ-invariance of methods without design comparisons: no such method was run independently at two values of λ in this directory
- **PASS** per-run information access, counts and budgets: 0 violation(s) in 80 runs
- **PASS** initial designs identical across methods (and λ) for the same problem/dimension/seed: 40/40 (problem, seed) cells consistent

**Query counts per task and method (mean [min–max] over seeds)**

| task | method | runs | N_S | N_O | N_D |
| --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 15.2 [11–20] | 2.1 [0–4] | 57.9 [56–60] |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 13.9 [11–18] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 18.2 [14–24] | 2.2 [0–5] | 57.8 [55–60] |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 18.8 [13–40] | 0.0 [0–0] | 60.0 [60–60] |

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
  - ours_v2_beta1: slope_gh = 0.38; sim_design_composite_v2_beta1: slope_gh = 0.34
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: amplitude shrinkage at the final checkpoint for 2 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.44, slope_gh = 0.32; sim_design_composite_v2_beta1: slope_gh = 0.30
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 3/20 seeds and identical recommendations at every checkpoint in 3/20 — the two settings do not differ in effect
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 4/20 seeds and identical recommendations at every checkpoint in 4/20 — the two settings do not differ in effect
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
| ls_a | ours_v2_beta1 | 1920 | 0.077 | 0.609 | 3.624 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_beta1 | 1920 | 0.068 | 0.599 | 3.875 | 0 % | 0 % |
| rho | ours_v2_beta1 | 480 | 0.278 | 1.046 | 30.227 | 0 % | 0 % |
| rho | sim_design_composite_v2_beta1 | 480 | 0.383 | 1.218 | 34.374 | 0 % | 0 % |
| s2 | ours_v2_beta1 | 480 | 1.398 | 9.028 | 250.065 | 0 % | 0 % |
| s2 | sim_design_composite_v2_beta1 | 480 | 1.398 | 9.068 | 682.665 | 0 % | 0 % |

**Logged model diagnostics at the final checkpoint (mean over seeds; computed by pmpbo, not re-derived)**

| task | method | slope Û | slope ĝĥ | slope â | corr â | corr Û | corr ĝĥ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 0.89 | 0.38 | 0.53 | 0.51 | 0.73 | 0.69 |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 1.09 | 0.34 | 0.51 | 0.46 | 0.77 | 0.56 |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 0.44 | 0.32 | 0.56 | 0.77 | 0.85 | 0.80 |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.50 | 0.30 | 0.65 | 0.74 | 0.83 | 0.84 |

**Recommendations: cube corners and frozen recommendations**

| task | method | runs | final rec on exact vertex | final-rec coords exactly 0/1 | x* coords on bound | compared designs on vertex | frozen over 2nd half | never changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0/20 | 2 % | 4/4 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0/20 | 1 % | 4/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0/20 | 18 % | 2/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0/20 | 21 % | 2/4 | 0 % | 0 % | 0 % |

**Methods sharing a prefix of identical comparisons (same seed); expected when they share a code path and schedule**

| task | method 1 | method 2 | seeds | mean identical prefix (comparisons) | fully identical | identical recommendations |
| --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 13.4 | 3 | 3 |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 13.4 | 4 | 4 |

## F. Determinism (reruns) — PASS

- **INFO** determinism: 2/2 randomly chosen logs reproduced bit-identically with a snapshot of /pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521 (content hash bdad7f6e3f9c); candidates: 80 of 80 logs
- **PASS** rerun of RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b60__s3.json: 76 queries and 12 checkpoint regrets bit-identical (threads 1)
- **PASS** rerun of RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b60__s16.json: 73 queries and 12 checkpoint regrets bit-identical (threads 1)

## G. Statistics (independent recomputation) — WARN

- **WARN** 2 different tasks in this directory share λ = 1 (RE33/chebyshev/bump/lam=1/native/err=0.3/b60; RE37/chebyshev/bump/lam=1/native/err=0.3/b60): a summary or figure keyed by (λ, method) would overwrite or pool runs of different tasks — check the project's summary with --diff-summary
- **NA** no project summary given (--diff-summary FILE): the audit's tables were not diffed against the project's
- **INFO** statistics written to reports/v2E/v2_E4_cost1_stats.csv (one row per task × method × checkpoint, and per method pair)
- **PASS** independent statistics computed per task for 2 task(s); nothing is pooled across tasks; paired differences use the seed intersection

**RE33/chebyshev/bump/lam=1/native/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.02696**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.1690 ± 0.0112 | 0.1749 ± 0.0074 | 0.1945 ± 0.0057 | 7.22 | 0.1892 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.1846 ± 0.0142 | 0.1898 ± 0.0071 | 0.1912 ± 0.0044 | 7.09 | 0.1871 |

**RE33/chebyshev/bump/lam=1/native/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0033 ± 0.0062 | +0.12 | 8/20 |

**RE37/chebyshev/bump/lam=1/native/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0220 ± 0.0031 | 0.0148 ± 0.0016 | 0.0131 ± 0.0017 | 0.80 | 0.0094 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0272 ± 0.0032 | 0.0144 ± 0.0016 | 0.0137 ± 0.0022 | 0.83 | 0.0104 |

**RE37/chebyshev/bump/lam=1/native/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0006 ± 0.0031 | -0.04 | 8/20 |

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
