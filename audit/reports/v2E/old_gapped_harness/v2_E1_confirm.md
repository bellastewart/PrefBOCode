# Audit report — /pscratch/sd/i/istewart/prefbo_runs/v2_E1_confirm

Generated 2026-11-30 14:05 by `audit/audit.py` (audit seed 20261130). Logs: 480 runs, 4 task(s). Code dir: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521`. Wall time 789 s.

## Verdict: **FAIL**

| check | status | FAIL | WARN | not checkable |
| --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | FAIL | 539 | 10 | 1 |
| B. Simulated human (calibration, orientation, dependence, query quality) | FAIL | 9 | 8 | 0 |
| C. Information access and budgets | WARN | 0 | 4 | 0 |
| D. Completeness, balance, mixtures | WARN | 0 | 1 | 2 |
| E. Model health | WARN | 0 | 10 | 2 |
| F. Determinism (reruns) | PASS | 0 | 0 | 0 |
| G. Statistics (independent recomputation) | WARN | 0 | 2 | 1 |
| H. Metamorphic tests on the code | NA | 0 | 0 | 1 |

## All FAIL findings

- **A** RE33/chebyshev/bump/lam=0/native/err=0.3/b60: logged c_a differs from the audit's recomputation (0) — logged values: [1.4606212565991588]
- **A** RE37/chebyshev/bump/lam=0/native/err=0.3/b60: logged c_a differs from the audit's recomputation (0) — logged values: [1.1150251489674992]
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: logged c_a differs from the audit's recomputation (0) — logged values: [1.4606212565991588]
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: cached u_opt is NOT attained at the cached x_opt under the audit's U (diff 6.15e-02)
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: logged optimum is beaten: u_opt(log) = -0.271428692 < -0.0218526135 found by audit optimiser (corner) (gap 0.25 = 9.26 s); every regret of this task is too small by that amount
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by bope seed 0 has U = -0.0218526135 above the cached optimum -0.271428692
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by bope seed 1 has U = -0.0218526135 above the cached optimum -0.271428692
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by bope seed 10 has U = -0.0218526135 above the cached optimum -0.271428692
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by bope seed 11 has U = -0.0218526135 above the cached optimum -0.271428692
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by bope seed 12 has U = -0.0218526135 above the cached optimum -0.271428692
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.605
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.355 (13.2 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.0616
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.214 (7.95 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s0.json: oracle's logged U values differ from the audit's U by up to 0.616
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0702
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.188 (6.98 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s1.json: oracle's logged U values differ from the audit's U by up to 0.547
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.0598
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.198 (7.35 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s10.json: oracle's logged U values differ from the audit's U by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.0687
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.188 (6.98 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s11.json: oracle's logged U values differ from the audit's U by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.116
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.192 (7.1 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s12.json: oracle's logged U values differ from the audit's U by up to 0.716
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.0851
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.191 (7.07 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s13.json: oracle's logged U values differ from the audit's U by up to 0.632
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.0741
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.189 (6.99 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s14.json: oracle's logged U values differ from the audit's U by up to 0.716
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.0793
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.195 (7.23 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s15.json: oracle's logged U values differ from the audit's U by up to 0.538
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.0696
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.191 (7.09 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s16.json: oracle's logged U values differ from the audit's U by up to 0.582
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.058
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.197 (7.3 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s17.json: oracle's logged U values differ from the audit's U by up to 0.716
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.0772
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.185 (6.84 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s18.json: oracle's logged U values differ from the audit's U by up to 0.549
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.069
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.197 (7.31 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s19.json: oracle's logged U values differ from the audit's U by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.0622
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.204 (7.57 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s2.json: oracle's logged U values differ from the audit's U by up to 0.539
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.0646
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.193 (7.15 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s3.json: oracle's logged U values differ from the audit's U by up to 0.716
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.0722
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.191 (7.09 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s4.json: oracle's logged U values differ from the audit's U by up to 0.53
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.0609
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.235 (8.71 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s5.json: oracle's logged U values differ from the audit's U by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.115
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.187 (6.94 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s6.json: oracle's logged U values differ from the audit's U by up to 0.581
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.0613
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.196 (7.26 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s7.json: oracle's logged U values differ from the audit's U by up to 0.716
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.109
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.193 (7.17 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s8.json: oracle's logged U values differ from the audit's U by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0819
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.187 (6.93 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s9.json: oracle's logged U values differ from the audit's U by up to 0.57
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
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.191
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.205 (7.6 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.153
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.203 (7.54 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.392
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.142 (5.28 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.169
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.205 (7.6 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.203
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.234 (8.67 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.127
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.2 (7.43 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.196
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.13 (4.82 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.18
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.161 (5.96 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.258
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.168 (6.24 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.337
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0874 (3.24 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.397
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.151 (5.61 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.233
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.119 (4.43 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.409
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.159 (5.91 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.245
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.184 (6.81 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.185
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.191 (7.09 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.155
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.214 (7.94 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.251
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.181 (6.71 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.347
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.191 (7.09 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.232
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.149 (5.53 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.106
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.204 (7.57 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.266
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.218 (8.09 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.265
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.159 (5.91 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.232
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.204 (7.57 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.279
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.202 (7.5 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.33
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.159 (5.91 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.247
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.206 (7.64 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.273
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.21 (7.78 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.146
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.214 (7.95 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.315
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.147 (5.46 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.347
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.22 (8.16 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.273
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.198 (7.35 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.354
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.217 (8.05 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.25
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.218 (8.07 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.277
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.176 (6.52 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.34
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.149 (5.52 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.167
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.202 (7.48 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.257
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.211 (7.82 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.35
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.197 (7.32 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.233
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.169 (6.26 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.196
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.219 (8.12 s)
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
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: the oracle does not beat [best corner, best of 70 random] (mean final regret 0.1888)
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: logged c_a differs from the audit's recomputation (0) — logged values: [1.1150251489674992]
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: cached u_opt is NOT attained at the cached x_opt under the audit's U (diff 2.60e-02)
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: logged optimum is beaten: u_opt(log) = -0.224723497 < -0.189986679 found by audit optimiser (lbfgs) (gap 0.0347 = 2.11 s); every regret of this task is too small by that amount
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by bope seed 0 has U = -0.190153061 above the cached optimum -0.224723497
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by bope seed 1 has U = -0.190672634 above the cached optimum -0.224723497
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by bope seed 10 has U = -0.190105352 above the cached optimum -0.224723497
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by bope seed 11 has U = -0.189994899 above the cached optimum -0.224723497
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by bope seed 12 has U = -0.190072083 above the cached optimum -0.224723497
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.257
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.223 (13.5 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.179
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.144 (8.79 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.198
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.164 (9.94 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.189
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.154 (9.39 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.2
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.166 (10.1 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.188
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.153 (9.31 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.196
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.162 (9.83 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.198
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.163 (9.9 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.179
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.144 (8.77 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.181
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.146 (8.9 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.17
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.135 (8.2 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.18
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.145 (8.84 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.189
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.154 (9.35 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.19
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.155 (9.43 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.192
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.157 (9.55 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.194
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.159 (9.68 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.187
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.152 (9.27 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.187
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.153 (9.28 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.187
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.153 (9.27 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.187
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.152 (9.27 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.0262
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0326 (1.98 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s0.json: oracle's logged U values differ from the audit's U by up to 0.435
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0353
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.00867 (0.527 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s1.json: oracle's logged U values differ from the audit's U by up to 0.435
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.0264
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0224 (1.36 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s10.json: oracle's logged U values differ from the audit's U by up to 0.435
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.0265
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0187 (1.14 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s11.json: oracle's logged U values differ from the audit's U by up to 0.323
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.0269
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0151 (0.92 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s12.json: oracle's logged U values differ from the audit's U by up to 0.435
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.0267
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0276 (1.68 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s13.json: oracle's logged U values differ from the audit's U by up to 0.435
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.0284
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.00872 (0.53 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s14.json: oracle's logged U values differ from the audit's U by up to 0.546
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.0271
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0314 (1.91 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s15.json: oracle's logged U values differ from the audit's U by up to 0.4
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.0523
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0175 (1.07 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s16.json: oracle's logged U values differ from the audit's U by up to 0.435
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.0308
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.00879 (0.535 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s17.json: oracle's logged U values differ from the audit's U by up to 0.479
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.0271
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0231 (1.41 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s18.json: oracle's logged U values differ from the audit's U by up to 0.435
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.0262
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0205 (1.25 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s19.json: oracle's logged U values differ from the audit's U by up to 0.546
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.0345
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.00873 (0.531 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s2.json: oracle's logged U values differ from the audit's U by up to 0.435
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.0264
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0312 (1.9 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s3.json: oracle's logged U values differ from the audit's U by up to 0.546
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.0508
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0161 (0.978 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s4.json: oracle's logged U values differ from the audit's U by up to 0.435
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.0272
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0195 (1.19 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s5.json: oracle's logged U values differ from the audit's U by up to 0.435
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0543
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0195 (1.19 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s6.json: oracle's logged U values differ from the audit's U by up to 0.435
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.0266
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0219 (1.33 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s7.json: oracle's logged U values differ from the audit's U by up to 0.435
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.028
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0304 (1.85 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s8.json: oracle's logged U values differ from the audit's U by up to 0.435
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0374
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0097 (0.59 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s9.json: oracle's logged U values differ from the audit's U by up to 0.323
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
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.0389
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.00706 (0.43 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0646
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0299 (1.82 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.0962
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0615 (3.74 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.0544
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0197 (1.2 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.142
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.107 (6.5 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.16
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.125 (7.61 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.0798
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0451 (2.74 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.117
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.082 (4.99 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.0653
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0305 (1.86 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.123
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0885 (5.38 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.065
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0303 (1.84 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.0427
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0129 (0.784 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.0759
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0411 (2.5 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.108
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0733 (4.46 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.0758
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0411 (2.5 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.0562
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0215 (1.31 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0844
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0497 (3.02 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.101
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0662 (4.03 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.0691
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0344 (2.09 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0796
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0449 (2.73 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.055
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0203 (1.23 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0645
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0298 (1.81 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.113
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0781 (4.75 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.0778
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0431 (2.62 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.0703
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0356 (2.16 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.0764
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0417 (2.54 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.0724
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0377 (2.29 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.1
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0656 (3.99 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.0702
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0355 (2.16 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.0665
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0317 (1.93 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.0687
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0339 (2.06 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.103
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0681 (4.14 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.115
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0805 (4.89 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.0599
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0252 (1.53 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.0508
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0161 (0.979 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.112
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0777 (4.72 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0705
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0357 (2.17 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.0854
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0507 (3.08 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.113
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0785 (4.77 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0681
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0334 (2.03 s)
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
- **B** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: pbo_eubo [D] n = 1200: noise scale inconsistent with s: fitted 1/s multiplier 0.21 (LR p = 2.8e-159)
- **B** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: pbo_v2_beta1 [D] n = 1200: noise scale inconsistent with s: fitted 1/s multiplier 0.07 (LR p = 0.0e+00)
- **B** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: sim_design_composite_v2_beta1 [D] n = 1200: calibration borderline (z = +3.3, Bonferroni p = 0.021); noise scale inconsistent with s: fitted 1/s multiplier 0.09 (LR p = 0.0e+00)
- **B** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: ours_v2_beta1 [D] n = 1156: noise scale inconsistent with s: fitted 1/s multiplier 0.32 (LR p = 8.1e-62)
- **B** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: pbo_eubo [D] n = 1200: noise scale inconsistent with s: fitted 1/s multiplier 0.68 (LR p = 6.2e-06)
- **B** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: pbo_v2_beta1 [D] n = 1200: noise scale inconsistent with s: fitted 1/s multiplier 0.35 (LR p = 1.6e-55)
- **B** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: sim_design_composite_v2_beta1 [D] n = 1200: noise scale inconsistent with s: fitted 1/s multiplier 0.32 (LR p = 3.4e-63)
- **B** all D-comparisons pooled (n = 19038): z = +4.23, p = 2.38e-05

## A. Ground truth (U, regret, optimum, reference levels) — FAIL

- **FAIL** RE33/chebyshev/bump/lam=0/native/err=0.3/b60: logged c_a differs from the audit's recomputation (0)
  - logged values: [1.4606212565991588]
- **FAIL** RE37/chebyshev/bump/lam=0/native/err=0.3/b60: logged c_a differs from the audit's recomputation (0)
  - logged values: [1.1150251489674992]
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: logged c_a differs from the audit's recomputation (0)
  - logged values: [1.4606212565991588]
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: cached u_opt is NOT attained at the cached x_opt under the audit's U (diff 6.15e-02)
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: logged optimum is beaten: u_opt(log) = -0.271428692 < -0.0218526135 found by audit optimiser (corner) (gap 0.25 = 9.26 s); every regret of this task is too small by that amount
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by bope seed 0 has U = -0.0218526135 above the cached optimum -0.271428692
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by bope seed 1 has U = -0.0218526135 above the cached optimum -0.271428692
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by bope seed 10 has U = -0.0218526135 above the cached optimum -0.271428692
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by bope seed 11 has U = -0.0218526135 above the cached optimum -0.271428692
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by bope seed 12 has U = -0.0218526135 above the cached optimum -0.271428692
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.605
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.355 (13.2 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.0616
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.214 (7.95 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s0.json: oracle's logged U values differ from the audit's U by up to 0.616
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0702
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.188 (6.98 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s1.json: oracle's logged U values differ from the audit's U by up to 0.547
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.0598
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.198 (7.35 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s10.json: oracle's logged U values differ from the audit's U by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.0687
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.188 (6.98 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s11.json: oracle's logged U values differ from the audit's U by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.116
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.192 (7.1 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s12.json: oracle's logged U values differ from the audit's U by up to 0.716
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.0851
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.191 (7.07 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s13.json: oracle's logged U values differ from the audit's U by up to 0.632
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.0741
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.189 (6.99 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s14.json: oracle's logged U values differ from the audit's U by up to 0.716
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.0793
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.195 (7.23 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s15.json: oracle's logged U values differ from the audit's U by up to 0.538
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.0696
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.191 (7.09 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s16.json: oracle's logged U values differ from the audit's U by up to 0.582
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.058
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.197 (7.3 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s17.json: oracle's logged U values differ from the audit's U by up to 0.716
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.0772
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.185 (6.84 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s18.json: oracle's logged U values differ from the audit's U by up to 0.549
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.069
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.197 (7.31 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s19.json: oracle's logged U values differ from the audit's U by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.0622
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.204 (7.57 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s2.json: oracle's logged U values differ from the audit's U by up to 0.539
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.0646
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.193 (7.15 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s3.json: oracle's logged U values differ from the audit's U by up to 0.716
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.0722
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.191 (7.09 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s4.json: oracle's logged U values differ from the audit's U by up to 0.53
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.0609
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.235 (8.71 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s5.json: oracle's logged U values differ from the audit's U by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.115
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.187 (6.94 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s6.json: oracle's logged U values differ from the audit's U by up to 0.581
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.0613
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.196 (7.26 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s7.json: oracle's logged U values differ from the audit's U by up to 0.716
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.109
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.193 (7.17 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s8.json: oracle's logged U values differ from the audit's U by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0819
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.187 (6.93 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__oracle__b60__s9.json: oracle's logged U values differ from the audit's U by up to 0.57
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
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.191
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.205 (7.6 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.153
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.203 (7.54 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.392
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.142 (5.28 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.169
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.205 (7.6 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.203
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.234 (8.67 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.127
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.2 (7.43 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.196
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.13 (4.82 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.18
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.161 (5.96 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.258
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.168 (6.24 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.337
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0874 (3.24 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.397
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.151 (5.61 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.233
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.119 (4.43 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.409
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.159 (5.91 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.245
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.184 (6.81 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.185
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.191 (7.09 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.155
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.214 (7.94 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.251
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.181 (6.71 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.347
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.191 (7.09 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.232
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.149 (5.53 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.106
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.204 (7.57 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.266
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.218 (8.09 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.265
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.159 (5.91 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.232
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.204 (7.57 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.279
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.202 (7.5 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.33
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.159 (5.91 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.247
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.206 (7.64 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.273
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.21 (7.78 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.146
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.214 (7.95 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.315
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.147 (5.46 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.347
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.22 (8.16 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.273
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.198 (7.35 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.354
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.217 (8.05 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.25
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.218 (8.07 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.277
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.176 (6.52 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.34
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.149 (5.52 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.167
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.202 (7.48 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.257
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.211 (7.82 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.35
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.197 (7.32 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.233
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.169 (6.26 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.196
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.219 (8.12 s)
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
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: the oracle does not beat [best corner, best of 70 random] (mean final regret 0.1888)
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: logged c_a differs from the audit's recomputation (0)
  - logged values: [1.1150251489674992]
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: cached u_opt is NOT attained at the cached x_opt under the audit's U (diff 2.60e-02)
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: logged optimum is beaten: u_opt(log) = -0.224723497 < -0.189986679 found by audit optimiser (lbfgs) (gap 0.0347 = 2.11 s); every regret of this task is too small by that amount
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by bope seed 0 has U = -0.190153061 above the cached optimum -0.224723497
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by bope seed 1 has U = -0.190672634 above the cached optimum -0.224723497
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by bope seed 10 has U = -0.190105352 above the cached optimum -0.224723497
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by bope seed 11 has U = -0.189994899 above the cached optimum -0.224723497
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: a design logged by bope seed 12 has U = -0.190072083 above the cached optimum -0.224723497
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.257
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.223 (13.5 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.179
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.144 (8.79 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.198
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.164 (9.94 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.189
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.154 (9.39 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.2
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.166 (10.1 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.188
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.153 (9.31 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.196
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.162 (9.83 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.198
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.163 (9.9 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.179
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.144 (8.77 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.181
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.146 (8.9 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.17
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.135 (8.2 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.18
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.145 (8.84 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.189
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.154 (9.35 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.19
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.155 (9.43 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.192
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.157 (9.55 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.194
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.159 (9.68 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.187
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.152 (9.27 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.187
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.153 (9.28 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.187
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.153 (9.27 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.187
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.152 (9.27 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.0262
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0326 (1.98 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s0.json: oracle's logged U values differ from the audit's U by up to 0.435
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0353
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.00867 (0.527 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s1.json: oracle's logged U values differ from the audit's U by up to 0.435
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.0264
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0224 (1.36 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s10.json: oracle's logged U values differ from the audit's U by up to 0.435
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.0265
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0187 (1.14 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s11.json: oracle's logged U values differ from the audit's U by up to 0.323
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.0269
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0151 (0.92 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s12.json: oracle's logged U values differ from the audit's U by up to 0.435
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.0267
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0276 (1.68 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s13.json: oracle's logged U values differ from the audit's U by up to 0.435
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.0284
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.00872 (0.53 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s14.json: oracle's logged U values differ from the audit's U by up to 0.546
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.0271
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0314 (1.91 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s15.json: oracle's logged U values differ from the audit's U by up to 0.4
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.0523
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0175 (1.07 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s16.json: oracle's logged U values differ from the audit's U by up to 0.435
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.0308
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.00879 (0.535 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s17.json: oracle's logged U values differ from the audit's U by up to 0.479
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.0271
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0231 (1.41 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s18.json: oracle's logged U values differ from the audit's U by up to 0.435
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.0262
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0205 (1.25 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s19.json: oracle's logged U values differ from the audit's U by up to 0.546
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.0345
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.00873 (0.531 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s2.json: oracle's logged U values differ from the audit's U by up to 0.435
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.0264
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0312 (1.9 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s3.json: oracle's logged U values differ from the audit's U by up to 0.546
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.0508
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0161 (0.978 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s4.json: oracle's logged U values differ from the audit's U by up to 0.435
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.0272
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0195 (1.19 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s5.json: oracle's logged U values differ from the audit's U by up to 0.435
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0543
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0195 (1.19 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s6.json: oracle's logged U values differ from the audit's U by up to 0.435
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.0266
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0219 (1.33 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s7.json: oracle's logged U values differ from the audit's U by up to 0.435
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.028
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0304 (1.85 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s8.json: oracle's logged U values differ from the audit's U by up to 0.435
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0374
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0097 (0.59 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s9.json: oracle's logged U values differ from the audit's U by up to 0.323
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
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.0389
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.00706 (0.43 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0646
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0299 (1.82 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.0962
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0615 (3.74 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.0544
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0197 (1.2 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.142
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.107 (6.5 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.16
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.125 (7.61 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.0798
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0451 (2.74 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.117
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.082 (4.99 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.0653
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0305 (1.86 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.123
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0885 (5.38 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.065
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0303 (1.84 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.0427
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0129 (0.784 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.0759
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0411 (2.5 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.108
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0733 (4.46 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.0758
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0411 (2.5 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.0562
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0215 (1.31 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0844
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0497 (3.02 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.101
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0662 (4.03 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.0691
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0344 (2.09 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0796
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0449 (2.73 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.055
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0203 (1.23 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0645
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0298 (1.81 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.113
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0781 (4.75 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.0778
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0431 (2.62 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.0703
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0356 (2.16 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.0764
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0417 (2.54 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.0724
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0377 (2.29 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.1
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0656 (3.99 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.0702
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0355 (2.16 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.0665
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0317 (1.93 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.0687
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0339 (2.06 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.103
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0681 (4.14 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.115
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0805 (4.89 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.0599
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0252 (1.53 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.0508
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0161 (0.979 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.112
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0777 (4.72 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0705
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0357 (2.17 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.0854
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0507 (3.08 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.113
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0785 (4.77 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0681
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0334 (2.03 s)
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
- **WARN** RE33/chebyshev/bump/lam=0/native/err=0.3/b60: boundary optimum — 4/4 coordinates of x* on a bound; best cube corner has regret 0.0 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE33/chebyshev/bump/lam=0/native/err=0.3/b60: even the oracle (direct evaluations of U, mean final regret 0.0000 = 0.0 s) does not beat the best cube corner (0.0000 = 0.0 s): on this task a corner-seeking method outranks the oracle
- **WARN** RE33/chebyshev/bump/lam=0/native/err=0.3/b60: 5 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0000, centre 0.2091, BOPE floor 0.0000)
  - bope (0.0011, n = 20): best corner; ours_v2_beta1 (0.0028, n = 20): best corner; pbo_eubo (0.0036, n = 20): best corner; pbo_v2_beta1 (0.0011, n = 20): best corner; sim_design_composite_v2_beta1 (0.0009, n = 20): best corner
- **WARN** RE37/chebyshev/bump/lam=0/native/err=0.3/b60: boundary optimum — 2/4 coordinates of x* on a bound; best cube corner has regret 1.8 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: no BOPE floor — argmax of g∘h has regret 0.00 s under U; this task cannot separate methods that learn a from BOPE
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: boundary optimum — 4/4 coordinates of x* on a bound; best cube corner has regret 0.0 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: 5 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0000, centre 0.2091, BOPE floor 0.0000)
  - bope (0.0011, n = 20): best corner; ours_v2_beta1 (0.1945, n = 20): best corner, best of 131 random, BOPE floor; pbo_eubo (0.1692, n = 20): best corner, best of 120 random, BOPE floor; pbo_v2_beta1 (0.1806, n = 20): best corner, best of 120 random, BOPE floor; sim_design_composite_v2_beta1 (0.1912, n = 20): best corner, best of 134 random, BOPE floor
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: no BOPE floor — argmax of g∘h has regret 0.00 s under U; this task cannot separate methods that learn a from BOPE
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: boundary optimum — 2/4 coordinates of x* on a bound; best cube corner has regret 1.8 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: 4 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0295, centre 0.0985, BOPE floor 0.0000)
  - ours_v2_beta1 (0.0131, n = 20): BOPE floor; pbo_eubo (0.0134, n = 20): BOPE floor; pbo_v2_beta1 (0.0107, n = 20): BOPE floor; sim_design_composite_v2_beta1 (0.0137, n = 20): BOPE floor
- **NA** normalisation ranges (lo, hi), the lift matrix and the cached x_opt are not in the logs; ranges were read from the config file given to the audit
- **INFO** recomputed: U at 5760 recommendations (max |diff| 6.1e-01), 5760 regrets (max 3.6e-01), 6735 simulation outputs (max 0.0e+00), 5600 oracle values (max 7.2e-01)
- **PASS** RE33: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00)
- **PASS** RE37: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00)
- **PASS** RE33/chebyshev/bump/lam=0/native/err=0.3/b60: logged noise_scale_s equals the audit's recomputation (0.02696442769)
- **PASS** RE33/chebyshev/bump/lam=0/native/err=0.3/b60: logged std_g equals the audit's recomputation (0.1003787061)
- **PASS** RE33/chebyshev/bump/lam=0/native/err=0.3/b60: cached u_opt is attained at the cached x_opt under the audit's U (diff 0.00e+00)
- **PASS** RE33/chebyshev/bump/lam=0/native/err=0.3/b60: logged u_opt agrees with the audit's own optimum (audit − log = 0.00e+00 = 0.0e+00 s; best by audit optimiser (corner))
- **PASS** RE37/chebyshev/bump/lam=0/native/err=0.3/b60: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/bump/lam=0/native/err=0.3/b60: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/bump/lam=0/native/err=0.3/b60: cached u_opt is attained at the cached x_opt under the audit's U (diff 0.00e+00)
- **PASS** RE37/chebyshev/bump/lam=0/native/err=0.3/b60: logged u_opt agrees with the audit's own optimum (audit − log = 0.00e+00 = 0.0e+00 s; best by audit optimiser (lbfgs))
- **PASS** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: logged noise_scale_s equals the audit's recomputation (0.02696442769)
- **PASS** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: logged std_g equals the audit's recomputation (0.1003787061)
- **PASS** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: logged std_g equals the audit's recomputation (0.07662820271)

**Reference levels per task (regret in U units and in noise scales s; all from the audit's own optimum)**

| task | s | sd(U)/s | BT error, random pairs | x* coords on bound | BOPE floor | best corner | centre |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | 0.02696 | 3.7 | 10.1 % | 4/4 | 0.0000 (0.0 s) | 0.0000 (0.0 s) | 0.2091 (8 s) |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | 0.01644 | 4.7 | 8.1 % | 2/4 | 0.0000 (0.0 s) | 0.0295 (1.8 s) | 0.0985 (6 s) |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | 0.02696 | 3.7 | 10.1 % | 4/4 | 0.0000 (0.0 s) | 0.0000 (0.0 s) | 0.2091 (8 s) |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | 0.01644 | 4.7 | 8.1 % | 2/4 | 0.0000 (0.0 s) | 0.0295 (1.8 s) | 0.0985 (6 s) |

**Methods against the reference levels (design count N = N_S + 2 N_D; 'seeds below' = seeds whose final regret is below the level)**

| task | method | seeds | mean final regret | N | E[best of N random] | seeds below best corner | seeds below BOPE floor | levels NOT beaten in mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | bope | 20 | 0.0011 | 40 | 0.0784 | 0/20 | – | best corner |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | oracle | 20 | 0.0000 | 70 | 0.0671 | 0/20 | – | best corner |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0.0028 | 147 | 0.0551 | 0/20 | – | best corner |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | pbo_eubo | 20 | 0.0036 | 120 | 0.0581 | 0/20 | – | best corner |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | pbo_v2_beta1 | 20 | 0.0011 | 120 | 0.0581 | 0/20 | – | best corner |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0.0009 | 153 | 0.0545 | 0/20 | – | best corner |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | bope | 20 | 0.0015 | 40 | 0.0267 | 20/20 | – | – |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | oracle | 20 | 2.9e-05 | 70 | 0.0208 | 20/20 | – | – |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0.0034 | 140 | 0.0155 | 20/20 | – | – |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | pbo_eubo | 20 | 0.0071 | 120 | 0.0165 | 19/20 | – | – |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | pbo_v2_beta1 | 20 | 0.0073 | 120 | 0.0165 | 20/20 | – | – |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0.0037 | 143 | 0.0154 | 20/20 | – | – |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | bope | 20 | 0.0011 | 40 | 0.0784 | 0/20 | 0/20 | best corner |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | oracle | 20 | 0.1888 | 70 | 0.0671 | 0/20 | 0/20 | best corner, best of 70 random |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0.1945 | 131 | 0.0568 | 0/20 | 0/20 | best corner, best of 131 random, BOPE floor |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | pbo_eubo | 20 | 0.1692 | 120 | 0.0581 | 0/20 | 0/20 | best corner, best of 120 random, BOPE floor |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | pbo_v2_beta1 | 20 | 0.1806 | 120 | 0.0581 | 0/20 | 0/20 | best corner, best of 120 random, BOPE floor |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0.1912 | 134 | 0.0564 | 0/20 | 0/20 | best corner, best of 134 random, BOPE floor |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | bope | 20 | 0.0015 | 40 | 0.0267 | 20/20 | 0/20 | – |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | oracle | 20 | 0.0087 | 70 | 0.0208 | 20/20 | 0/20 | – |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0.0131 | 134 | 0.0158 | 19/20 | 0/20 | BOPE floor |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | pbo_eubo | 20 | 0.0134 | 120 | 0.0165 | 20/20 | 0/20 | BOPE floor |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | pbo_v2_beta1 | 20 | 0.0107 | 120 | 0.0165 | 20/20 | 0/20 | BOPE floor |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0.0137 | 139 | 0.0156 | 18/20 | 0/20 | BOPE floor |

## B. Simulated human (calibration, orientation, dependence, query quality) — FAIL

- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: ours_v2_beta1 [D] n = 1158: labels not calibrated to the stated model (obs 0.513 vs exp 0.435, z = +8.2, p = 2.3e-16); noise scale inconsistent with s: fitted 1/s multiplier 0.09 (LR p = 0.0e+00)
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: pbo_eubo [D] n = 1200: noise scale inconsistent with s: fitted 1/s multiplier 0.21 (LR p = 2.8e-159)
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: pbo_v2_beta1 [D] n = 1200: noise scale inconsistent with s: fitted 1/s multiplier 0.07 (LR p = 0.0e+00)
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: sim_design_composite_v2_beta1 [D] n = 1200: calibration borderline (z = +3.3, Bonferroni p = 0.021); noise scale inconsistent with s: fitted 1/s multiplier 0.09 (LR p = 0.0e+00)
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: ours_v2_beta1 [D] n = 1156: noise scale inconsistent with s: fitted 1/s multiplier 0.32 (LR p = 8.1e-62)
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: pbo_eubo [D] n = 1200: noise scale inconsistent with s: fitted 1/s multiplier 0.68 (LR p = 6.2e-06)
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: pbo_v2_beta1 [D] n = 1200: noise scale inconsistent with s: fitted 1/s multiplier 0.35 (LR p = 1.6e-55)
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: sim_design_composite_v2_beta1 [D] n = 1200: noise scale inconsistent with s: fitted 1/s multiplier 0.32 (LR p = 3.4e-63)
- **FAIL** all D-comparisons pooled (n = 19038): z = +4.23, p = 2.38e-05
- **WARN** RE33/chebyshev/bump/lam=0/native/err=0.3/b60: ours_v2_beta1 [D] 0.3 % near-duplicate pairs (max-norm distance < 0.001); PairwiseGP merges points closer than 1e-4
- **WARN** RE33/chebyshev/bump/lam=0/native/err=0.3/b60: pbo_eubo [D] 30 % of pairs repeat an earlier pair of the same run
- **WARN** RE33/chebyshev/bump/lam=0/native/err=0.3/b60: pbo_v2_beta1 [D] 6.4 % near-duplicate pairs (max-norm distance < 0.001); PairwiseGP merges points closer than 1e-4
- **WARN** RE33/chebyshev/bump/lam=0/native/err=0.3/b60: sim_design_composite_v2_beta1 [D] 0.7 % near-duplicate pairs (max-norm distance < 0.001); PairwiseGP merges points closer than 1e-4
- **WARN** RE33/chebyshev/bump/lam=0/native/err=0.3/b60: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 84 % (median |gap| 16.5 s); ours_v2_beta1 [O] 85 % (median |gap| 9.2 s); pbo_eubo [D] 70 % (median |gap| 9.5 s)
- **WARN** RE37/chebyshev/bump/lam=0/native/err=0.3/b60: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 78 % (median |gap| 13.8 s); ours_v2_beta1 [O] 65 % (median |gap| 8.2 s); pbo_eubo [D] 63 % (median |gap| 8.4 s)
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 84 % (median |gap| 16.5 s); ours_v2_beta1 [O] 79 % (median |gap| 8.2 s); pbo_v2_beta1 [D] 53 % (median |gap| 3.3 s)
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 78 % (median |gap| 13.8 s); ours_v2_beta1 [O] 89 % (median |gap| 9.5 s); pbo_eubo [D] 51 % (median |gap| 3.3 s)
- PASS × 17 (e.g. RE33/chebyshev/bump/lam=0/native/err=0.3/b60: bope [O] n = 1200: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.77, agreement 0.976 vs expected 0.970, scale multiplier 1.20))
- **PASS** all O-comparisons pooled (n = 4962): z = +0.33, p = 0.743

**Simulated human: calibration, orientation, dependence (per task, method, query type)**

| task | method | type | n | observed P(first) | expected | z | agreement with true order (obs / exp) | fitted 1/s multiplier | dependence on a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | bope | O | 1200 | 0.494 | 0.491 | +0.77 (z) | 0.976 / 0.970 | 1.20 (p=0.11) | λ = 0: a ≡ 0, not testable |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | ours_v2_beta1 | D | 1161 | 0.481 | 0.485 | -0.38 (z) | 0.755 / 0.737 | 1.10 (p=0.25) | λ = 0: a ≡ 0, not testable |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | ours_v2_beta1 | O | 39 | 0.538 | 0.542 | -0.15 (MC) | 0.923 / 0.962 | 0.66 (p=0.35) | λ = 0: a ≡ 0, not testable |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | pbo_eubo | D | 1200 | 0.489 | 0.488 | +0.19 (z) | 0.936 / 0.925 | 1.07 (p=0.48) | λ = 0: a ≡ 0, not testable |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | pbo_v2_beta1 | D | 1200 | 0.477 | 0.478 | -0.10 (z) | 0.759 / 0.746 | 1.09 (p=0.28) | λ = 0: a ≡ 0, not testable |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 0.486 | 0.483 | +0.25 (z) | 0.753 / 0.743 | 1.14 (p=0.13) | λ = 0: a ≡ 0, not testable |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | bope | O | 1200 | 0.483 | 0.484 | -0.05 (z) | 0.930 / 0.929 | 1.01 (p=0.94) | λ = 0: a ≡ 0, not testable |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | ours_v2_beta1 | D | 1163 | 0.497 | 0.501 | -0.35 (z) | 0.738 / 0.734 | 1.00 (p=0.98) | λ = 0: a ≡ 0, not testable |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | ours_v2_beta1 | O | 37 | 0.405 | 0.489 | -1.89 (MC) | 0.892 / 0.886 | 1.02 (p=0.97) | λ = 0: a ≡ 0, not testable |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | pbo_eubo | D | 1200 | 0.499 | 0.504 | -0.65 (z) | 0.901 / 0.891 | 1.17 (p=0.1) | λ = 0: a ≡ 0, not testable |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | pbo_v2_beta1 | D | 1200 | 0.511 | 0.512 | -0.15 (z) | 0.785 / 0.776 | 1.08 (p=0.28) | λ = 0: a ≡ 0, not testable |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 0.500 | 0.509 | -0.75 (z) | 0.728 / 0.739 | 0.92 (p=0.3) | λ = 0: a ≡ 0, not testable |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | bope | O | 1200 | 0.494 | 0.491 | +0.77 (z) | 0.976 / 0.970 | 1.20 (p=0.11) | weight of a: 10.00 (should be 0; LR p = 1; logL(g) − logL(g + a) = +0.0) |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 1158 | 0.513 | 0.435 | +8.20 (z) | 0.552 / 0.846 | 0.09 (p=0) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 42 | 0.429 | 0.433 | -0.15 (MC) | 0.905 / 0.934 | 0.87 (p=0.77) | weight of a: 10.00 (should be 0; LR p = 1; logL(g) − logL(g + a) = +0.0) |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | pbo_eubo | D | 1200 | 0.500 | 0.498 | +0.15 (z) | 0.637 / 0.819 | 0.21 (p=2.8e-159) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | pbo_v2_beta1 | D | 1200 | 0.482 | 0.469 | +1.63 (z) | 0.565 / 0.891 | 0.07 (p=0) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 0.502 | 0.471 | +3.32 (z) | 0.565 / 0.855 | 0.09 (p=0) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | bope | O | 1200 | 0.483 | 0.484 | -0.05 (z) | 0.930 / 0.929 | 1.01 (p=0.94) | weight of a: 10.00 (should be 0; LR p = 1; logL(g) − logL(g + a) = +0.0) |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 1156 | 0.523 | 0.489 | +3.07 (z) | 0.657 / 0.764 | 0.32 (p=8.1e-62) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 44 | 0.523 | 0.513 | +0.45 (MC) | 1.000 / 0.967 | 20.00 (p=0.086) | weight of a: 10.00 (should be 0; LR p = 1; logL(g) − logL(g + a) = +0.0) |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | pbo_eubo | D | 1200 | 0.503 | 0.496 | +0.85 (z) | 0.812 / 0.840 | 0.68 (p=6.2e-06) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | pbo_v2_beta1 | D | 1200 | 0.531 | 0.511 | +1.84 (z) | 0.667 / 0.771 | 0.35 (p=1.6e-55) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 0.514 | 0.503 | +1.05 (z) | 0.669 / 0.770 | 0.32 (p=3.4e-63) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |

**Query quality**

| task | method | type | n | foregone (|gap| > 3 s) | median |gap| / s | near-duplicate | repeated pair | comparison designs on a cube vertex |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | bope | O | 1200 | 84 % | 16.5 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | ours_v2_beta1 | D | 1161 | 27 % | 0.8 | 0.3 % | 16 % | 12 % |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | ours_v2_beta1 | O | 39 | 85 % | 9.2 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | pbo_eubo | D | 1200 | 70 % | 9.5 | 0.0 % | 30 % | 52 % |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | pbo_v2_beta1 | D | 1200 | 24 % | 0.8 | 6.4 % | 20 % | 19 % |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 27 % | 0.8 | 0.7 % | 18 % | 14 % |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | bope | O | 1200 | 78 % | 13.8 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | ours_v2_beta1 | D | 1163 | 22 % | 0.8 | 0.0 % | 9 % | 0 % |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | ours_v2_beta1 | O | 37 | 65 % | 8.2 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | pbo_eubo | D | 1200 | 63 % | 8.4 | 0.0 % | 0 % | 18 % |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | pbo_v2_beta1 | D | 1200 | 27 % | 1.2 | 0.0 % | 9 % | 2 % |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 23 % | 0.8 | 0.0 % | 8 % | 1 % |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | bope | O | 1200 | 84 % | 16.5 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 1158 | 43 % | 2.3 | 0.0 % | 1 % | 0 % |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 42 | 79 % | 8.2 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | pbo_eubo | D | 1200 | 36 % | 1.7 | 0.0 % | 0 % | 3 % |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | pbo_v2_beta1 | D | 1200 | 53 % | 3.3 | 0.0 % | 1 % | 0 % |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 44 % | 2.5 | 0.0 % | 1 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | bope | O | 1200 | 78 % | 13.8 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | D | 1156 | 25 % | 1.1 | 0.0 % | 2 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | O | 44 | 89 % | 9.5 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | pbo_eubo | D | 1200 | 51 % | 3.3 | 0.0 % | 0 % | 11 % |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | pbo_v2_beta1 | D | 1200 | 29 % | 1.1 | 0.0 % | 1 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | D | 1200 | 28 % | 1.1 | 0.0 % | 3 % | 0 % |

**Binned reliability, all O-comparisons in the directory**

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

**Binned reliability, all D-comparisons in the directory**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 3185 | 0.002 | 0.112 | +124.64 |
| [0.02, 0.10) | 1159 | 0.056 | 0.250 | +28.92 |
| [0.10, 0.30) | 1976 | 0.203 | 0.341 | +15.48 |
| [0.30, 0.50) | 3366 | 0.415 | 0.436 | +2.53 |
| [0.50, 0.70) | 3453 | 0.584 | 0.571 | -1.57 |
| [0.70, 0.90) | 1958 | 0.797 | 0.686 | -12.34 |
| [0.90, 0.98) | 1071 | 0.945 | 0.749 | -28.44 |
| [0.98, 1.00) | 2870 | 0.997 | 0.914 | -89.31 |

## C. Information access and budgets — WARN

- **WARN** RE33/chebyshev/bump/lam=0/native/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'bope': '40.0', 'ours_v2_beta1': '31.1', 'sim_design_composite_v2_beta1': '33.4'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump/lam=0/native/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'bope': '40.0', 'ours_v2_beta1': '23.3', 'sim_design_composite_v2_beta1': '22.8'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'bope': '40.0', 'ours_v2_beta1': '15.2', 'sim_design_composite_v2_beta1': '13.9'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: simulation counts differ across simulator-based methods (mean N_S: {'bope': '40.0', 'ours_v2_beta1': '18.2', 'sim_design_composite_v2_beta1': '18.8'}); a regret comparison at equal human budget is not at equal simulation budget
- **PASS** per-run information access, counts and budgets: 0 violation(s) in 480 runs
- **PASS** initial designs identical across methods (and λ) for the same problem/dimension/seed: 40/40 (problem, seed) cells consistent
- **PASS** methods without design comparisons are λ-invariant: 40/40 (method, seed) pairs have identical query sequences and labels across λ

**Query counts per task and method (mean [min–max] over seeds)**

| task | method | runs | N_S | N_O | N_D |
| --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | bope | 20 | 40.0 [40–40] | 60.0 [60–60] | 0.0 [0–0] |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | oracle | 20 | 70.0 [70–70] | 0.0 [0–0] | 0.0 [0–0] |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | ours_v2_beta1 | 20 | 31.1 [14–40] | 1.9 [0–7] | 58.0 [53–60] |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 33.4 [19–40] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | bope | 20 | 40.0 [40–40] | 60.0 [60–60] | 0.0 [0–0] |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | oracle | 20 | 70.0 [70–70] | 0.0 [0–0] | 0.0 [0–0] |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | ours_v2_beta1 | 20 | 23.3 [17–35] | 1.9 [0–8] | 58.1 [52–60] |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 22.8 [18–40] | 0.0 [0–0] | 60.0 [60–60] |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | bope | 20 | 40.0 [40–40] | 60.0 [60–60] | 0.0 [0–0] |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | oracle | 20 | 70.0 [70–70] | 0.0 [0–0] | 0.0 [0–0] |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 15.2 [11–20] | 2.1 [0–4] | 57.9 [56–60] |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 13.9 [11–18] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | bope | 20 | 40.0 [40–40] | 60.0 [60–60] | 0.0 [0–0] |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | oracle | 20 | 70.0 [70–70] | 0.0 [0–0] | 0.0 [0–0] |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 18.2 [14–24] | 2.2 [0–5] | 57.8 [55–60] |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 60.0 [60–60] |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 18.8 [13–40] | 0.0 [0–0] | 60.0 [60–60] |

## D. Completeness, balance, mixtures — WARN

- **WARN** mixed engines in one directory: {'pilot': ['bope', 'pbo_eubo'], 'oracle': ['oracle'], 'v2': ['ours_v2_beta1', 'pbo_v2_beta1', 'sim_design_composite_v2_beta1']}
- **NA** no task list given (--tasks): cells or whole methods/problems that never produced a log cannot be detected, only imbalance among what is present
- **NA** code version (commit/hash of pmpbo) is not in the logs: mixed code versions can only be inferred from schema/engine/config differences. Log files were written over 4 min
- **PASS** 480/480 logs have the full checkpoint sequence
- **PASS** RE33/chebyshev/bump/lam=0/native/err=0.3/b60: 6 methods, identical seed set (20 seeds) for all
- **PASS** RE37/chebyshev/bump/lam=0/native/err=0.3/b60: 6 methods, identical seed set (20 seeds) for all
- **PASS** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: 6 methods, identical seed set (20 seeds) for all
- **PASS** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: 6 methods, identical seed set (20 seeds) for all
- **PASS** library versions: 1 distinct set(s)
- **PASS** one thread count (1) for all runs

**Seeds present per task and method**

| task | method | n | seeds | missing vs union |
| --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |

## E. Model health — WARN

- **WARN** RE33/chebyshev/bump/lam=0/native/err=0.3/b60: amplitude shrinkage at the final checkpoint for 4 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.33; ours_v2_beta1: slope_U = 0.42, slope_gh = 0.31; pbo_v2_beta1: slope_U = 0.29; sim_design_composite_v2_beta1: slope_U = 0.38, slope_gh = 0.28
- **WARN** RE37/chebyshev/bump/lam=0/native/err=0.3/b60: amplitude shrinkage at the final checkpoint for 4 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.28; ours_v2_beta1: slope_U = 0.40, slope_gh = 0.31; pbo_v2_beta1: slope_U = 0.23; sim_design_composite_v2_beta1: slope_U = 0.49, slope_gh = 0.30
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: amplitude shrinkage at the final checkpoint for 4 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.33; ours_v2_beta1: slope_gh = 0.38; pbo_v2_beta1: slope_U = 0.43; sim_design_composite_v2_beta1: slope_gh = 0.34
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: amplitude shrinkage at the final checkpoint for 4 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.28; ours_v2_beta1: slope_U = 0.44, slope_gh = 0.32; pbo_v2_beta1: slope_U = 0.28; sim_design_composite_v2_beta1: slope_gh = 0.30
- **WARN** RE33/chebyshev/bump/lam=0/native/err=0.3/b60: bope — recommendation frozen (bit-identical) over the second half of the run in 90 % of runs
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: bope — recommendation frozen (bit-identical) over the second half of the run in 90 % of runs
- **WARN** RE33/chebyshev/bump/lam=0/native/err=0.3/b60: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 2/20 seeds and identical recommendations at every checkpoint in 2/20 — the two settings do not differ in effect
- **WARN** RE37/chebyshev/bump/lam=0/native/err=0.3/b60: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 3/20 seeds and identical recommendations at every checkpoint in 3/20 — the two settings do not differ in effect
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.3/b60: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 3/20 seeds and identical recommendations at every checkpoint in 3/20 — the two settings do not differ in effect
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b60: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 4/20 seeds and identical recommendations at every checkpoint in 4/20 — the two settings do not differ in effect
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
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | bope | – | 0.33 | – | – | 0.74 | 0.74 |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | ours_v2_beta1 | 0.42 | 0.31 | – | – | 0.84 | 0.86 |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | pbo_eubo | – | – | – | – | 0.63 | – |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | pbo_v2_beta1 | 0.29 | – | – | – | 0.74 | – |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.38 | 0.28 | – | – | 0.82 | 0.80 |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | bope | – | 0.28 | – | – | 0.73 | 0.73 |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | ours_v2_beta1 | 0.40 | 0.31 | – | – | 0.83 | 0.85 |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | pbo_eubo | – | – | – | – | 0.50 | – |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | pbo_v2_beta1 | 0.23 | – | – | – | 0.69 | – |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.49 | 0.30 | – | – | 0.87 | 0.86 |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | bope | – | 0.33 | – | – | 0.16 | 0.74 |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 0.89 | 0.38 | 0.53 | 0.51 | 0.73 | 0.69 |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | pbo_eubo | – | – | – | – | 0.49 | – |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | pbo_v2_beta1 | 0.43 | – | – | – | 0.75 | – |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 1.09 | 0.34 | 0.51 | 0.46 | 0.77 | 0.56 |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | bope | – | 0.28 | – | – | 0.64 | 0.73 |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 0.44 | 0.32 | 0.56 | 0.77 | 0.85 | 0.80 |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | pbo_eubo | – | – | – | – | 0.63 | – |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | pbo_v2_beta1 | 0.28 | – | – | – | 0.83 | – |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 0.50 | 0.30 | 0.65 | 0.74 | 0.83 | 0.84 |

**Recommendations: cube corners and frozen recommendations**

| task | method | runs | final rec on exact vertex | final-rec coords exactly 0/1 | x* coords on bound | compared designs on vertex | frozen over 2nd half | never changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | bope | 20 | 19/20 | 99 % | 4/4 | – | 90 % | 0 % |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | ours_v2_beta1 | 20 | 14/20 | 92 % | 4/4 | 12 % | 35 % | 0 % |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | pbo_eubo | 20 | 15/20 | 94 % | 4/4 | 52 % | 55 % | 0 % |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | pbo_v2_beta1 | 20 | 16/20 | 95 % | 4/4 | 19 % | 40 % | 0 % |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 17/20 | 96 % | 4/4 | 14 % | 40 % | 0 % |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | bope | 20 | 0/20 | 57 % | 2/4 | – | 0 % | 0 % |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0/20 | 59 % | 2/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | pbo_eubo | 20 | 0/20 | 62 % | 2/4 | 18 % | 0 % | 0 % |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | pbo_v2_beta1 | 20 | 0/20 | 61 % | 2/4 | 2 % | 0 % | 0 % |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0/20 | 49 % | 2/4 | 1 % | 0 % | 0 % |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | bope | 20 | 19/20 | 99 % | 4/4 | – | 90 % | 0 % |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0/20 | 2 % | 4/4 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | pbo_eubo | 20 | 0/20 | 8 % | 4/4 | 3 % | 0 % | 0 % |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | pbo_v2_beta1 | 20 | 0/20 | 1 % | 4/4 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0/20 | 1 % | 4/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | bope | 20 | 0/20 | 57 % | 2/4 | – | 0 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | 20 | 0/20 | 18 % | 2/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | pbo_eubo | 20 | 0/20 | 29 % | 2/4 | 11 % | 0 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | pbo_v2_beta1 | 20 | 0/20 | 24 % | 2/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | sim_design_composite_v2_beta1 | 20 | 0/20 | 21 % | 2/4 | 0 % | 0 % | 0 % |

**Methods sharing a prefix of identical comparisons (same seed); expected when they share a code path and schedule**

| task | method 1 | method 2 | seeds | mean identical prefix (comparisons) | fully identical | identical recommendations |
| --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=0/native/err=0.3/b60 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 8.8 | 2 | 2 |
| RE37/chebyshev/bump/lam=0/native/err=0.3/b60 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 12.8 | 3 | 3 |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 13.4 | 3 | 3 |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b60 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 13.4 | 4 | 4 |

## F. Determinism (reruns) — PASS

- **INFO** determinism: 2/2 randomly chosen logs reproduced bit-identically with a snapshot of /pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521 (content hash bdad7f6e3f9c); candidates: 480 of 480 logs
- **PASS** rerun of RE33_chebyshev_bump_lam0_dnat_8a7dda__oracle__b60__s16.json: 70 queries and 12 checkpoint regrets bit-identical (threads 1)
- **PASS** rerun of RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b60__s18.json: 60 queries and 12 checkpoint regrets bit-identical (threads 1)

## G. Statistics (independent recomputation) — WARN

- **WARN** 2 different tasks in this directory share λ = 0 (RE33/chebyshev/bump/lam=0/native/err=0.3/b60; RE37/chebyshev/bump/lam=0/native/err=0.3/b60): a summary or figure keyed by (λ, method) would overwrite or pool runs of different tasks — check the project's summary with --diff-summary
- **WARN** 2 different tasks in this directory share λ = 1 (RE33/chebyshev/bump/lam=1/native/err=0.3/b60; RE37/chebyshev/bump/lam=1/native/err=0.3/b60): a summary or figure keyed by (λ, method) would overwrite or pool runs of different tasks — check the project's summary with --diff-summary
- **NA** no project summary given (--diff-summary FILE): the audit's tables were not diffed against the project's
- **INFO** statistics written to reports/v2E/v2_E1_confirm_stats.csv (one row per task × method × checkpoint, and per method pair)
- **PASS** independent statistics computed per task for 4 task(s); nothing is pooled across tasks; paired differences use the seed intersection

**RE33/chebyshev/bump/lam=0/native/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.02696**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0067 ± 0.0057 | 0.0011 ± 0.0011 | 0.0011 ± 0.0011 | 0.04 | 0.0000 |
| oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0000 ± 0.0000 | 0.0000 ± 0.0000 | 0.0000 ± 0.0000 | 0.00 | 0.0000 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0376 ± 0.0059 | 0.0017 ± 0.0008 | 0.0028 ± 0.0012 | 0.10 | 0.0000 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0166 ± 0.0064 | 0.0065 ± 0.0025 | 0.0036 ± 0.0016 | 0.14 | 0.0000 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0211 ± 0.0057 | 0.0023 ± 0.0010 | 0.0011 ± 0.0007 | 0.04 | 0.0000 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0343 ± 0.0059 | 0.0028 ± 0.0011 | 0.0009 ± 0.0006 | 0.04 | 0.0000 |

**RE33/chebyshev/bump/lam=0/native/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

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

**RE37/chebyshev/bump/lam=0/native/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0030 ± 0.0007 | 0.0016 ± 0.0004 | 0.0015 ± 0.0004 | 0.09 | 0.0008 |
| oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0009 ± 0.0002 | 0.0001 ± 0.0000 | 0.0000 ± 0.0000 | 0.00 | 1.9e-05 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0087 ± 0.0016 | 0.0053 ± 0.0011 | 0.0034 ± 0.0007 | 0.21 | 0.0025 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0113 ± 0.0027 | 0.0080 ± 0.0021 | 0.0071 ± 0.0017 | 0.43 | 0.0060 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0253 ± 0.0039 | 0.0145 ± 0.0022 | 0.0073 ± 0.0017 | 0.44 | 0.0050 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0134 ± 0.0025 | 0.0048 ± 0.0011 | 0.0037 ± 0.0009 | 0.23 | 0.0026 |

**RE37/chebyshev/bump/lam=0/native/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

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

**RE33/chebyshev/bump/lam=1/native/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.02696**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0067 ± 0.0057 | 0.0011 ± 0.0011 | 0.0011 ± 0.0011 | 0.04 | 0.0000 |
| oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.1885 ± 0.0013 | 0.1876 ± 0.0006 | 0.1888 ± 0.0004 | 7.00 | 0.1887 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.1690 ± 0.0112 | 0.1749 ± 0.0074 | 0.1945 ± 0.0057 | 7.22 | 0.1892 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.1728 ± 0.0121 | 0.1748 ± 0.0077 | 0.1692 ± 0.0063 | 6.27 | 0.1685 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.1782 ± 0.0159 | 0.1876 ± 0.0127 | 0.1806 ± 0.0059 | 6.70 | 0.1808 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.1846 ± 0.0142 | 0.1898 ± 0.0071 | 0.1912 ± 0.0044 | 7.09 | 0.1871 |

**RE33/chebyshev/bump/lam=1/native/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − oracle | 20 | -0.1877 ± 0.0013 | -6.96 | 20/20 |
| bope − ours_v2_beta1 | 20 | -0.1935 ± 0.0058 | -7.18 | 20/20 |
| bope − pbo_eubo | 20 | -0.1681 ± 0.0066 | -6.23 | 20/20 |
| bope − pbo_v2_beta1 | 20 | -0.1795 ± 0.0063 | -6.66 | 20/20 |
| bope − sim_design_composite_v2_beta1 | 20 | -0.1901 ± 0.0045 | -7.05 | 20/20 |
| oracle − ours_v2_beta1 | 20 | -0.0058 ± 0.0056 | -0.21 | 10/20 |
| oracle − pbo_eubo | 20 | +0.0196 ± 0.0063 | +0.73 | 4/20 |
| oracle − pbo_v2_beta1 | 20 | +0.0082 ± 0.0060 | +0.30 | 8/20 |
| oracle − sim_design_composite_v2_beta1 | 20 | -0.0025 ± 0.0044 | -0.09 | 9/20 |
| ours_v2_beta1 − pbo_eubo | 20 | +0.0254 ± 0.0089 | +0.94 | 5/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | +0.0140 ± 0.0090 | +0.52 | 9/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0033 ± 0.0062 | +0.12 | 8/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | -0.0114 ± 0.0092 | -0.42 | 14/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | -0.0221 ± 0.0080 | -0.82 | 14/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0106 ± 0.0077 | -0.39 | 11/20 |

**RE37/chebyshev/bump/lam=1/native/err=0.3/b60 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @20 | @40 | final @60 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0030 ± 0.0007 | 0.0016 ± 0.0004 | 0.0015 ± 0.0004 | 0.09 | 0.0008 |
| oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0092 ± 0.0004 | 0.0087 ± 0.0001 | 0.0087 ± 0.0000 | 0.53 | 0.0087 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0220 ± 0.0031 | 0.0148 ± 0.0016 | 0.0131 ± 0.0017 | 0.80 | 0.0094 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0181 ± 0.0017 | 0.0125 ± 0.0010 | 0.0134 ± 0.0012 | 0.82 | 0.0105 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0373 ± 0.0059 | 0.0152 ± 0.0015 | 0.0107 ± 0.0007 | 0.65 | 0.0105 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0272 ± 0.0032 | 0.0144 ± 0.0016 | 0.0137 ± 0.0022 | 0.83 | 0.0104 |

**RE37/chebyshev/bump/lam=1/native/err=0.3/b60 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − oracle | 20 | -0.0071 ± 0.0004 | -0.43 | 20/20 |
| bope − ours_v2_beta1 | 20 | -0.0116 ± 0.0018 | -0.70 | 20/20 |
| bope − pbo_eubo | 20 | -0.0119 ± 0.0014 | -0.72 | 20/20 |
| bope − pbo_v2_beta1 | 20 | -0.0092 ± 0.0008 | -0.56 | 20/20 |
| bope − sim_design_composite_v2_beta1 | 20 | -0.0121 ± 0.0022 | -0.74 | 20/20 |
| oracle − ours_v2_beta1 | 20 | -0.0044 ± 0.0017 | -0.27 | 11/20 |
| oracle − pbo_eubo | 20 | -0.0047 ± 0.0012 | -0.29 | 17/20 |
| oracle − pbo_v2_beta1 | 20 | -0.0020 ± 0.0007 | -0.12 | 15/20 |
| oracle − sim_design_composite_v2_beta1 | 20 | -0.0050 ± 0.0022 | -0.30 | 17/20 |
| ours_v2_beta1 − pbo_eubo | 20 | -0.0003 ± 0.0019 | -0.02 | 13/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | +0.0024 ± 0.0020 | +0.15 | 10/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0006 ± 0.0031 | -0.04 | 8/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | +0.0027 ± 0.0012 | +0.17 | 7/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | -0.0003 ± 0.0026 | -0.02 | 9/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0030 ± 0.0022 | -0.18 | 13/20 |

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
