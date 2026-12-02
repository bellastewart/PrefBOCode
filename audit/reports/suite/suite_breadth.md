# Audit report — /pscratch/sd/i/istewart/prefbo_runs/suite_breadth

Generated 2026-11-30 15:59 by `audit/audit.py` (audit seed 20261130). Logs: 3840 runs, 24 task(s). Code dir: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521_suite` (snapshot bdad7f6e3f9c). Wall time 663 s.

## Verdict: **FAIL**

| check | status | FAIL | CANNOT AUDIT | WARN | not checkable |
| --- | --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | FAIL | 666 | 0 | 50 | 0 |
| B. Simulated human (calibration, orientation, dependence, query quality) | WARN | 0 | 0 | 46 | 0 |
| C. Information access and budgets | WARN | 0 | 0 | 25 | 1 |
| D. Completeness, balance, mixtures | WARN | 0 | 0 | 2 | 1 |
| E. Model health | WARN | 0 | 0 | 81 | 3 |
| F. Determinism (reruns) | PASS | 0 | 0 | 0 | 0 |
| G. Statistics (independent recomputation) | WARN | 0 | 0 | 1 | 1 |
| H. Metamorphic tests on the code | NA | 0 | 0 | 0 | 1 |

## All FAIL findings

- **A** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: logged optimum is beaten: u_opt(log) = -0.0945364342 < -0.0898895296 found by design in RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s15.json (+ polish) (gap 0.00465 = 0.17 s); every regret of this task is too small by that amount
- **A** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: a design logged by oracle seed 0 has U = -0.0903805767 above the cached optimum -0.0945364342
- **A** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: a design logged by oracle seed 1 has U = -0.0932452448 above the cached optimum -0.0945364342
- **A** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: a design logged by oracle seed 10 has U = -0.0929810289 above the cached optimum -0.0945364342
- **A** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: a design logged by oracle seed 11 has U = -0.0921603879 above the cached optimum -0.0945364342
- **A** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: a design logged by oracle seed 12 has U = -0.0914779197 above the cached optimum -0.0945364342
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **A** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: 28 run(s) with regret below −0.0001 s — RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s0.json (-0.00416); RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s1.json (-0.00129); RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s10.json (-0.00156); RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s11.json (-0.00238); RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s12.json (-0.00306); RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s13.json (-0.00401)
- **A** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: reference levels written in the logs (`refs`: BOPE floor 0.28218, best corner 0.10581) DIFFER from the audit's (0.29125, 0.10642)
- **A** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: logged optimum is beaten: u_opt(log) = 1.32222499 < 1.33393997 found by design in RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s19.json (+ polish) (gap 0.0117 = 0.174 s); every regret of this task is too small by that amount
- **A** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: a design logged by oracle seed 0 has U = 1.33317812 above the cached optimum 1.32222499
- **A** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: a design logged by oracle seed 1 has U = 1.32709552 above the cached optimum 1.32222499
- **A** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: a design logged by oracle seed 10 has U = 1.32381621 above the cached optimum 1.32222499
- **A** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: a design logged by oracle seed 11 has U = 1.33096183 above the cached optimum 1.32222499
- **A** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: a design logged by oracle seed 13 has U = 1.32717781 above the cached optimum 1.32222499
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **A** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: 42 run(s) with regret below −0.0001 s — RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s0.json (-0.011); RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s1.json (-0.00487); RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s10.json (-0.00159); RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s11.json (-0.00874); RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s13.json (-0.00495); RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s14.json (-0.0105)
- **A** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: reference levels written in the logs (`refs`: BOPE floor 0.67765, best corner 0.26127) DIFFER from the audit's (0.70023, 0.26245)
- **A** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: logged optimum is beaten: u_opt(log) = 0.864105006 < 0.8750121 found by design in RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s12.json (+ polish) (gap 0.0109 = 0.181 s); every regret of this task is too small by that amount
- **A** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: a design logged by oracle seed 0 has U = 0.873153612 above the cached optimum 0.864105006
- **A** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: a design logged by oracle seed 1 has U = 0.87386412 above the cached optimum 0.864105006
- **A** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: a design logged by oracle seed 10 has U = 0.868477726 above the cached optimum 0.864105006
- **A** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: a design logged by oracle seed 11 has U = 0.870140833 above the cached optimum 0.864105006
- **A** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: a design logged by oracle seed 12 has U = 0.872895217 above the cached optimum 0.864105006
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **A** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: 27 run(s) with regret below −0.0001 s — RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s0.json (-0.00905); RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s1.json (-0.00976); RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s10.json (-0.00437); RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s11.json (-0.00604); RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s12.json (-0.00879); RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s15.json (-0.00816)
- **A** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: reference levels written in the logs (`refs`: BOPE floor 0.61755, best corner 0.25888) DIFFER from the audit's (0.59915, 0.26191)
- **A** RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100: logged optimum is beaten: u_opt(log) = 0.55251848 < 0.552846075 found by audit optimiser (lbfgs) (gap 0.000328 = 0.0133 s); every regret of this task is too small by that amount
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **A** RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100: reference levels written in the logs (`refs`: BOPE floor 0.24663, best corner 0.11358) DIFFER from the audit's (0.24696, 0.11391)

## A. Ground truth (U, regret, optimum, reference levels) — FAIL

- **FAIL** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: logged optimum is beaten: u_opt(log) = -0.0945364342 < -0.0898895296 found by design in RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s15.json (+ polish) (gap 0.00465 = 0.17 s); every regret of this task is too small by that amount
- **FAIL** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: a design logged by oracle seed 0 has U = -0.0903805767 above the cached optimum -0.0945364342
- **FAIL** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: a design logged by oracle seed 1 has U = -0.0932452448 above the cached optimum -0.0945364342
- **FAIL** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: a design logged by oracle seed 10 has U = -0.0929810289 above the cached optimum -0.0945364342
- **FAIL** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: a design logged by oracle seed 11 has U = -0.0921603879 above the cached optimum -0.0945364342
- **FAIL** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: a design logged by oracle seed 12 has U = -0.0914779197 above the cached optimum -0.0945364342
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1_exacth__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_eubo__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v2_beta1_exacth__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.00465 (0.17 s)
- **FAIL** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: 28 run(s) with regret below −0.0001 s
  - RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s0.json (-0.00416); RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s1.json (-0.00129); RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s10.json (-0.00156); RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s11.json (-0.00238); RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s12.json (-0.00306); RE35_chebyshev_bump_lam1.09_dnat_711ec4__oracle__b100__s13.json (-0.00401)
- **FAIL** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: reference levels written in the logs (`refs`: BOPE floor 0.28218, best corner 0.10581) DIFFER from the audit's (0.29125, 0.10642)
- **FAIL** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: logged optimum is beaten: u_opt(log) = 1.32222499 < 1.33393997 found by design in RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s19.json (+ polish) (gap 0.0117 = 0.174 s); every regret of this task is too small by that amount
- **FAIL** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: a design logged by oracle seed 0 has U = 1.33317812 above the cached optimum 1.32222499
- **FAIL** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: a design logged by oracle seed 1 has U = 1.32709552 above the cached optimum 1.32222499
- **FAIL** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: a design logged by oracle seed 10 has U = 1.32381621 above the cached optimum 1.32222499
- **FAIL** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: a design logged by oracle seed 11 has U = 1.33096183 above the cached optimum 1.32222499
- **FAIL** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: a design logged by oracle seed 13 has U = 1.32717781 above the cached optimum 1.32222499
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__bope__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v2_beta1_exacth__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_eubo__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v2_beta1__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v2_beta1_exacth__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0117 (0.174 s)
- **FAIL** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: 42 run(s) with regret below −0.0001 s
  - RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s0.json (-0.011); RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s1.json (-0.00487); RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s10.json (-0.00159); RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s11.json (-0.00874); RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s13.json (-0.00495); RE35_priority_bump_lam0.964_dnat_40bff6__oracle__b100__s14.json (-0.0105)
- **FAIL** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: reference levels written in the logs (`refs`: BOPE floor 0.67765, best corner 0.26127) DIFFER from the audit's (0.70023, 0.26245)
- **FAIL** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: logged optimum is beaten: u_opt(log) = 0.864105006 < 0.8750121 found by design in RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s12.json (+ polish) (gap 0.0109 = 0.181 s); every regret of this task is too small by that amount
- **FAIL** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: a design logged by oracle seed 0 has U = 0.873153612 above the cached optimum 0.864105006
- **FAIL** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: a design logged by oracle seed 1 has U = 0.87386412 above the cached optimum 0.864105006
- **FAIL** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: a design logged by oracle seed 10 has U = 0.868477726 above the cached optimum 0.864105006
- **FAIL** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: a design logged by oracle seed 11 has U = 0.870140833 above the cached optimum 0.864105006
- **FAIL** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: a design logged by oracle seed 12 has U = 0.872895217 above the cached optimum 0.864105006
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__bope__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v2_beta1_exacth__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_eubo__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v2_beta1__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v2_beta1_exacth__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0109 (0.181 s)
- **FAIL** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: 27 run(s) with regret below −0.0001 s
  - RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s0.json (-0.00905); RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s1.json (-0.00976); RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s10.json (-0.00437); RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s11.json (-0.00604); RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s12.json (-0.00879); RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__oracle__b100__s15.json (-0.00816)
- **FAIL** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: reference levels written in the logs (`refs`: BOPE floor 0.61755, best corner 0.25888) DIFFER from the audit's (0.59915, 0.26191)
- **FAIL** RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100: logged optimum is beaten: u_opt(log) = 0.55251848 < 0.552846075 found by audit optimiser (lbfgs) (gap 0.000328 = 0.0133 s); every regret of this task is too small by that amount
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__bope__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__oracle__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__ours_v2_beta1_exacth__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_eubo__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__pbo_v2_beta1__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42_chebyshev_held_back_lam2.73_dnat_6a6072__sim_design_composite_v2_beta1_exacth__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.000328 (0.0133 s)
- **FAIL** RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100: reference levels written in the logs (`refs`: BOPE floor 0.24663, best corner 0.11358) DIFFER from the audit's (0.24696, 0.11391)
- **WARN** RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100: trivial design nearly optimal — the cube centre has regret 0.44 s (< 1 s): a method can score well on this task without learning anything
- **WARN** RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100: 6 method(s) do not beat a trivial reference level in mean final regret (best corner 0.2702, centre 0.0120, BOPE floor 0.2702)
  - bope (0.2662, n = 20): centre, best of 60 random; ours_v2_beta1_exacth (0.0101, n = 20): best of 197 random; pbo_eubo (0.0197, n = 20): centre, best of 200 random; pbo_v2_beta1 (0.0110, n = 20): best of 200 random; sim_design_composite_v2_beta1 (0.0084, n = 20): best of 221 random; sim_design_composite_v2_beta1_exacth (0.0099, n = 20): best of 200 random
- **WARN** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: boundary optimum — 0/7 coordinates of x* on a bound; best cube corner has regret 3.9 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1064, centre 0.2033, BOPE floor 0.2912)
  - bope (0.2895, n = 20): centre, best of 66 random, best corner
- **WARN** RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.4351, centre 0.5151, BOPE floor 0.7810)
  - bope (0.7810, n = 20): centre, best of 60 random, best corner
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100: near-deterministic human — sd(U)/s = 12.1, range(U)/s = 89, random pairs answered against the true order 3.4 % of the time; latent variance 146 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1671, centre 0.0546, BOPE floor 0.0941)
  - bope (0.0941, n = 20): centre, best of 58 random
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100: near-deterministic human — sd(U)/s = 11.8, range(U)/s = 76, random pairs answered against the true order 3.4 % of the time; latent variance 139 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.3270, centre 0.4397, BOPE floor 0.3270)
  - bope (0.3197, n = 20): best of 62 random
- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100: near-deterministic human — sd(U)/s = 21.6, range(U)/s = 128, random pairs answered against the true order 1.9 % of the time; latent variance 467 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.3306, centre 0.2027, BOPE floor 0.1644)
  - bope (0.1586, n = 20): best of 60 random
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100: near-deterministic human — sd(U)/s = 15.5, range(U)/s = 96, random pairs answered against the true order 2.6 % of the time; latent variance 241 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1916, centre 0.1517, BOPE floor 0.1253)
  - bope (0.1235, n = 20): best of 66 random
- **WARN** RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100: 2 method(s) do not beat a trivial reference level in mean final regret (best corner 0.6102, centre 0.1065, BOPE floor 0.7508)
  - bope (0.7342, n = 20): centre, best of 60 random, best corner; sim_design_composite_v2_beta1 (0.0349, n = 20): best of 225 random
- **WARN** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: boundary optimum — 0/7 coordinates of x* on a bound; best cube corner has regret 3.9 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: near-deterministic human — sd(U)/s = 8.3, range(U)/s = 45, random pairs answered against the true order 4.7 % of the time; latent variance 70 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.2625, centre 0.5939, BOPE floor 0.7002)
  - bope (0.7110, n = 20): centre, best of 66 random, best corner
- **WARN** RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100: boundary optimum — 4/7 coordinates of x* on a bound; best cube corner has regret 5.1 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.3759, centre 0.6175, BOPE floor 0.7359)
  - bope (0.7472, n = 20): centre, best of 66 random, best corner
- **WARN** RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100: 4 method(s) do not beat a trivial reference level in mean final regret (best corner 1.2513, centre 0.7386, BOPE floor 1.6249)
  - bope (1.5454, n = 20): centre, best of 58 random, best corner; ours_v2_beta1_exacth (0.0483, n = 20): best of 191 random; pbo_eubo (0.0924, n = 20): best of 200 random; sim_design_composite_v2_beta1_exacth (0.0615, n = 20): best of 200 random
- **WARN** RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100: near-deterministic human — sd(U)/s = 16.3, range(U)/s = 93, random pairs answered against the true order 2.5 % of the time; latent variance 266 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.6432, centre 0.7628, BOPE floor 0.6414)
  - bope (0.6429, n = 20): best of 60 random
- **WARN** RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100: boundary optimum — 3/6 coordinates of x* on a bound; best cube corner has regret 6.4 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 1.2250, centre 1.7657, BOPE floor 1.9104)
  - bope (2.2408, n = 20): centre, best of 64 random, best corner
- **WARN** RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100: near-deterministic human — sd(U)/s = 12.2, range(U)/s = 77, random pairs answered against the true order 3.3 % of the time; latent variance 149 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 1.0488, centre 1.3730, BOPE floor 0.9731)
  - bope (1.8125, n = 20): centre, best of 62 random, best corner
- **WARN** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: boundary optimum — 0/7 coordinates of x* on a bound; best cube corner has regret 4.3 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: near-deterministic human — sd(U)/s = 16.3, range(U)/s = 84, random pairs answered against the true order 2.9 % of the time; latent variance 265 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: 2 method(s) do not beat a trivial reference level in mean final regret (best corner 0.2619, centre 0.4645, BOPE floor 0.5992)
  - bope (0.6401, n = 20): centre, best of 66 random, best corner; pbo_eubo (0.0968, n = 20): best of 200 random
- **WARN** RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100: trivial design nearly optimal — the cube centre has regret 0.44 s (< 1 s): a method can score well on this task without learning anything
- **WARN** RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100: 7 method(s) do not beat a trivial reference level in mean final regret (best corner 0.6601, centre 0.0307, BOPE floor 0.6942)
  - bope (0.4975, n = 20): centre, best of 60 random; ours_v2_beta1 (0.0263, n = 20): best of 219 random; ours_v2_beta1_exacth (0.0280, n = 20): best of 197 random; pbo_eubo (0.0479, n = 20): centre, best of 200 random; pbo_v2_beta1 (0.0480, n = 20): centre, best of 200 random; sim_design_composite_v2_beta1 (0.0259, n = 20): best of 224 random; sim_design_composite_v2_beta1_exacth (0.0246, n = 20): best of 200 random
- **WARN** RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100: boundary optimum — 2/5 coordinates of x* on a bound; best cube corner has regret 4.2 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100: near-deterministic human — sd(U)/s = 11.3, range(U)/s = 54, random pairs answered against the true order 3.4 % of the time; latent variance 129 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.4052, centre 1.5468, BOPE floor 0.9674)
  - bope (0.8557, n = 20): best of 62 random, best corner
- **WARN** RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100: near-deterministic human — sd(U)/s = 14.3, range(U)/s = 90, random pairs answered against the true order 2.9 % of the time; latent variance 204 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 1.1637, centre 2.0080, BOPE floor 1.1364)
  - bope (0.7261, n = 20): best of 66 random
- **WARN** RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100: near-deterministic human — sd(U)/s = 13.4, range(U)/s = 112, random pairs answered against the true order 3.0 % of the time; latent variance 180 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 4.3795, centre 1.2841, BOPE floor 1.9788)
  - bope (1.5907, n = 20): centre, best of 58 random
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100: boundary optimum — 3/6 coordinates of x* on a bound; best cube corner has regret 15.9 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100: near-deterministic human — sd(U)/s = 16.8, range(U)/s = 114, random pairs answered against the true order 2.4 % of the time; latent variance 283 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 1.8462, centre 1.6705, BOPE floor 1.1605)
  - bope (3.3716, n = 20): centre, best of 64 random, best corner
- **WARN** RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100: near-deterministic human — sd(U)/s = 20.2, range(U)/s = 109, random pairs answered against the true order 2.0 % of the time; latent variance 407 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 1.0898, centre 0.8049, BOPE floor 0.6811)
  - bope (0.6712, n = 20): best of 60 random
- **WARN** RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100: boundary optimum — 2/6 coordinates of x* on a bound; best cube corner has regret 4.6 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1139, centre 0.3190, BOPE floor 0.2470)
  - bope (0.2240, n = 20): best of 64 random, best corner
- **WARN** RE42/priority/held_back/lam=1.82/native/err=0.3/b100: boundary optimum — 4/6 coordinates of x* on a bound; best cube corner has regret 3.9 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE42/priority/held_back/lam=1.82/native/err=0.3/b100: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.7428, centre 1.9220, BOPE floor 1.9141)
  - bope (1.7799, n = 20): best of 64 random, best corner
- **WARN** RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100: boundary optimum — 4/6 coordinates of x* on a bound; best cube corner has regret 8.2 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100: near-deterministic human — sd(U)/s = 14.9, range(U)/s = 93, random pairs answered against the true order 2.8 % of the time; latent variance 222 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.9496, centre 1.9139, BOPE floor 1.1618)
  - bope (2.4185, n = 20): centre, best of 64 random, best corner
- **INFO** recomputed: U at 38400 recommendations (max |diff| 3.8e-13), 38400 regrets (max 1.2e-02), 57731 simulation outputs (max 2.2e-15), 53920 oracle values (max 2.7e-10)
- PASS × 264 (e.g. RE21: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00))

**Reference levels per task (regret in U units and in noise scales s; all from the audit's own optimum)**

| task | s | sd(U)/s | BT error, random pairs | x* coords on bound | BOPE floor | best corner | centre |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | 0.02696 | 3.2 | 12.5 % | 0/4 | 0.2702 (10.0 s) | 0.2702 (10.0 s) | 0.0120 (0 s) |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | 0.02740 | 7.2 | 5.3 % | 0/7 | 0.2912 (10.6 s) | 0.1064 (3.9 s) | 0.2033 (7 s) |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | 0.07800 | 6.6 | 6.0 % | 1/4 | 0.7810 (10.0 s) | 0.4351 (5.6 s) | 0.5151 (7 s) |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | 0.00940 | 12.1 | 3.4 % | 0/3 | 0.0941 (10.0 s) | 0.1671 (17.8 s) | 0.0546 (6 s) |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | 0.03279 | 11.8 | 3.4 % | 2/5 | 0.3270 (10.0 s) | 0.3270 (10.0 s) | 0.4397 (13 s) |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | 0.01644 | 21.6 | 1.9 % | 1/4 | 0.1644 (10.0 s) | 0.3306 (20.1 s) | 0.2027 (12 s) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | 0.01254 | 15.5 | 2.6 % | 2/7 | 0.1253 (10.0 s) | 0.1916 (15.3 s) | 0.1517 (12 s) |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | 0.07527 | 3.3 | 12.1 % | 1/4 | 0.7508 (10.0 s) | 0.6102 (8.1 s) | 0.1065 (1 s) |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | 0.06733 | 8.3 | 4.7 % | 0/7 | 0.7002 (10.4 s) | 0.2625 (3.9 s) | 0.5939 (9 s) |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | 0.07374 | 6.9 | 5.6 % | 4/7 | 0.7359 (10.0 s) | 0.3759 (5.1 s) | 0.6175 (8 s) |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | 0.16234 | 6.5 | 6.0 % | 0/3 | 1.6249 (10.0 s) | 1.2513 (7.7 s) | 0.7386 (5 s) |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | 0.06421 | 16.3 | 2.5 % | 0/4 | 0.6414 (10.0 s) | 0.6432 (10.0 s) | 0.7628 (12 s) |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | 0.19072 | 4.8 | 8.2 % | 3/6 | 1.9104 (10.0 s) | 1.2250 (6.4 s) | 1.7657 (9 s) |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | 0.09746 | 12.2 | 3.3 % | 2/5 | 0.9731 (10.0 s) | 1.0488 (10.8 s) | 1.3730 (14 s) |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | 0.06022 | 16.3 | 2.9 % | 0/7 | 0.5992 (9.9 s) | 0.2619 (4.3 s) | 0.4645 (8 s) |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | 0.06921 | 7.7 | 10.3 % | 0/4 | 0.6942 (10.0 s) | 0.6601 (9.5 s) | 0.0307 (0 s) |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | 0.09662 | 11.3 | 3.4 % | 2/5 | 0.9674 (10.0 s) | 0.4052 (4.2 s) | 1.5468 (16 s) |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | 0.11375 | 14.3 | 2.9 % | 2/7 | 1.1364 (10.0 s) | 1.1637 (10.2 s) | 2.0080 (18 s) |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | 0.19729 | 13.4 | 3.0 % | 0/3 | 1.9788 (10.0 s) | 4.3795 (22.2 s) | 1.2841 (7 s) |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | 0.11597 | 16.8 | 2.4 % | 3/6 | 1.1605 (10.0 s) | 1.8462 (15.9 s) | 1.6705 (14 s) |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | 0.06797 | 20.2 | 2.0 % | 1/4 | 0.6811 (10.0 s) | 1.0898 (16.0 s) | 0.8049 (12 s) |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | 0.02462 | 6.9 | 5.6 % | 2/6 | 0.2470 (10.0 s) | 0.1139 (4.6 s) | 0.3190 (13 s) |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | 0.19072 | 3.1 | 12.0 % | 4/6 | 1.9141 (10.0 s) | 0.7428 (3.9 s) | 1.9220 (10 s) |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | 0.11597 | 14.9 | 2.8 % | 4/6 | 1.1618 (10.0 s) | 0.9496 (8.2 s) | 1.9139 (17 s) |

**Methods against the reference levels (design count N = N_S + 2 N_D; 'seeds below' = seeds whose final regret is below the level)**

| task | method | seeds | mean final regret | N | E[best of N random] | seeds below best corner | seeds below BOPE floor | levels NOT beaten in mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | bope | 20 | 0.2662 | 60 | 0.0158 | 1/20 | 1/20 | centre, best of 60 random |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | oracle | 20 | 0.0001 | 110 | 0.0116 | 20/20 | 20/20 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0.0062 | 218 | 0.0082 | 20/20 | 20/20 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0101 | 197 | 0.0086 | 20/20 | 20/20 | best of 197 random |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_eubo | 20 | 0.0197 | 200 | 0.0086 | 20/20 | 20/20 | centre, best of 200 random |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0110 | 200 | 0.0086 | 20/20 | 20/20 | best of 200 random |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0.0084 | 221 | 0.0081 | 20/20 | 20/20 | best of 221 random |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0099 | 200 | 0.0086 | 20/20 | 20/20 | best of 200 random |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | bope | 20 | 0.2895 | 66 | 0.0626 | 0/20 | 4/20 | centre, best of 66 random, best corner |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | oracle | 20 | 0.0026 | 116 | 0.0514 | 20/20 | 20/20 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0.0212 | 219 | 0.0420 | 20/20 | 20/20 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0234 | 190 | 0.0439 | 20/20 | 20/20 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_eubo | 20 | 0.0287 | 200 | 0.0432 | 20/20 | 20/20 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0206 | 200 | 0.0432 | 20/20 | 20/20 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0.0242 | 230 | 0.0414 | 20/20 | 20/20 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0185 | 200 | 0.0432 | 20/20 | 20/20 | – |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | bope | 20 | 0.7810 | 60 | 0.1303 | 0/20 | 0/20 | centre, best of 60 random, best corner |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | oracle | 20 | 8.8e-05 | 110 | 0.1001 | 20/20 | 20/20 | – |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0.0230 | 220 | 0.0744 | 20/20 | 20/20 | – |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0235 | 193 | 0.0786 | 20/20 | 20/20 | – |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | pbo_eubo | 20 | 0.0489 | 200 | 0.0774 | 20/20 | 20/20 | – |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0219 | 200 | 0.0774 | 20/20 | 20/20 | – |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0.0184 | 229 | 0.0731 | 20/20 | 20/20 | – |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0254 | 200 | 0.0774 | 20/20 | 20/20 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | bope | 20 | 0.0941 | 58 | 0.0110 | 20/20 | 10/20 | centre, best of 58 random |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | oracle | 20 | 3.0e-05 | 108 | 0.0074 | 20/20 | 20/20 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0.0007 | 219 | 0.0046 | 20/20 | 20/20 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0027 | 197 | 0.0050 | 20/20 | 20/20 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_eubo | 20 | 0.0043 | 200 | 0.0049 | 20/20 | 20/20 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0008 | 200 | 0.0049 | 20/20 | 20/20 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0.0015 | 219 | 0.0046 | 20/20 | 20/20 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0013 | 200 | 0.0049 | 20/20 | 20/20 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | bope | 20 | 0.3197 | 62 | 0.1616 | 2/20 | 2/20 | best of 62 random |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | oracle | 20 | 0.0001 | 112 | 0.1348 | 20/20 | 20/20 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0.0070 | 229 | 0.1094 | 20/20 | 20/20 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0115 | 191 | 0.1153 | 20/20 | 20/20 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_eubo | 20 | 0.0335 | 200 | 0.1138 | 20/20 | 20/20 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0032 | 200 | 0.1138 | 20/20 | 20/20 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0.0085 | 241 | 0.1079 | 20/20 | 20/20 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0057 | 200 | 0.1138 | 20/20 | 20/20 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | bope | 20 | 0.1586 | 60 | 0.0419 | 20/20 | 9/20 | best of 60 random |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | oracle | 20 | 8.6e-05 | 110 | 0.0303 | 20/20 | 20/20 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0.0045 | 219 | 0.0215 | 20/20 | 20/20 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0044 | 186 | 0.0233 | 20/20 | 20/20 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | pbo_eubo | 20 | 0.0150 | 200 | 0.0224 | 20/20 | 20/20 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0019 | 200 | 0.0224 | 20/20 | 20/20 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0.0039 | 224 | 0.0212 | 20/20 | 20/20 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0051 | 200 | 0.0224 | 20/20 | 20/20 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | bope | 20 | 0.1235 | 66 | 0.0682 | 20/20 | 15/20 | best of 66 random |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | oracle | 20 | 0.0002 | 116 | 0.0586 | 20/20 | 20/20 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0.0132 | 220 | 0.0498 | 20/20 | 20/20 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0107 | 194 | 0.0514 | 20/20 | 20/20 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_eubo | 20 | 0.0190 | 200 | 0.0510 | 20/20 | 20/20 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0079 | 200 | 0.0510 | 20/20 | 20/20 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0.0088 | 234 | 0.0491 | 20/20 | 20/20 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0055 | 200 | 0.0510 | 20/20 | 20/20 | – |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | bope | 20 | 0.7342 | 60 | 0.0554 | 1/20 | 1/20 | centre, best of 60 random, best corner |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | oracle | 20 | 0.0001 | 110 | 0.0424 | 20/20 | 20/20 | – |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0.0241 | 220 | 0.0312 | 20/20 | 20/20 | – |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0182 | 196 | 0.0328 | 20/20 | 20/20 | – |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | pbo_eubo | 20 | 0.0284 | 200 | 0.0325 | 20/20 | 20/20 | – |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0226 | 200 | 0.0325 | 20/20 | 20/20 | – |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0.0349 | 225 | 0.0309 | 20/20 | 20/20 | best of 225 random |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0157 | 200 | 0.0325 | 20/20 | 20/20 | – |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | bope | 20 | 0.7110 | 66 | 0.1571 | 0/20 | 0/20 | centre, best of 66 random, best corner |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | oracle | 20 | 0.0056 | 116 | 0.1303 | 20/20 | 20/20 | – |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0.0638 | 221 | 0.1068 | 20/20 | 20/20 | – |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0310 | 191 | 0.1116 | 20/20 | 20/20 | – |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | pbo_eubo | 20 | 0.0891 | 200 | 0.1100 | 20/20 | 20/20 | – |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0543 | 200 | 0.1100 | 20/20 | 20/20 | – |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0.0480 | 234 | 0.1050 | 20/20 | 20/20 | – |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0334 | 200 | 0.1100 | 20/20 | 20/20 | – |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | bope | 20 | 0.7472 | 66 | 0.2166 | 0/20 | 0/20 | centre, best of 66 random, best corner |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | oracle | 20 | 0.0002 | 116 | 0.1889 | 20/20 | 20/20 | – |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0.0604 | 218 | 0.1633 | 20/20 | 20/20 | – |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0663 | 193 | 0.1679 | 20/20 | 20/20 | – |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | pbo_eubo | 20 | 0.1191 | 200 | 0.1665 | 20/20 | 20/20 | – |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0339 | 200 | 0.1665 | 20/20 | 20/20 | – |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0.0493 | 232 | 0.1610 | 20/20 | 20/20 | – |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0618 | 200 | 0.1665 | 20/20 | 20/20 | – |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | bope | 20 | 1.5454 | 58 | 0.1033 | 1/20 | 14/20 | centre, best of 58 random, best corner |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | oracle | 20 | 0.0003 | 108 | 0.0683 | 20/20 | 20/20 | – |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0.0322 | 215 | 0.0435 | 20/20 | 20/20 | – |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0483 | 191 | 0.0470 | 20/20 | 20/20 | best of 191 random |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | pbo_eubo | 20 | 0.0924 | 200 | 0.0456 | 20/20 | 20/20 | best of 200 random |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0262 | 200 | 0.0456 | 20/20 | 20/20 | – |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0.0398 | 225 | 0.0423 | 20/20 | 20/20 | – |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0615 | 200 | 0.0456 | 20/20 | 20/20 | best of 200 random |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | bope | 20 | 0.6429 | 60 | 0.0919 | 11/20 | 0/20 | best of 60 random |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | oracle | 20 | 0.0002 | 110 | 0.0646 | 20/20 | 20/20 | – |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0.0090 | 221 | 0.0439 | 20/20 | 20/20 | – |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0116 | 192 | 0.0473 | 20/20 | 20/20 | – |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | pbo_eubo | 20 | 0.0379 | 200 | 0.0463 | 20/20 | 20/20 | – |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0044 | 200 | 0.0463 | 20/20 | 20/20 | – |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0.0168 | 221 | 0.0439 | 20/20 | 20/20 | – |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0149 | 200 | 0.0463 | 20/20 | 20/20 | – |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | bope | 20 | 2.2408 | 64 | 0.8684 | 3/20 | 5/20 | centre, best of 64 random, best corner |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | oracle | 20 | 0.0036 | 114 | 0.7399 | 20/20 | 20/20 | – |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0.0819 | 228 | 0.6080 | 20/20 | 20/20 | – |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0680 | 192 | 0.6385 | 20/20 | 20/20 | – |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | pbo_eubo | 20 | 0.2017 | 200 | 0.6311 | 20/20 | 20/20 | – |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0698 | 200 | 0.6311 | 20/20 | 20/20 | – |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0.0868 | 244 | 0.5964 | 20/20 | 20/20 | – |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0885 | 200 | 0.6311 | 20/20 | 20/20 | – |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | bope | 20 | 1.8125 | 62 | 0.4908 | 4/20 | 4/20 | centre, best of 62 random, best corner |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | oracle | 20 | 0.0002 | 112 | 0.4105 | 20/20 | 20/20 | – |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0.0160 | 222 | 0.3372 | 20/20 | 20/20 | – |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0234 | 193 | 0.3508 | 20/20 | 20/20 | – |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | pbo_eubo | 20 | 0.0451 | 200 | 0.3473 | 20/20 | 20/20 | – |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0122 | 200 | 0.3473 | 20/20 | 20/20 | – |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0.0207 | 235 | 0.3318 | 20/20 | 20/20 | – |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0191 | 200 | 0.3473 | 20/20 | 20/20 | – |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | bope | 20 | 0.6401 | 66 | 0.1146 | 0/20 | 0/20 | centre, best of 66 random, best corner |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | oracle | 20 | 0.0063 | 116 | 0.0928 | 20/20 | 20/20 | – |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0.0645 | 217 | 0.0747 | 20/20 | 20/20 | – |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0389 | 189 | 0.0783 | 20/20 | 20/20 | – |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | pbo_eubo | 20 | 0.0968 | 200 | 0.0768 | 20/20 | 20/20 | best of 200 random |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0500 | 200 | 0.0768 | 20/20 | 20/20 | – |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0.0574 | 226 | 0.0737 | 20/20 | 20/20 | – |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0377 | 200 | 0.0768 | 20/20 | 20/20 | – |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | bope | 20 | 0.4975 | 60 | 0.0425 | 12/20 | 13/20 | centre, best of 60 random |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | oracle | 20 | 0.0012 | 110 | 0.0316 | 20/20 | 20/20 | – |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0.0263 | 219 | 0.0224 | 20/20 | 20/20 | best of 219 random |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0280 | 197 | 0.0237 | 20/20 | 20/20 | best of 197 random |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | pbo_eubo | 20 | 0.0479 | 200 | 0.0235 | 20/20 | 20/20 | centre, best of 200 random |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0480 | 200 | 0.0235 | 20/20 | 20/20 | centre, best of 200 random |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0.0259 | 224 | 0.0222 | 20/20 | 20/20 | best of 224 random |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0246 | 200 | 0.0235 | 20/20 | 20/20 | best of 200 random |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | bope | 20 | 0.8557 | 62 | 0.2902 | 1/20 | 7/20 | best of 62 random, best corner |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | oracle | 20 | 0.0001 | 112 | 0.2375 | 20/20 | 20/20 | – |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0.0396 | 223 | 0.1905 | 20/20 | 20/20 | – |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0296 | 193 | 0.1994 | 20/20 | 20/20 | – |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | pbo_eubo | 20 | 0.0922 | 200 | 0.1971 | 20/20 | 20/20 | – |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0210 | 200 | 0.1971 | 20/20 | 20/20 | – |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0.0317 | 234 | 0.1876 | 20/20 | 20/20 | – |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0365 | 200 | 0.1971 | 20/20 | 20/20 | – |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | bope | 20 | 0.7261 | 66 | 0.6317 | 19/20 | 19/20 | best of 66 random |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | oracle | 20 | 0.0042 | 116 | 0.5085 | 20/20 | 20/20 | – |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0.0793 | 224 | 0.3999 | 20/20 | 20/20 | – |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0866 | 192 | 0.4224 | 20/20 | 20/20 | – |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | pbo_eubo | 20 | 0.1682 | 200 | 0.4163 | 20/20 | 20/20 | – |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0914 | 200 | 0.4163 | 20/20 | 20/20 | – |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0.0842 | 225 | 0.3992 | 20/20 | 20/20 | – |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.1113 | 200 | 0.4163 | 20/20 | 20/20 | – |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | bope | 20 | 1.5907 | 58 | 0.2561 | 20/20 | 15/20 | centre, best of 58 random |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | oracle | 20 | 0.0020 | 108 | 0.1709 | 20/20 | 20/20 | – |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0.0263 | 208 | 0.1117 | 20/20 | 20/20 | – |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0277 | 199 | 0.1150 | 20/20 | 20/20 | – |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | pbo_eubo | 20 | 0.0803 | 200 | 0.1146 | 20/20 | 20/20 | – |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0247 | 200 | 0.1146 | 20/20 | 20/20 | – |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0.0249 | 222 | 0.1071 | 20/20 | 20/20 | – |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0198 | 200 | 0.1146 | 20/20 | 20/20 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | bope | 20 | 3.3716 | 64 | 0.7592 | 5/20 | 4/20 | centre, best of 64 random, best corner |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | oracle | 20 | 0.0007 | 114 | 0.6619 | 20/20 | 20/20 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0.0412 | 225 | 0.5661 | 20/20 | 20/20 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0560 | 191 | 0.5878 | 20/20 | 20/20 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_eubo | 20 | 0.1402 | 200 | 0.5816 | 20/20 | 20/20 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0457 | 200 | 0.5816 | 20/20 | 20/20 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0.0748 | 233 | 0.5616 | 20/20 | 20/20 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0315 | 200 | 0.5816 | 20/20 | 20/20 | – |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | bope | 20 | 0.6712 | 60 | 0.1771 | 19/20 | 13/20 | best of 60 random |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | oracle | 20 | 0.0004 | 110 | 0.1287 | 20/20 | 20/20 | – |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0.0160 | 218 | 0.0915 | 20/20 | 20/20 | – |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0137 | 195 | 0.0966 | 20/20 | 20/20 | – |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | pbo_eubo | 20 | 0.0584 | 200 | 0.0954 | 20/20 | 20/20 | – |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0150 | 200 | 0.0954 | 20/20 | 20/20 | – |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0.0147 | 225 | 0.0901 | 20/20 | 20/20 | – |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0105 | 200 | 0.0954 | 20/20 | 20/20 | – |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | bope | 20 | 0.2240 | 64 | 0.1124 | 0/20 | 15/20 | best of 64 random, best corner |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | oracle | 20 | 0.0042 | 114 | 0.0942 | 20/20 | 20/20 | – |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0.0158 | 229 | 0.0757 | 20/20 | 20/20 | – |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0143 | 186 | 0.0808 | 20/20 | 20/20 | – |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | pbo_eubo | 20 | 0.0409 | 200 | 0.0790 | 20/20 | 20/20 | – |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0172 | 200 | 0.0790 | 20/20 | 20/20 | – |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0.0129 | 235 | 0.0751 | 20/20 | 20/20 | – |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0134 | 200 | 0.0790 | 20/20 | 20/20 | – |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | bope | 20 | 1.7799 | 64 | 0.8628 | 1/20 | 8/20 | best of 64 random, best corner |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | oracle | 20 | 0.0489 | 114 | 0.7467 | 20/20 | 20/20 | – |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0.1685 | 230 | 0.6260 | 20/20 | 20/20 | – |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.1593 | 192 | 0.6550 | 20/20 | 20/20 | – |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | pbo_eubo | 20 | 0.2834 | 200 | 0.6483 | 20/20 | 20/20 | – |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.1604 | 200 | 0.6483 | 20/20 | 20/20 | – |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0.1863 | 242 | 0.6181 | 20/20 | 20/20 | – |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.1647 | 200 | 0.6483 | 20/20 | 20/20 | – |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | bope | 20 | 2.4185 | 64 | 0.6937 | 3/20 | 4/20 | centre, best of 64 random, best corner |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | oracle | 20 | 0.0277 | 114 | 0.6077 | 20/20 | 20/20 | – |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0.1171 | 228 | 0.5188 | 20/20 | 20/20 | – |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.1188 | 196 | 0.5372 | 20/20 | 20/20 | – |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | pbo_eubo | 20 | 0.2769 | 200 | 0.5347 | 20/20 | 20/20 | – |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.1193 | 200 | 0.5347 | 20/20 | 20/20 | – |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0.1341 | 237 | 0.5142 | 20/20 | 20/20 | – |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.1326 | 200 | 0.5347 | 20/20 | 20/20 | – |

## B. Simulated human (calibration, orientation, dependence, query quality) — WARN

- **WARN** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: ours_v2_beta1_exacth [O] 9.4 % near-duplicate pairs (max-norm distance < 0.001); PairwiseGP merges points closer than 1e-4
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100: sim_design_composite_v2_beta1 [D] 22 % of pairs repeat an earlier pair of the same run
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100: sim_design_composite_v2_beta1_exacth [D] 21 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100: ours_v2_beta1_exacth [O] 2.9 % near-duplicate pairs (max-norm distance < 0.001); PairwiseGP merges points closer than 1e-4
- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100: sim_design_composite_v2_beta1 [D] 21 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100: sim_design_composite_v2_beta1_exacth [D] 21 % of pairs repeat an earlier pair of the same run
- **WARN** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: ours_v2_beta1_exacth [D] 0.9 % near-duplicate pairs (max-norm distance < 0.001); PairwiseGP merges points closer than 1e-4
- **WARN** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: ours_v2_beta1_exacth [O] 3.5 % near-duplicate pairs (max-norm distance < 0.001); PairwiseGP merges points closer than 1e-4
- **WARN** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: sim_design_composite_v2_beta1_exacth [D] 0.2 % near-duplicate pairs (max-norm distance < 0.001); PairwiseGP merges points closer than 1e-4
- **WARN** RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100: sim_design_composite_v2_beta1 [D] 20 % of pairs repeat an earlier pair of the same run
- **WARN** RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100: ours_v2_beta1_exacth [D] 20 % of pairs repeat an earlier pair of the same run
- **WARN** RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100: sim_design_composite_v2_beta1 [D] 24 % of pairs repeat an earlier pair of the same run
- **WARN** RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100: sim_design_composite_v2_beta1_exacth [D] 22 % of pairs repeat an earlier pair of the same run
- **WARN** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: ours_v2_beta1_exacth [D] 0.2 % near-duplicate pairs (max-norm distance < 0.001); PairwiseGP merges points closer than 1e-4
- **WARN** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: ours_v2_beta1_exacth [O] 16.2 % near-duplicate pairs (max-norm distance < 0.001); PairwiseGP merges points closer than 1e-4
- **WARN** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: sim_design_composite_v2_beta1_exacth [D] 0.9 % near-duplicate pairs (max-norm distance < 0.001); PairwiseGP merges points closer than 1e-4
- **WARN** RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100: ours_v2_beta1_exacth [O] 2.7 % near-duplicate pairs (max-norm distance < 0.001); PairwiseGP merges points closer than 1e-4
- **WARN** RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100: ours_v2_beta1 [O] 28 % of pairs repeat an earlier pair of the same run
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100: sim_design_composite_v2_beta1_exacth [D] 22 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100: ours_v2_beta1 [O] 41 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100: sim_design_composite_v2_beta1 [D] 22 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100: sim_design_composite_v2_beta1_exacth [D] 22 % of pairs repeat an earlier pair of the same run
- **WARN** RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 88 % (median |gap| 16.9 s); ours_v2_beta1 [O] 62 % (median |gap| 7.4 s); ours_v2_beta1_exacth [O] 82 % (median |gap| 10.2 s)
- **WARN** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: for 4 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 93 % (median |gap| 18.8 s); ours_v2_beta1 [O] 88 % (median |gap| 10.3 s); ours_v2_beta1_exacth [O] 73 % (median |gap| 9.4 s); pbo_eubo [D] 57 % (median |gap| 6.0 s)
- **WARN** RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100: for 4 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 93 % (median |gap| 16.4 s); ours_v2_beta1 [O] 98 % (median |gap| 7.3 s); ours_v2_beta1_exacth [O] 100 % (median |gap| 9.1 s); pbo_eubo [D] 62 % (median |gap| 13.6 s)
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 76 % (median |gap| 10.9 s); ours_v2_beta1_exacth [O] 89 % (median |gap| 14.2 s); pbo_eubo [D] 73 % (median |gap| 36.3 s)
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100: for 4 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 85 % (median |gap| 15.8 s); ours_v2_beta1 [O] 88 % (median |gap| 7.5 s); ours_v2_beta1_exacth [O] 87 % (median |gap| 7.3 s); pbo_eubo [D] 75 % (median |gap| 30.5 s)
- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100: for 4 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 81 % (median |gap| 14.3 s); ours_v2_beta1 [O] 88 % (median |gap| 8.5 s); ours_v2_beta1_exacth [O] 92 % (median |gap| 11.8 s); pbo_eubo [D] 72 % (median |gap| 52.0 s)
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100: for 4 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 84 % (median |gap| 14.5 s); ours_v2_beta1 [O] 63 % (median |gap| 4.8 s); ours_v2_beta1_exacth [O] 63 % (median |gap| 4.0 s); pbo_eubo [D] 65 % (median |gap| 8.0 s)
- **WARN** RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 82 % (median |gap| 17.8 s); ours_v2_beta1 [O] 74 % (median |gap| 8.1 s); ours_v2_beta1_exacth [O] 72 % (median |gap| 6.0 s)
- **WARN** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: for 4 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 91 % (median |gap| 21.4 s); ours_v2_beta1 [O] 90 % (median |gap| 10.7 s); ours_v2_beta1_exacth [O] 73 % (median |gap| 11.3 s); pbo_eubo [D] 50 % (median |gap| 3.1 s)
- **WARN** RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100: for 4 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 55 % (median |gap| 5.6 s); ours_v2_beta1 [O] 63 % (median |gap| 4.5 s); ours_v2_beta1_exacth [O] 80 % (median |gap| 8.0 s); pbo_eubo [D] 52 % (median |gap| 3.5 s)
- **WARN** RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100: for 4 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 60 % (median |gap| 4.8 s); ours_v2_beta1 [O] 74 % (median |gap| 4.5 s); ours_v2_beta1_exacth [O] 64 % (median |gap| 4.4 s); pbo_eubo [D] 58 % (median |gap| 8.1 s)
- **WARN** RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100: for 4 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 67 % (median |gap| 10.6 s); ours_v2_beta1 [O] 70 % (median |gap| 6.8 s); ours_v2_beta1_exacth [O] 86 % (median |gap| 6.3 s); pbo_eubo [D] 68 % (median |gap| 29.2 s)
- **WARN** RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100: for 4 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 53 % (median |gap| 4.1 s); ours_v2_beta1 [O] 73 % (median |gap| 4.4 s); ours_v2_beta1_exacth [O] 78 % (median |gap| 5.1 s); pbo_eubo [D] 63 % (median |gap| 6.9 s)
- **WARN** RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100: for 4 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 72 % (median |gap| 12.4 s); ours_v2_beta1 [O] 94 % (median |gap| 8.2 s); ours_v2_beta1_exacth [O] 85 % (median |gap| 8.9 s); pbo_eubo [D] 73 % (median |gap| 25.3 s)
- **WARN** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 80 % (median |gap| 30.2 s); ours_v2_beta1 [O] 94 % (median |gap| 18.6 s); ours_v2_beta1_exacth [O] 77 % (median |gap| 13.4 s)
- **WARN** RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 73 % (median |gap| 15.9 s); ours_v2_beta1 [O] 89 % (median |gap| 11.5 s); ours_v2_beta1_exacth [O] 86 % (median |gap| 16.1 s)
- **WARN** RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100: for 4 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 84 % (median |gap| 24.1 s); ours_v2_beta1 [O] 86 % (median |gap| 11.5 s); ours_v2_beta1_exacth [O] 75 % (median |gap| 7.7 s); pbo_eubo [D] 69 % (median |gap| 18.8 s)
- **WARN** RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100: for 4 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 82 % (median |gap| 19.6 s); ours_v2_beta1 [O] 85 % (median |gap| 13.6 s); ours_v2_beta1_exacth [O] 82 % (median |gap| 12.1 s); pbo_eubo [D] 65 % (median |gap| 11.8 s)
- **WARN** RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100: for 4 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 78 % (median |gap| 17.9 s); ours_v2_beta1 [O] 94 % (median |gap| 15.9 s); ours_v2_beta1_exacth [O] 75 % (median |gap| 11.2 s); pbo_eubo [D] 72 % (median |gap| 37.5 s)
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100: for 4 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 78 % (median |gap| 24.7 s); ours_v2_beta1 [O] 92 % (median |gap| 15.2 s); ours_v2_beta1_exacth [O] 95 % (median |gap| 8.4 s); pbo_eubo [D] 67 % (median |gap| 13.2 s)
- **WARN** RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100: for 4 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 78 % (median |gap| 11.3 s); ours_v2_beta1 [O] 93 % (median |gap| 14.8 s); ours_v2_beta1_exacth [O] 83 % (median |gap| 8.2 s); pbo_eubo [D] 70 % (median |gap| 35.5 s)
- **WARN** RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100: for 4 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 82 % (median |gap| 10.5 s); ours_v2_beta1 [O] 79 % (median |gap| 5.9 s); ours_v2_beta1_exacth [O] 75 % (median |gap| 6.8 s); pbo_eubo [D] 72 % (median |gap| 12.4 s)
- **WARN** RE42/priority/held_back/lam=1.82/native/err=0.3/b100: for 4 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 53 % (median |gap| 4.1 s); ours_v2_beta1 [O] 57 % (median |gap| 3.3 s); ours_v2_beta1_exacth [O] 62 % (median |gap| 3.9 s); pbo_eubo [D] 66 % (median |gap| 7.6 s)
- **WARN** RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100: for 4 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 78 % (median |gap| 24.7 s); ours_v2_beta1 [O] 93 % (median |gap| 17.7 s); ours_v2_beta1_exacth [O] 85 % (median |gap| 15.5 s); pbo_eubo [D] 73 % (median |gap| 15.9 s)
- PASS × 218 (e.g. RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100: bope [O] n = 2000: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +1.04, agreement 0.978 vs expected 0.975, scale multiplier 1.15))
- **PASS** all O-comparisons pooled (n = 51403, 2000 independent human draws (seed × comparison index) shared across runs): cluster-robust z = +0.44, p = 0.657 (naive z assuming independent runs: +0.95)
- **PASS** all D-comparisons pooled (n = 284597, 2000 independent human draws (seed × comparison index) shared across runs): cluster-robust z = +2.41, p = 0.0158 (naive z assuming independent runs: +21.69)

**Simulated human: calibration, orientation, dependence (per task, method, query type)**

| task | method | type | n | observed P(first) | expected | z | agreement with true order (obs / exp) | fitted 1/s multiplier | dependence on a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | bope | O | 2000 | 0.499 | 0.496 | +1.04 (z) | 0.978 / 0.975 | 1.15 (p=0.17) | weight of a: -0.01 (should be 0; LR p = 0.73; logL(g) − logL(g + a) = +1134.2) |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v2_beta1 | D | 1963 | 0.514 | 0.504 | +1.00 (z) | 0.703 / 0.691 | 1.04 (p=0.51) | weight of a: 0.99 (should be 1; LR p = 0.79; logL(U) − logL(g∘h only) = +1084.4) |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v2_beta1 | O | 37 | 0.459 | 0.454 | +0.12 (MC) | 0.865 / 0.900 | 0.69 (p=0.4) | weight of a: 0.41 (should be 0; LR p = 0.026; logL(g) − logL(g + a) = +22.4) |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1972 | 0.518 | 0.494 | +2.51 (z) | 0.685 / 0.706 | 0.89 (p=0.07) | weight of a: 1.02 (should be 1; LR p = 0.43; logL(U) − logL(g∘h only) = +1227.3) |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 28 | 0.357 | 0.334 | +0.71 (MC) | 1.000 / 0.958 | 20.00 (p=0.099) | weight of a: -0.30 (should be 0; LR p = 0.41; logL(g) − logL(g + a) = +35.3) |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_eubo | D | 2000 | 0.529 | 0.520 | +1.14 (z) | 0.808 / 0.814 | 0.96 (p=0.55) | weight of a: 1.00 (should be 1; LR p = 0.92; logL(U) − logL(g∘h only) = +1251.8) |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 0.522 | 0.507 | +1.59 (z) | 0.736 / 0.725 | 1.04 (p=0.46) | weight of a: 1.02 (should be 1; LR p = 0.39; logL(U) − logL(g∘h only) = +1497.6) |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 0.522 | 0.498 | +2.50 (z) | 0.706 / 0.694 | 1.08 (p=0.23) | weight of a: 1.04 (should be 1; LR p = 0.066; logL(U) − logL(g∘h only) = +1235.8) |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 0.505 | 0.490 | +1.58 (z) | 0.700 / 0.703 | 0.97 (p=0.66) | weight of a: 1.03 (should be 1; LR p = 0.12; logL(U) − logL(g∘h only) = +1224.8) |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | bope | O | 2000 | 0.511 | 0.513 | -0.58 (MC) | 0.989 / 0.988 | 1.09 (p=0.49) | weight of a: 0.02 (should be 0; LR p = 0.62; logL(g) − logL(g + a) = +342.6) |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v2_beta1 | D | 1917 | 0.541 | 0.522 | +2.06 (z) | 0.722 / 0.725 | 1.01 (p=0.83) | weight of a: 0.99 (should be 1; LR p = 0.8; logL(U) − logL(g∘h only) = +556.0) |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v2_beta1 | O | 83 | 0.687 | 0.689 | -0.16 (MC) | 0.928 / 0.969 | 0.76 (p=0.52) | weight of a: -0.14 (should be 0; LR p = 0.086; logL(g) − logL(g + a) = +55.2) |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1904 | 0.548 | 0.524 | +2.52 (z) | 0.734 / 0.730 | 1.03 (p=0.69) | weight of a: 1.00 (should be 1; LR p = 0.98; logL(U) − logL(g∘h only) = +495.7) |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 96 | 0.667 | 0.640 | +1.10 (MC) | 0.875 / 0.906 | 0.62 (p=0.13) | weight of a: 0.15 (should be 0; LR p = 0.21; logL(g) − logL(g + a) = +26.6) |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_eubo | D | 2000 | 0.506 | 0.504 | +0.36 (z) | 0.860 / 0.857 | 1.05 (p=0.51) | weight of a: 0.98 (should be 1; LR p = 0.73; logL(U) − logL(g∘h only) = +202.4) |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 0.542 | 0.524 | +2.00 (z) | 0.725 / 0.727 | 1.04 (p=0.59) | weight of a: 0.98 (should be 1; LR p = 0.61; logL(U) − logL(g∘h only) = +557.5) |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 0.538 | 0.513 | +2.75 (z) | 0.725 / 0.732 | 0.92 (p=0.21) | weight of a: 1.03 (should be 1; LR p = 0.37; logL(U) − logL(g∘h only) = +568.3) |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 0.545 | 0.533 | +1.36 (z) | 0.759 / 0.757 | 1.09 (p=0.2) | weight of a: 0.99 (should be 1; LR p = 0.76; logL(U) − logL(g∘h only) = +576.1) |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | bope | O | 2000 | 0.501 | 0.500 | +0.26 (MC) | 0.992 / 0.988 | 1.21 (p=0.11) | weight of a: -0.03 (should be 0; LR p = 0.39; logL(g) − logL(g + a) = +1005.4) |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | ours_v2_beta1 | D | 1947 | 0.532 | 0.517 | +1.51 (z) | 0.676 / 0.678 | 1.02 (p=0.79) | weight of a: 1.05 (should be 1; LR p = 0.15; logL(U) − logL(g∘h only) = +743.3) |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | ours_v2_beta1 | O | 53 | 0.906 | 0.900 | +0.56 (MC) | 1.000 / 0.994 | 20.00 (p=0.41) | weight of a: -0.17 (should be 0; LR p = 0.67; logL(g) − logL(g + a) = +48.1) |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1933 | 0.559 | 0.535 | +2.46 (z) | 0.681 / 0.672 | 1.06 (p=0.44) | weight of a: 1.03 (should be 1; LR p = 0.31; logL(U) − logL(g∘h only) = +710.2) |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 67 | 0.910 | 0.910 | +0.13 (MC) | 1.000 / 1.000 | 9.10 (p=0.85) | weight of a: -0.05 (should be 0; LR p = 0.96; logL(g) − logL(g + a) = +100.9) |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | pbo_eubo | D | 2000 | 0.513 | 0.508 | +0.80 (z) | 0.866 / 0.871 | 1.04 (p=0.68) | weight of a: 0.92 (should be 1; LR p = 0.14; logL(U) − logL(g∘h only) = +389.3) |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 0.539 | 0.524 | +1.54 (z) | 0.690 / 0.689 | 1.00 (p=0.96) | weight of a: 1.00 (should be 1; LR p = 0.87; logL(U) − logL(g∘h only) = +845.3) |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 0.550 | 0.530 | +2.10 (z) | 0.661 / 0.674 | 1.00 (p=0.99) | weight of a: 1.01 (should be 1; LR p = 0.75; logL(U) − logL(g∘h only) = +735.8) |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 0.562 | 0.539 | +2.45 (z) | 0.706 / 0.692 | 1.05 (p=0.52) | weight of a: 1.02 (should be 1; LR p = 0.5; logL(U) − logL(g∘h only) = +796.4) |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | bope | O | 2000 | 0.523 | 0.519 | +0.88 (z) | 0.930 / 0.929 | 1.02 (p=0.83) | weight of a: -0.01 (should be 0; LR p = 0.7; logL(g) − logL(g + a) = +1197.3) |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1 | D | 1974 | 0.539 | 0.518 | +2.17 (z) | 0.703 / 0.685 | 1.10 (p=0.25) | weight of a: 0.99 (should be 1; LR p = 0.69; logL(U) − logL(g∘h only) = +744.8) |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1 | O | 26 | 0.615 | 0.654 | -0.69 (MC) | 0.962 / 0.881 | 1.48 (p=0.48) | weight of a: -0.07 (should be 0; LR p = 0.28; logL(g) − logL(g + a) = +97.5) |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1972 | 0.525 | 0.503 | +2.42 (z) | 0.700 / 0.704 | 1.01 (p=0.9) | weight of a: 1.00 (should be 1; LR p = 0.88; logL(U) − logL(g∘h only) = +925.3) |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 28 | 0.286 | 0.279 | +0.21 (MC) | 1.000 / 0.962 | 20.00 (p=0.1) | weight of a: -0.21 (should be 0; LR p = 0.44; logL(g) − logL(g + a) = +6.8) |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_eubo | D | 2000 | 0.506 | 0.510 | -0.83 (z) | 0.904 / 0.906 | 1.01 (p=0.92) | weight of a: 1.01 (should be 1; LR p = 0.91; logL(U) − logL(g∘h only) = +347.9) |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 0.532 | 0.513 | +2.10 (z) | 0.700 / 0.704 | 1.07 (p=0.4) | weight of a: 0.94 (should be 1; LR p = 0.036; logL(U) − logL(g∘h only) = +959.5) |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 0.522 | 0.506 | +1.75 (z) | 0.678 / 0.686 | 0.91 (p=0.26) | weight of a: 0.93 (should be 1; LR p = 0.048; logL(U) − logL(g∘h only) = +730.5) |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 0.529 | 0.511 | +2.07 (z) | 0.715 / 0.730 | 0.97 (p=0.66) | weight of a: 0.95 (should be 1; LR p = 0.079; logL(U) − logL(g∘h only) = +969.6) |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | bope | O | 2000 | 0.504 | 0.497 | +2.09 (z) | 0.967 / 0.965 | 1.00 (p=1) | weight of a: -0.00 (should be 0; LR p = 0.82; logL(g) − logL(g + a) = +914.0) |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1 | D | 1935 | 0.534 | 0.517 | +1.94 (z) | 0.726 / 0.727 | 1.13 (p=0.11) | weight of a: 1.11 (should be 1; LR p = 0.013; logL(U) − logL(g∘h only) = +1055.8) |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1 | O | 65 | 0.662 | 0.641 | +1.13 (MC) | 0.985 / 0.970 | 2.00 (p=0.24) | weight of a: 0.01 (should be 0; LR p = 0.83; logL(g) − logL(g + a) = +121.3) |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1911 | 0.536 | 0.521 | +1.70 (z) | 0.726 / 0.739 | 0.96 (p=0.55) | weight of a: 1.02 (should be 1; LR p = 0.6; logL(U) − logL(g∘h only) = +865.3) |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 89 | 0.629 | 0.629 | +0.00 (MC) | 0.978 / 0.979 | 0.87 (p=0.63) | weight of a: 0.05 (should be 0; LR p = 0.56; logL(g) − logL(g + a) = +65.1) |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_eubo | D | 2000 | 0.508 | 0.500 | +1.73 (z) | 0.929 / 0.927 | 1.08 (p=0.36) | weight of a: 1.08 (should be 1; LR p = 0.27; logL(U) − logL(g∘h only) = +378.5) |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 0.555 | 0.536 | +2.18 (z) | 0.739 / 0.734 | 1.00 (p=0.97) | weight of a: 0.98 (should be 1; LR p = 0.54; logL(U) − logL(g∘h only) = +1097.6) |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 0.549 | 0.535 | +1.60 (z) | 0.767 / 0.759 | 1.10 (p=0.19) | weight of a: 1.02 (should be 1; LR p = 0.62; logL(U) − logL(g∘h only) = +1303.6) |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 0.533 | 0.522 | +1.31 (z) | 0.769 / 0.763 | 1.17 (p=0.031) | weight of a: 1.06 (should be 1; LR p = 0.1; logL(U) − logL(g∘h only) = +1095.8) |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | bope | O | 2000 | 0.491 | 0.488 | +0.60 (z) | 0.938 / 0.938 | 1.02 (p=0.88) | weight of a: 0.00 (should be 0; LR p = 0.81; logL(g) − logL(g + a) = +1599.7) |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1 | D | 1949 | 0.533 | 0.512 | +2.27 (z) | 0.709 / 0.721 | 0.95 (p=0.51) | weight of a: 0.99 (should be 1; LR p = 0.81; logL(U) − logL(g∘h only) = +806.1) |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1 | O | 51 | 0.471 | 0.462 | +0.41 (MC) | 1.000 / 0.972 | 20.00 (p=0.067) | weight of a: -0.01 (should be 0; LR p = 0.79; logL(g) − logL(g + a) = +30.6) |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1862 | 0.528 | 0.513 | +1.70 (z) | 0.730 / 0.734 | 0.92 (p=0.27) | weight of a: 1.00 (should be 1; LR p = 0.92; logL(U) − logL(g∘h only) = +812.8) |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 138 | 0.449 | 0.448 | +0.09 (MC) | 0.957 / 0.974 | 0.75 (p=0.39) | weight of a: 0.04 (should be 0; LR p = 0.34; logL(g) − logL(g + a) = +43.3) |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | pbo_eubo | D | 2000 | 0.518 | 0.513 | +0.98 (z) | 0.913 / 0.914 | 1.08 (p=0.41) | weight of a: 1.06 (should be 1; LR p = 0.28; logL(U) − logL(g∘h only) = +453.4) |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 0.525 | 0.512 | +1.46 (z) | 0.735 / 0.734 | 1.07 (p=0.33) | weight of a: 1.03 (should be 1; LR p = 0.43; logL(U) − logL(g∘h only) = +861.7) |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 0.533 | 0.513 | +2.30 (z) | 0.736 / 0.742 | 0.97 (p=0.69) | weight of a: 0.98 (should be 1; LR p = 0.64; logL(U) − logL(g∘h only) = +857.0) |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 0.536 | 0.519 | +1.88 (z) | 0.730 / 0.714 | 1.09 (p=0.3) | weight of a: 1.06 (should be 1; LR p = 0.17; logL(U) − logL(g∘h only) = +871.1) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | bope | O | 2000 | 0.511 | 0.509 | +0.57 (z) | 0.960 / 0.959 | 1.03 (p=0.77) | weight of a: 0.03 (should be 0; LR p = 0.0066; logL(g) − logL(g + a) = +977.4) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | D | 1941 | 0.534 | 0.511 | +2.66 (z) | 0.785 / 0.779 | 0.95 (p=0.4) | weight of a: 1.06 (should be 1; LR p = 0.15; logL(U) − logL(g∘h only) = +974.3) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | O | 59 | 0.492 | 0.519 | -0.79 (MC) | 0.915 / 0.899 | 0.99 (p=0.97) | weight of a: 0.02 (should be 0; LR p = 0.36; logL(g) − logL(g + a) = +216.8) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1938 | 0.543 | 0.520 | +2.70 (z) | 0.778 / 0.774 | 1.04 (p=0.54) | weight of a: 0.99 (should be 1; LR p = 0.89; logL(U) − logL(g∘h only) = +962.0) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 62 | 0.387 | 0.407 | -0.61 (MC) | 0.919 / 0.894 | 1.59 (p=0.23) | weight of a: 0.01 (should be 0; LR p = 0.49; logL(g) − logL(g + a) = +310.2) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_eubo | D | 2000 | 0.500 | 0.494 | +1.00 (z) | 0.901 / 0.901 | 0.95 (p=0.5) | weight of a: 0.97 (should be 1; LR p = 0.58; logL(U) − logL(g∘h only) = +452.9) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 0.522 | 0.510 | +1.44 (z) | 0.779 / 0.762 | 1.21 (p=0.0049) | weight of a: 0.99 (should be 1; LR p = 0.85; logL(U) − logL(g∘h only) = +857.7) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 0.510 | 0.514 | -0.40 (z) | 0.806 / 0.805 | 0.95 (p=0.41) | weight of a: 0.95 (should be 1; LR p = 0.14; logL(U) − logL(g∘h only) = +1109.7) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 0.536 | 0.522 | +1.86 (z) | 0.798 / 0.795 | 1.01 (p=0.82) | weight of a: 0.94 (should be 1; LR p = 0.1; logL(U) − logL(g∘h only) = +867.7) |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | bope | O | 2000 | 0.502 | 0.500 | +0.55 (z) | 0.963 / 0.964 | 0.95 (p=0.52) | weight of a: -0.01 (should be 0; LR p = 0.72; logL(g) − logL(g + a) = +1590.2) |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | ours_v2_beta1 | D | 1957 | 0.510 | 0.492 | +1.92 (z) | 0.694 / 0.691 | 1.06 (p=0.33) | weight of a: 0.97 (should be 1; LR p = 0.11; logL(U) − logL(g∘h only) = +1334.4) |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | ours_v2_beta1 | O | 43 | 0.465 | 0.452 | +0.41 (MC) | 1.000 / 0.941 | 20.00 (p=0.014) | weight of a: -0.29 (should be 0; LR p = 0.44; logL(g) − logL(g + a) = +43.0) |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1957 | 0.513 | 0.493 | +2.02 (z) | 0.683 / 0.685 | 0.99 (p=0.9) | weight of a: 1.04 (should be 1; LR p = 0.035; logL(U) − logL(g∘h only) = +1425.2) |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 43 | 0.395 | 0.362 | +0.98 (MC) | 0.953 / 0.935 | 1.74 (p=0.27) | weight of a: 0.08 (should be 0; LR p = 0.66; logL(g) − logL(g + a) = +19.5) |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | pbo_eubo | D | 2000 | 0.512 | 0.507 | +0.64 (z) | 0.763 / 0.753 | 1.01 (p=0.94) | weight of a: 1.03 (should be 1; LR p = 0.41; logL(U) − logL(g∘h only) = +1119.9) |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 0.511 | 0.493 | +1.88 (z) | 0.695 / 0.687 | 1.10 (p=0.16) | weight of a: 0.99 (should be 1; LR p = 0.5; logL(U) − logL(g∘h only) = +1533.2) |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 0.513 | 0.492 | +2.17 (z) | 0.697 / 0.682 | 1.14 (p=0.045) | weight of a: 0.98 (should be 1; LR p = 0.39; logL(U) − logL(g∘h only) = +1349.9) |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 0.503 | 0.488 | +1.66 (z) | 0.696 / 0.696 | 1.03 (p=0.69) | weight of a: 1.01 (should be 1; LR p = 0.67; logL(U) − logL(g∘h only) = +1287.7) |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | bope | O | 2000 | 0.513 | 0.510 | +1.47 (z) | 0.986 / 0.982 | 1.28 (p=0.025) | weight of a: 0.01 (should be 0; LR p = 0.8; logL(g) − logL(g + a) = +343.9) |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | ours_v2_beta1 | D | 1917 | 0.540 | 0.518 | +2.35 (z) | 0.710 / 0.724 | 0.94 (p=0.34) | weight of a: 1.03 (should be 1; LR p = 0.39; logL(U) − logL(g∘h only) = +543.1) |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | ours_v2_beta1 | O | 83 | 0.699 | 0.706 | -0.52 (MC) | 0.964 / 0.982 | 0.77 (p=0.49) | weight of a: 0.27 (should be 0; LR p = 0.16; logL(g) − logL(g + a) = +6.7) |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1914 | 0.538 | 0.518 | +2.12 (z) | 0.727 / 0.718 | 1.07 (p=0.36) | weight of a: 1.01 (should be 1; LR p = 0.69; logL(U) − logL(g∘h only) = +586.8) |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 86 | 0.674 | 0.681 | -0.30 (MC) | 0.919 / 0.930 | 0.80 (p=0.52) | weight of a: 0.12 (should be 0; LR p = 0.37; logL(g) − logL(g + a) = +10.8) |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | pbo_eubo | D | 2000 | 0.503 | 0.489 | +1.96 (z) | 0.819 / 0.833 | 0.97 (p=0.64) | weight of a: 0.94 (should be 1; LR p = 0.33; logL(U) − logL(g∘h only) = +221.4) |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 0.541 | 0.522 | +2.06 (z) | 0.715 / 0.716 | 0.92 (p=0.2) | weight of a: 0.97 (should be 1; LR p = 0.37; logL(U) − logL(g∘h only) = +551.0) |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 0.551 | 0.526 | +2.70 (z) | 0.739 / 0.728 | 1.03 (p=0.63) | weight of a: 1.04 (should be 1; LR p = 0.3; logL(U) − logL(g∘h only) = +587.8) |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 0.543 | 0.523 | +2.20 (z) | 0.724 / 0.729 | 1.02 (p=0.8) | weight of a: 0.96 (should be 1; LR p = 0.2; logL(U) − logL(g∘h only) = +555.0) |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | bope | O | 2000 | 0.509 | 0.507 | +0.29 (z) | 0.860 / 0.842 | 1.33 (p=0.0011) | weight of a: 0.01 (should be 0; LR p = 0.61; logL(g) − logL(g + a) = +531.2) |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | ours_v2_beta1 | D | 1895 | 0.537 | 0.522 | +1.57 (z) | 0.725 / 0.721 | 1.04 (p=0.54) | weight of a: 1.01 (should be 1; LR p = 0.83; logL(U) − logL(g∘h only) = +652.5) |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | ours_v2_beta1 | O | 105 | 0.695 | 0.696 | -0.02 (MC) | 0.952 / 0.933 | 1.29 (p=0.32) | weight of a: -0.06 (should be 0; LR p = 0.42; logL(g) − logL(g + a) = +148.6) |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1926 | 0.542 | 0.525 | +1.78 (z) | 0.728 / 0.721 | 1.03 (p=0.67) | weight of a: 1.06 (should be 1; LR p = 0.071; logL(U) − logL(g∘h only) = +779.0) |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 74 | 0.770 | 0.753 | +0.73 (MC) | 0.919 / 0.936 | 1.59 (p=0.35) | weight of a: 0.02 (should be 0; LR p = 0.88; logL(g) − logL(g + a) = +54.1) |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | pbo_eubo | D | 2000 | 0.508 | 0.506 | +0.35 (z) | 0.854 / 0.852 | 1.03 (p=0.72) | weight of a: 1.03 (should be 1; LR p = 0.65; logL(U) − logL(g∘h only) = +379.0) |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 0.544 | 0.526 | +1.93 (z) | 0.721 / 0.720 | 0.99 (p=0.9) | weight of a: 0.97 (should be 1; LR p = 0.24; logL(U) − logL(g∘h only) = +817.8) |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 0.533 | 0.521 | +1.33 (z) | 0.741 / 0.727 | 1.10 (p=0.14) | weight of a: 0.99 (should be 1; LR p = 0.72; logL(U) − logL(g∘h only) = +760.2) |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 0.554 | 0.535 | +2.15 (z) | 0.744 / 0.748 | 1.00 (p=0.97) | weight of a: 0.98 (should be 1; LR p = 0.52; logL(U) − logL(g∘h only) = +798.4) |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | bope | O | 2000 | 0.506 | 0.503 | +0.48 (z) | 0.869 / 0.862 | 1.00 (p=0.98) | weight of a: -0.02 (should be 0; LR p = 0.32; logL(g) − logL(g + a) = +1368.9) |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | ours_v2_beta1 | D | 1932 | 0.536 | 0.520 | +1.64 (z) | 0.679 / 0.669 | 1.04 (p=0.6) | weight of a: 0.98 (should be 1; LR p = 0.48; logL(U) − logL(g∘h only) = +825.9) |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | ours_v2_beta1 | O | 68 | 0.426 | 0.482 | -1.92 (MC) | 0.912 / 0.916 | 1.00 (p=1) | weight of a: -0.07 (should be 0; LR p = 0.31; logL(g) − logL(g + a) = +153.1) |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1908 | 0.535 | 0.515 | +1.93 (z) | 0.683 / 0.684 | 0.98 (p=0.77) | weight of a: 0.98 (should be 1; LR p = 0.53; logL(U) − logL(g∘h only) = +955.7) |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 92 | 0.543 | 0.590 | -1.72 (MC) | 0.902 / 0.899 | 1.00 (p=1) | weight of a: -0.02 (should be 0; LR p = 0.53; logL(g) − logL(g + a) = +119.2) |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | pbo_eubo | D | 2000 | 0.501 | 0.494 | +1.00 (z) | 0.855 / 0.854 | 0.89 (p=0.17) | weight of a: 0.97 (should be 1; LR p = 0.41; logL(U) − logL(g∘h only) = +709.2) |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 0.533 | 0.521 | +1.21 (z) | 0.684 / 0.679 | 0.98 (p=0.83) | weight of a: 0.98 (should be 1; LR p = 0.35; logL(U) − logL(g∘h only) = +1225.3) |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 0.537 | 0.523 | +1.48 (z) | 0.710 / 0.705 | 1.00 (p=0.97) | weight of a: 0.96 (should be 1; LR p = 0.21; logL(U) − logL(g∘h only) = +1072.1) |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 0.537 | 0.518 | +2.07 (z) | 0.701 / 0.713 | 0.90 (p=0.14) | weight of a: 0.97 (should be 1; LR p = 0.33; logL(U) − logL(g∘h only) = +934.7) |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | bope | O | 2000 | 0.514 | 0.513 | +0.29 (z) | 0.892 / 0.886 | 1.06 (p=0.49) | weight of a: 0.02 (should be 0; LR p = 0.17; logL(g) − logL(g + a) = +882.9) |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | ours_v2_beta1 | D | 1960 | 0.544 | 0.521 | +2.45 (z) | 0.716 / 0.711 | 0.96 (p=0.6) | weight of a: 0.97 (should be 1; LR p = 0.39; logL(U) − logL(g∘h only) = +718.3) |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | ours_v2_beta1 | O | 40 | 0.825 | 0.848 | -0.75 (MC) | 0.975 / 0.949 | 1.10 (p=0.84) | weight of a: -0.08 (should be 0; LR p = 0.065; logL(g) − logL(g + a) = +249.5) |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1916 | 0.542 | 0.517 | +2.64 (z) | 0.711 / 0.710 | 1.07 (p=0.35) | weight of a: 1.02 (should be 1; LR p = 0.65; logL(U) − logL(g∘h only) = +759.1) |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 84 | 0.643 | 0.645 | -0.11 (MC) | 0.929 / 0.961 | 0.87 (p=0.59) | weight of a: -0.08 (should be 0; LR p = 0.092; logL(g) − logL(g + a) = +233.4) |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | pbo_eubo | D | 2000 | 0.540 | 0.530 | +1.87 (z) | 0.896 / 0.894 | 1.05 (p=0.6) | weight of a: 1.00 (should be 1; LR p = 0.96; logL(U) − logL(g∘h only) = +447.8) |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 0.529 | 0.524 | +0.57 (z) | 0.728 / 0.712 | 1.18 (p=0.022) | weight of a: 1.07 (should be 1; LR p = 0.051; logL(U) − logL(g∘h only) = +941.2) |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 0.543 | 0.524 | +2.14 (z) | 0.714 / 0.706 | 1.05 (p=0.51) | weight of a: 1.01 (should be 1; LR p = 0.88; logL(U) − logL(g∘h only) = +749.9) |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 0.533 | 0.518 | +1.73 (z) | 0.710 / 0.716 | 0.92 (p=0.25) | weight of a: 0.96 (should be 1; LR p = 0.2; logL(U) − logL(g∘h only) = +782.5) |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | bope | O | 2000 | 0.503 | 0.509 | -0.75 (z) | 0.859 / 0.862 | 1.07 (p=0.31) | weight of a: 0.00 (should be 0; LR p = 0.88; logL(g) − logL(g + a) = +2512.3) |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | ours_v2_beta1 | D | 1926 | 0.518 | 0.510 | +0.88 (z) | 0.711 / 0.726 | 0.93 (p=0.25) | weight of a: 0.99 (should be 1; LR p = 0.82; logL(U) − logL(g∘h only) = +584.1) |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | ours_v2_beta1 | O | 74 | 0.527 | 0.551 | -0.86 (MC) | 0.892 / 0.914 | 0.83 (p=0.47) | weight of a: 0.08 (should be 0; LR p = 0.41; logL(g) − logL(g + a) = +45.7) |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1918 | 0.532 | 0.506 | +2.77 (z) | 0.707 / 0.719 | 1.02 (p=0.77) | weight of a: 1.02 (should be 1; LR p = 0.59; logL(U) − logL(g∘h only) = +586.3) |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 82 | 0.512 | 0.537 | -1.05 (MC) | 0.951 / 0.934 | 0.96 (p=0.88) | weight of a: -0.08 (should be 0; LR p = 0.31; logL(g) − logL(g + a) = +124.4) |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | pbo_eubo | D | 2000 | 0.512 | 0.501 | +1.93 (z) | 0.891 / 0.887 | 1.12 (p=0.12) | weight of a: 1.04 (should be 1; LR p = 0.55; logL(U) − logL(g∘h only) = +408.4) |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 0.531 | 0.517 | +1.65 (z) | 0.739 / 0.737 | 1.04 (p=0.47) | weight of a: 0.98 (should be 1; LR p = 0.67; logL(U) − logL(g∘h only) = +641.0) |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 0.539 | 0.519 | +2.16 (z) | 0.733 / 0.721 | 1.05 (p=0.45) | weight of a: 1.06 (should be 1; LR p = 0.21; logL(U) − logL(g∘h only) = +625.3) |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 0.548 | 0.524 | +2.84 (z) | 0.755 / 0.745 | 1.11 (p=0.11) | weight of a: 1.10 (should be 1; LR p = 0.018; logL(U) − logL(g∘h only) = +867.6) |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | bope | O | 2000 | 0.493 | 0.497 | -0.69 (z) | 0.904 / 0.907 | 0.94 (p=0.53) | weight of a: 0.01 (should be 0; LR p = 0.31; logL(g) − logL(g + a) = +3453.8) |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | ours_v2_beta1 | D | 1885 | 0.533 | 0.519 | +1.49 (z) | 0.740 / 0.737 | 1.03 (p=0.69) | weight of a: 1.02 (should be 1; LR p = 0.56; logL(U) − logL(g∘h only) = +930.4) |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | ours_v2_beta1 | O | 115 | 0.678 | 0.666 | +1.40 (MC) | 0.991 / 0.990 | 1.01 (p=0.97) | weight of a: 0.10 (should be 0; LR p = 0.49; logL(g) − logL(g + a) = +86.2) |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1926 | 0.539 | 0.527 | +1.25 (z) | 0.723 / 0.721 | 1.10 (p=0.21) | weight of a: 1.06 (should be 1; LR p = 0.18; logL(U) − logL(g∘h only) = +909.5) |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 74 | 0.757 | 0.721 | +2.00 (MC) | 0.959 / 0.970 | 0.74 (p=0.37) | weight of a: -0.15 (should be 0; LR p = 0.18; logL(g) − logL(g + a) = +87.6) |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | pbo_eubo | D | 2000 | 0.526 | 0.522 | +0.99 (z) | 0.922 / 0.921 | 0.95 (p=0.51) | weight of a: 0.96 (should be 1; LR p = 0.61; logL(U) − logL(g∘h only) = +331.5) |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 0.546 | 0.525 | +2.43 (z) | 0.736 / 0.731 | 1.04 (p=0.62) | weight of a: 1.00 (should be 1; LR p = 0.9; logL(U) − logL(g∘h only) = +997.8) |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 0.530 | 0.517 | +1.67 (z) | 0.782 / 0.788 | 1.02 (p=0.75) | weight of a: 1.00 (should be 1; LR p = 0.89; logL(U) − logL(g∘h only) = +1057.1) |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 0.549 | 0.533 | +1.91 (z) | 0.767 / 0.757 | 1.07 (p=0.39) | weight of a: 1.03 (should be 1; LR p = 0.49; logL(U) − logL(g∘h only) = +966.0) |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | bope | O | 2000 | 0.511 | 0.517 | -1.22 (z) | 0.917 / 0.923 | 0.90 (p=0.4) | weight of a: 0.06 (should be 0; LR p = 0.16; logL(g) − logL(g + a) = +447.1) |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | ours_v2_beta1 | D | 1901 | 0.527 | 0.514 | +1.30 (z) | 0.708 / 0.715 | 0.98 (p=0.84) | weight of a: 0.99 (should be 1; LR p = 0.81; logL(U) − logL(g∘h only) = +488.4) |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | ours_v2_beta1 | O | 99 | 0.646 | 0.639 | +0.75 (MC) | 0.990 / 0.988 | 1.78 (p=0.37) | weight of a: 0.12 (should be 0; LR p = 0.37; logL(g) − logL(g + a) = +20.0) |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1889 | 0.538 | 0.515 | +2.41 (z) | 0.733 / 0.729 | 1.02 (p=0.8) | weight of a: 1.02 (should be 1; LR p = 0.53; logL(U) − logL(g∘h only) = +538.1) |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 111 | 0.586 | 0.586 | -0.04 (MC) | 0.910 / 0.904 | 0.97 (p=0.95) | weight of a: 0.03 (should be 0; LR p = 0.89; logL(g) − logL(g + a) = +26.0) |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | pbo_eubo | D | 2000 | 0.510 | 0.496 | +2.00 (z) | 0.819 / 0.825 | 0.97 (p=0.71) | weight of a: 1.03 (should be 1; LR p = 0.54; logL(U) − logL(g∘h only) = +245.6) |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 0.523 | 0.507 | +1.77 (z) | 0.720 / 0.718 | 1.05 (p=0.5) | weight of a: 0.96 (should be 1; LR p = 0.34; logL(U) − logL(g∘h only) = +467.9) |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 0.538 | 0.525 | +1.42 (z) | 0.735 / 0.730 | 1.04 (p=0.61) | weight of a: 1.02 (should be 1; LR p = 0.69; logL(U) − logL(g∘h only) = +537.8) |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 0.534 | 0.519 | +1.72 (z) | 0.755 / 0.742 | 1.04 (p=0.61) | weight of a: 1.05 (should be 1; LR p = 0.21; logL(U) − logL(g∘h only) = +536.1) |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | bope | O | 2000 | 0.502 | 0.494 | +1.51 (z) | 0.893 / 0.894 | 0.99 (p=0.93) | weight of a: -0.02 (should be 0; LR p = 0.3; logL(g) − logL(g + a) = +1090.7) |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | ours_v2_beta1 | D | 1972 | 0.512 | 0.495 | +1.77 (z) | 0.697 / 0.697 | 0.96 (p=0.54) | weight of a: 0.99 (should be 1; LR p = 0.66; logL(U) − logL(g∘h only) = +1220.0) |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | ours_v2_beta1 | O | 28 | 0.500 | 0.509 | -0.36 (MC) | 1.000 / 0.978 | 20.00 (p=0.23) | weight of a: -1.21 (should be 0; LR p = 0.42; logL(g) − logL(g + a) = +6.4) |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1971 | 0.515 | 0.489 | +2.73 (z) | 0.705 / 0.701 | 1.04 (p=0.53) | weight of a: 1.03 (should be 1; LR p = 0.14; logL(U) − logL(g∘h only) = +1368.3) |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 29 | 0.448 | 0.472 | -0.70 (MC) | 0.966 / 0.947 | 2.63 (p=0.46) | weight of a: -2.51 (should be 0; LR p = 0.072; logL(g) − logL(g + a) = +8.6) |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | pbo_eubo | D | 2000 | 0.498 | 0.495 | +0.47 (z) | 0.783 / 0.792 | 1.05 (p=0.52) | weight of a: 1.03 (should be 1; LR p = 0.39; logL(U) − logL(g∘h only) = +1114.3) |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 0.508 | 0.496 | +1.29 (z) | 0.719 / 0.717 | 1.00 (p=0.97) | weight of a: 1.00 (should be 1; LR p = 0.79; logL(U) − logL(g∘h only) = +1438.2) |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 0.506 | 0.497 | +1.00 (z) | 0.706 / 0.689 | 1.11 (p=0.12) | weight of a: 0.99 (should be 1; LR p = 0.8; logL(U) − logL(g∘h only) = +1163.1) |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 0.500 | 0.488 | +1.27 (z) | 0.703 / 0.698 | 1.02 (p=0.76) | weight of a: 1.02 (should be 1; LR p = 0.34; logL(U) − logL(g∘h only) = +1364.7) |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | bope | O | 2000 | 0.503 | 0.505 | -0.39 (z) | 0.959 / 0.955 | 1.22 (p=0.074) | weight of a: -0.01 (should be 0; LR p = 0.77; logL(g) − logL(g + a) = +964.1) |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | ours_v2_beta1 | D | 1930 | 0.532 | 0.512 | +2.10 (z) | 0.705 / 0.712 | 1.01 (p=0.92) | weight of a: 0.98 (should be 1; LR p = 0.65; logL(U) − logL(g∘h only) = +291.2) |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | ours_v2_beta1 | O | 70 | 0.729 | 0.733 | -0.24 (MC) | 0.971 / 0.964 | 4.88 (p=0.095) | weight of a: 0.06 (should be 0; LR p = 0.74; logL(g) − logL(g + a) = +9.9) |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1927 | 0.523 | 0.508 | +1.55 (z) | 0.716 / 0.713 | 1.01 (p=0.91) | weight of a: 0.98 (should be 1; LR p = 0.69; logL(U) − logL(g∘h only) = +330.7) |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 73 | 0.685 | 0.708 | -0.99 (MC) | 0.959 / 0.942 | 1.44 (p=0.38) | weight of a: 0.05 (should be 0; LR p = 0.84; logL(g) − logL(g + a) = +11.8) |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | pbo_eubo | D | 2000 | 0.506 | 0.490 | +2.93 (z) | 0.905 / 0.908 | 0.95 (p=0.57) | weight of a: 1.09 (should be 1; LR p = 0.27; logL(U) − logL(g∘h only) = +170.3) |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 0.536 | 0.512 | +2.66 (z) | 0.714 / 0.717 | 1.04 (p=0.6) | weight of a: 1.02 (should be 1; LR p = 0.69; logL(U) − logL(g∘h only) = +454.7) |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 0.537 | 0.520 | +1.90 (z) | 0.723 / 0.710 | 1.12 (p=0.1) | weight of a: 1.05 (should be 1; LR p = 0.3; logL(U) − logL(g∘h only) = +333.1) |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 0.541 | 0.519 | +2.33 (z) | 0.711 / 0.711 | 1.07 (p=0.35) | weight of a: 1.05 (should be 1; LR p = 0.33; logL(U) − logL(g∘h only) = +360.4) |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | bope | O | 2000 | 0.507 | 0.500 | +1.87 (z) | 0.945 / 0.950 | 0.93 (p=0.38) | weight of a: 0.03 (should be 0; LR p = 0.037; logL(g) − logL(g + a) = +705.9) |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | ours_v2_beta1 | D | 1960 | 0.524 | 0.509 | +1.75 (z) | 0.768 / 0.764 | 0.97 (p=0.61) | weight of a: 1.00 (should be 1; LR p = 0.99; logL(U) − logL(g∘h only) = +1208.2) |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | ours_v2_beta1 | O | 40 | 0.575 | 0.540 | +1.32 (MC) | 0.900 / 0.962 | 0.60 (p=0.3) | weight of a: -0.01 (should be 0; LR p = 0.95; logL(g) − logL(g + a) = +119.7) |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1917 | 0.543 | 0.515 | +3.18 (z) | 0.766 / 0.765 | 1.09 (p=0.21) | weight of a: 0.97 (should be 1; LR p = 0.29; logL(U) − logL(g∘h only) = +1120.0) |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 83 | 0.446 | 0.454 | -0.38 (MC) | 0.928 / 0.947 | 0.91 (p=0.84) | weight of a: 0.14 (should be 0; LR p = 0.066; logL(g) − logL(g + a) = +118.5) |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | pbo_eubo | D | 2000 | 0.515 | 0.512 | +0.48 (z) | 0.892 / 0.895 | 0.95 (p=0.54) | weight of a: 1.01 (should be 1; LR p = 0.77; logL(U) − logL(g∘h only) = +393.9) |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 0.550 | 0.529 | +2.51 (z) | 0.773 / 0.767 | 1.01 (p=0.83) | weight of a: 1.03 (should be 1; LR p = 0.26; logL(U) − logL(g∘h only) = +1159.8) |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 0.534 | 0.517 | +2.05 (z) | 0.762 / 0.774 | 0.98 (p=0.77) | weight of a: 1.00 (should be 1; LR p = 0.94; logL(U) − logL(g∘h only) = +1334.4) |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 0.535 | 0.517 | +2.28 (z) | 0.756 / 0.778 | 0.96 (p=0.49) | weight of a: 0.98 (should be 1; LR p = 0.36; logL(U) − logL(g∘h only) = +1273.5) |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | bope | O | 2000 | 0.495 | 0.499 | -0.84 (z) | 0.926 / 0.928 | 1.09 (p=0.42) | weight of a: 0.01 (should be 0; LR p = 0.67; logL(g) − logL(g + a) = +684.6) |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | ours_v2_beta1 | D | 1869 | 0.545 | 0.520 | +2.63 (z) | 0.705 / 0.714 | 0.99 (p=0.9) | weight of a: 1.00 (should be 1; LR p = 0.86; logL(U) − logL(g∘h only) = +915.0) |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | ours_v2_beta1 | O | 131 | 0.565 | 0.555 | +1.12 (MC) | 0.977 / 0.985 | 0.92 (p=0.88) | weight of a: 0.17 (should be 0; LR p = 0.26; logL(g) − logL(g + a) = +23.9) |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1988 | 0.531 | 0.515 | +1.79 (z) | 0.712 / 0.721 | 0.93 (p=0.33) | weight of a: 1.00 (should be 1; LR p = 0.87; logL(U) − logL(g∘h only) = +1264.0) |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 12 | 0.417 | 0.374 | +0.79 (MC) | 0.917 / 0.944 | 1.97 (p=0.61) | weight of a: -0.33 (should be 0; LR p = 0.27; logL(g) − logL(g + a) = +9.0) |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | pbo_eubo | D | 2000 | 0.506 | 0.511 | -0.93 (z) | 0.905 / 0.910 | 1.03 (p=0.8) | weight of a: 0.99 (should be 1; LR p = 0.68; logL(U) − logL(g∘h only) = +475.2) |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 0.544 | 0.523 | +2.42 (z) | 0.730 / 0.736 | 0.89 (p=0.079) | weight of a: 0.98 (should be 1; LR p = 0.17; logL(U) − logL(g∘h only) = +1825.3) |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 0.534 | 0.516 | +1.87 (z) | 0.697 / 0.697 | 0.99 (p=0.88) | weight of a: 0.94 (should be 1; LR p = 0.02; logL(U) − logL(g∘h only) = +937.8) |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 0.536 | 0.525 | +1.32 (z) | 0.741 / 0.736 | 1.04 (p=0.63) | weight of a: 1.02 (should be 1; LR p = 0.48; logL(U) − logL(g∘h only) = +1288.8) |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | bope | O | 2000 | 0.523 | 0.522 | +0.28 (z) | 0.936 / 0.934 | 1.12 (p=0.26) | weight of a: 0.00 (should be 0; LR p = 0.98; logL(g) − logL(g + a) = +3608.6) |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1 | D | 1892 | 0.542 | 0.522 | +2.30 (z) | 0.764 / 0.763 | 1.01 (p=0.84) | weight of a: 1.01 (should be 1; LR p = 0.8; logL(U) − logL(g∘h only) = +1056.4) |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1 | O | 108 | 0.731 | 0.739 | -0.62 (MC) | 0.981 / 0.980 | 1.60 (p=0.3) | weight of a: -0.01 (should be 0; LR p = 0.89; logL(g) − logL(g + a) = +65.7) |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1906 | 0.537 | 0.529 | +0.91 (z) | 0.776 / 0.760 | 1.10 (p=0.2) | weight of a: 1.03 (should be 1; LR p = 0.35; logL(U) − logL(g∘h only) = +1314.8) |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 94 | 0.596 | 0.594 | +0.21 (MC) | 1.000 / 0.992 | 20.00 (p=0.19) | weight of a: 0.20 (should be 0; LR p = 0.35; logL(g) − logL(g + a) = +23.2) |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_eubo | D | 2000 | 0.525 | 0.516 | +1.65 (z) | 0.900 / 0.900 | 0.97 (p=0.67) | weight of a: 1.01 (should be 1; LR p = 0.92; logL(U) − logL(g∘h only) = +409.0) |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 0.540 | 0.521 | +2.28 (z) | 0.756 / 0.758 | 1.03 (p=0.63) | weight of a: 0.97 (should be 1; LR p = 0.25; logL(U) − logL(g∘h only) = +1188.8) |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 0.549 | 0.526 | +2.88 (z) | 0.764 / 0.782 | 0.98 (p=0.81) | weight of a: 0.97 (should be 1; LR p = 0.31; logL(U) − logL(g∘h only) = +1407.2) |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 0.530 | 0.526 | +0.59 (z) | 0.840 / 0.828 | 1.15 (p=0.062) | weight of a: 1.04 (should be 1; LR p = 0.27; logL(U) − logL(g∘h only) = +1406.0) |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | bope | O | 2000 | 0.505 | 0.508 | -0.60 (z) | 0.924 / 0.931 | 0.87 (p=0.16) | weight of a: -0.00 (should be 0; LR p = 0.75; logL(g) − logL(g + a) = +1384.5) |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | ours_v2_beta1 | D | 1941 | 0.526 | 0.515 | +1.16 (z) | 0.732 / 0.729 | 0.95 (p=0.46) | weight of a: 1.02 (should be 1; LR p = 0.5; logL(U) − logL(g∘h only) = +1192.8) |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | ours_v2_beta1 | O | 59 | 0.525 | 0.507 | +1.34 (MC) | 1.000 / 0.982 | 20.00 (p=0.17) | weight of a: 0.03 (should be 0; LR p = 0.87; logL(g) − logL(g + a) = +100.5) |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1947 | 0.542 | 0.512 | +3.24 (z) | 0.727 / 0.724 | 1.09 (p=0.28) | weight of a: 1.00 (should be 1; LR p = 0.89; logL(U) − logL(g∘h only) = +1381.7) |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 53 | 0.472 | 0.477 | -0.21 (MC) | 0.943 / 0.955 | 1.15 (p=0.79) | weight of a: 0.04 (should be 0; LR p = 0.44; logL(g) − logL(g + a) = +41.5) |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | pbo_eubo | D | 2000 | 0.516 | 0.512 | +0.71 (z) | 0.906 / 0.904 | 1.01 (p=0.91) | weight of a: 1.03 (should be 1; LR p = 0.49; logL(U) − logL(g∘h only) = +514.8) |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 0.525 | 0.506 | +2.13 (z) | 0.736 / 0.733 | 1.13 (p=0.091) | weight of a: 1.03 (should be 1; LR p = 0.3; logL(U) − logL(g∘h only) = +1511.9) |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 0.542 | 0.521 | +2.41 (z) | 0.732 / 0.737 | 0.84 (p=0.015) | weight of a: 0.94 (should be 1; LR p = 0.048; logL(U) − logL(g∘h only) = +1256.7) |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 0.542 | 0.523 | +2.22 (z) | 0.749 / 0.742 | 1.13 (p=0.13) | weight of a: 1.01 (should be 1; LR p = 0.78; logL(U) − logL(g∘h only) = +1339.2) |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | bope | O | 2000 | 0.535 | 0.531 | +0.93 (z) | 0.952 / 0.946 | 1.03 (p=0.74) | weight of a: 0.03 (should be 0; LR p = 0.05; logL(g) − logL(g + a) = +881.7) |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | ours_v2_beta1 | D | 1939 | 0.550 | 0.531 | +2.12 (z) | 0.749 / 0.745 | 1.04 (p=0.51) | weight of a: 1.02 (should be 1; LR p = 0.67; logL(U) − logL(g∘h only) = +677.7) |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | ours_v2_beta1 | O | 61 | 0.623 | 0.606 | +0.73 (MC) | 0.984 / 0.962 | 1.23 (p=0.56) | weight of a: 0.04 (should be 0; LR p = 0.54; logL(g) − logL(g + a) = +113.7) |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1862 | 0.560 | 0.540 | +2.16 (z) | 0.738 / 0.742 | 1.07 (p=0.3) | weight of a: 1.05 (should be 1; LR p = 0.26; logL(U) − logL(g∘h only) = +758.4) |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 138 | 0.558 | 0.531 | +1.69 (MC) | 0.928 / 0.952 | 0.86 (p=0.49) | weight of a: 0.03 (should be 0; LR p = 0.54; logL(g) − logL(g + a) = +85.8) |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | pbo_eubo | D | 2000 | 0.540 | 0.524 | +3.01 (z) | 0.915 / 0.915 | 0.94 (p=0.46) | weight of a: 1.06 (should be 1; LR p = 0.44; logL(U) − logL(g∘h only) = +285.3) |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 0.545 | 0.530 | +1.76 (z) | 0.715 / 0.734 | 0.90 (p=0.091) | weight of a: 0.97 (should be 1; LR p = 0.54; logL(U) − logL(g∘h only) = +652.3) |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 0.553 | 0.534 | +2.23 (z) | 0.770 / 0.762 | 1.03 (p=0.62) | weight of a: 1.02 (should be 1; LR p = 0.54; logL(U) − logL(g∘h only) = +792.7) |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 0.552 | 0.531 | +2.53 (z) | 0.777 / 0.770 | 0.99 (p=0.86) | weight of a: 1.05 (should be 1; LR p = 0.23; logL(U) − logL(g∘h only) = +769.3) |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | bope | O | 2000 | 0.503 | 0.509 | -0.75 (z) | 0.859 / 0.862 | 1.07 (p=0.31) | weight of a: 0.00 (should be 0; LR p = 0.82; logL(g) − logL(g + a) = +2024.3) |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | ours_v2_beta1 | D | 1924 | 0.545 | 0.525 | +2.09 (z) | 0.709 / 0.711 | 1.02 (p=0.7) | weight of a: 1.05 (should be 1; LR p = 0.31; logL(U) − logL(g∘h only) = +421.0) |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | ours_v2_beta1 | O | 76 | 0.539 | 0.564 | -0.73 (MC) | 0.855 / 0.880 | 0.78 (p=0.25) | weight of a: 0.02 (should be 0; LR p = 0.83; logL(g) − logL(g + a) = +59.8) |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1919 | 0.544 | 0.526 | +1.77 (z) | 0.701 / 0.701 | 0.97 (p=0.64) | weight of a: 0.99 (should be 1; LR p = 0.85; logL(U) − logL(g∘h only) = +413.6) |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 81 | 0.457 | 0.503 | -1.65 (MC) | 0.914 / 0.912 | 0.86 (p=0.53) | weight of a: -0.12 (should be 0; LR p = 0.36; logL(g) − logL(g + a) = +68.2) |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | pbo_eubo | D | 2000 | 0.535 | 0.527 | +1.49 (z) | 0.902 / 0.903 | 1.07 (p=0.33) | weight of a: 0.94 (should be 1; LR p = 0.39; logL(U) − logL(g∘h only) = +188.3) |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 0.541 | 0.529 | +1.41 (z) | 0.727 / 0.729 | 0.96 (p=0.52) | weight of a: 0.96 (should be 1; LR p = 0.38; logL(U) − logL(g∘h only) = +455.6) |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 0.539 | 0.524 | +1.66 (z) | 0.730 / 0.722 | 1.03 (p=0.59) | weight of a: 1.07 (should be 1; LR p = 0.11; logL(U) − logL(g∘h only) = +473.2) |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 0.514 | 0.508 | +0.67 (z) | 0.739 / 0.728 | 1.10 (p=0.14) | weight of a: 1.06 (should be 1; LR p = 0.13; logL(U) − logL(g∘h only) = +492.2) |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | bope | O | 2000 | 0.523 | 0.522 | +0.28 (z) | 0.936 / 0.934 | 1.12 (p=0.26) | weight of a: -0.00 (should be 0; LR p = 0.68; logL(g) − logL(g + a) = +3241.9) |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | ours_v2_beta1 | D | 1928 | 0.558 | 0.537 | +2.51 (z) | 0.765 / 0.775 | 0.89 (p=0.073) | weight of a: 1.00 (should be 1; LR p = 0.91; logL(U) − logL(g∘h only) = +832.6) |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | ours_v2_beta1 | O | 72 | 0.694 | 0.713 | -1.55 (MC) | 0.972 / 0.985 | 1.10 (p=0.88) | weight of a: -0.14 (should be 0; LR p = 0.072; logL(g) − logL(g + a) = +110.3) |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1960 | 0.553 | 0.538 | +1.62 (z) | 0.764 / 0.756 | 1.12 (p=0.09) | weight of a: 1.02 (should be 1; LR p = 0.44; logL(U) − logL(g∘h only) = +820.5) |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 40 | 0.600 | 0.606 | -0.25 (MC) | 0.900 / 0.964 | 0.40 (p=0.044) | weight of a: 0.03 (should be 0; LR p = 0.63; logL(g) − logL(g + a) = +37.8) |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | pbo_eubo | D | 2000 | 0.524 | 0.518 | +1.10 (z) | 0.924 / 0.922 | 1.03 (p=0.66) | weight of a: 1.01 (should be 1; LR p = 0.85; logL(U) − logL(g∘h only) = +347.1) |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 0.546 | 0.534 | +1.40 (z) | 0.766 / 0.771 | 1.02 (p=0.74) | weight of a: 0.98 (should be 1; LR p = 0.48; logL(U) − logL(g∘h only) = +656.6) |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 0.543 | 0.528 | +2.02 (z) | 0.799 / 0.797 | 1.09 (p=0.17) | weight of a: 1.02 (should be 1; LR p = 0.43; logL(U) − logL(g∘h only) = +748.4) |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 0.542 | 0.527 | +1.95 (z) | 0.788 / 0.792 | 1.01 (p=0.83) | weight of a: 1.02 (should be 1; LR p = 0.5; logL(U) − logL(g∘h only) = +903.2) |

**Query quality**

| task | method | type | n | foregone (|gap| > 3 s) | median |gap| / s | near-duplicate | repeated pair | comparison designs on a cube vertex |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | bope | O | 2000 | 88 % | 16.9 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v2_beta1 | D | 1963 | 15 % | 0.5 | 0.0 % | 11 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v2_beta1 | O | 37 | 62 % | 7.4 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1972 | 16 % | 0.6 | 0.0 % | 9 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 28 | 82 % | 10.2 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_eubo | D | 2000 | 45 % | 2.2 | 0.0 % | 0 % | 5 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 18 % | 0.7 | 0.0 % | 6 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 15 % | 0.5 | 0.0 % | 9 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 17 % | 0.6 | 0.0 % | 11 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | bope | O | 2000 | 93 % | 18.8 | 0.0 % | 0 % | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v2_beta1 | D | 1917 | 22 % | 0.7 | 0.0 % | 9 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v2_beta1 | O | 83 | 88 % | 10.3 | 0.0 % | 0 % | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1904 | 23 % | 0.7 | 0.0 % | 6 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 96 | 73 % | 9.4 | 9.4 % | 8 % | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_eubo | D | 2000 | 57 % | 6.0 | 0.0 % | 0 % | 2 % |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 22 % | 0.7 | 0.0 % | 10 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 24 % | 0.8 | 0.0 % | 9 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 30 % | 0.9 | 0.0 % | 14 % | 0 % |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | bope | O | 2000 | 93 % | 16.4 | 0.0 % | 0 % | – |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | ours_v2_beta1 | D | 1947 | 16 % | 0.4 | 0.0 % | 14 % | 0 % |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | ours_v2_beta1 | O | 53 | 98 % | 7.3 | 0.0 % | 0 % | – |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1933 | 16 % | 0.4 | 0.0 % | 17 % | 0 % |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 67 | 100 % | 9.1 | 0.0 % | 0 % | – |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | pbo_eubo | D | 2000 | 62 % | 13.6 | 0.0 % | 0 % | 19 % |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 18 % | 0.4 | 0.0 % | 12 % | 1 % |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 17 % | 0.4 | 0.0 % | 17 % | 0 % |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 20 % | 0.4 | 0.0 % | 18 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | bope | O | 2000 | 76 % | 10.9 | 0.0 % | 0 % | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1 | D | 1974 | 21 % | 0.3 | 0.0 % | 16 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1 | O | 26 | 50 % | 3.8 | 0.0 % | 4 % | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1972 | 24 % | 0.5 | 0.0 % | 18 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 28 | 89 % | 14.2 | 0.0 % | 18 % | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_eubo | D | 2000 | 73 % | 36.3 | 0.0 % | 0 % | 16 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 22 % | 0.5 | 0.0 % | 12 % | 1 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 21 % | 0.4 | 0.0 % | 19 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 28 % | 0.6 | 0.0 % | 17 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | bope | O | 2000 | 85 % | 15.8 | 0.0 % | 0 % | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1 | D | 1935 | 26 % | 0.6 | 0.0 % | 17 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1 | O | 65 | 88 % | 7.5 | 0.0 % | 0 % | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1911 | 28 % | 0.7 | 0.0 % | 17 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 89 | 87 % | 7.3 | 0.0 % | 0 % | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_eubo | D | 2000 | 75 % | 30.5 | 0.0 % | 0 % | 10 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 26 % | 0.7 | 0.0 % | 15 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 34 % | 0.9 | 0.0 % | 22 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 34 % | 0.9 | 0.0 % | 21 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | bope | O | 2000 | 81 % | 14.3 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1 | D | 1949 | 25 % | 0.6 | 0.0 % | 19 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1 | O | 51 | 88 % | 8.5 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1862 | 28 % | 0.7 | 0.0 % | 19 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 138 | 92 % | 11.8 | 2.9 % | 1 % | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | pbo_eubo | D | 2000 | 72 % | 52.0 | 0.0 % | 0 % | 8 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 27 % | 0.7 | 0.0 % | 15 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 30 % | 0.7 | 0.0 % | 21 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 26 % | 0.5 | 0.0 % | 21 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | bope | O | 2000 | 84 % | 14.5 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | D | 1941 | 33 % | 1.2 | 0.0 % | 12 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | O | 59 | 63 % | 4.8 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1938 | 33 % | 1.1 | 0.0 % | 11 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 62 | 63 % | 4.0 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_eubo | D | 2000 | 65 % | 8.0 | 0.0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 32 % | 1.0 | 0.0 % | 11 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 41 % | 1.7 | 0.0 % | 14 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 39 % | 1.5 | 0.0 % | 14 % | 0 % |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | bope | O | 2000 | 82 % | 17.8 | 0.0 % | 0 % | – |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | ours_v2_beta1 | D | 1957 | 14 % | 0.5 | 0.0 % | 8 % | 0 % |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | ours_v2_beta1 | O | 43 | 74 % | 8.1 | 0.0 % | 0 % | – |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1957 | 14 % | 0.4 | 0.0 % | 10 % | 0 % |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 43 | 72 % | 6.0 | 0.0 % | 0 % | – |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | pbo_eubo | D | 2000 | 34 % | 0.8 | 0.0 % | 0 % | 3 % |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 14 % | 0.4 | 0.0 % | 9 % | 0 % |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 13 % | 0.4 | 0.0 % | 11 % | 0 % |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 16 % | 0.5 | 0.0 % | 13 % | 0 % |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | bope | O | 2000 | 91 % | 21.4 | 0.0 % | 0 % | – |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | ours_v2_beta1 | D | 1917 | 20 % | 0.7 | 0.0 % | 10 % | 0 % |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | ours_v2_beta1 | O | 83 | 90 % | 10.7 | 0.0 % | 0 % | – |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1914 | 21 % | 0.7 | 0.9 % | 9 % | 0 % |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 86 | 73 % | 11.3 | 3.5 % | 1 % | – |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | pbo_eubo | D | 2000 | 50 % | 3.1 | 0.0 % | 0 % | 2 % |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 20 % | 0.7 | 0.0 % | 8 % | 0 % |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 24 % | 0.7 | 0.0 % | 10 % | 0 % |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 21 % | 0.7 | 0.2 % | 8 % | 0 % |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | bope | O | 2000 | 55 % | 5.6 | 0.0 % | 0 % | – |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | ours_v2_beta1 | D | 1895 | 20 % | 0.7 | 0.0 % | 9 % | 0 % |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | ours_v2_beta1 | O | 105 | 63 % | 4.5 | 0.0 % | 0 % | – |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1926 | 21 % | 0.7 | 0.0 % | 12 % | 0 % |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 74 | 80 % | 8.0 | 0.0 % | 0 % | – |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | pbo_eubo | D | 2000 | 52 % | 3.5 | 0.0 % | 0 % | 1 % |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 20 % | 0.7 | 0.0 % | 9 % | 0 % |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 22 % | 0.7 | 0.0 % | 13 % | 0 % |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 28 % | 0.8 | 0.0 % | 15 % | 0 % |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | bope | O | 2000 | 60 % | 4.8 | 0.0 % | 0 % | – |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | ours_v2_beta1 | D | 1932 | 16 % | 0.4 | 0.0 % | 15 % | 0 % |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | ours_v2_beta1 | O | 68 | 74 % | 4.5 | 0.0 % | 3 % | – |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1908 | 17 % | 0.5 | 0.0 % | 14 % | 0 % |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 92 | 64 % | 4.4 | 0.0 % | 0 % | – |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | pbo_eubo | D | 2000 | 58 % | 8.1 | 0.0 % | 0 % | 12 % |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 16 % | 0.4 | 0.0 % | 11 % | 1 % |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 24 % | 0.5 | 0.0 % | 20 % | 0 % |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 24 % | 0.5 | 0.0 % | 20 % | 0 % |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | bope | O | 2000 | 67 % | 10.6 | 0.0 % | 0 % | – |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | ours_v2_beta1 | D | 1960 | 21 % | 0.6 | 0.0 % | 17 % | 0 % |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | ours_v2_beta1 | O | 40 | 70 % | 6.8 | 0.0 % | 0 % | – |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1916 | 23 % | 0.5 | 0.0 % | 15 % | 0 % |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 84 | 86 % | 6.3 | 0.0 % | 12 % | – |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | pbo_eubo | D | 2000 | 68 % | 29.2 | 0.0 % | 0 % | 8 % |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 23 % | 0.5 | 0.0 % | 15 % | 0 % |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 23 % | 0.5 | 0.0 % | 18 % | 0 % |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 24 % | 0.6 | 0.0 % | 19 % | 0 % |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | bope | O | 2000 | 53 % | 4.1 | 0.0 % | 0 % | – |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | ours_v2_beta1 | D | 1926 | 23 % | 0.7 | 0.0 % | 12 % | 0 % |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | ours_v2_beta1 | O | 74 | 73 % | 4.4 | 0.0 % | 7 % | – |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1918 | 20 % | 0.7 | 0.0 % | 15 % | 0 % |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 82 | 78 % | 5.1 | 0.0 % | 4 % | – |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | pbo_eubo | D | 2000 | 63 % | 6.9 | 0.0 % | 0 % | 1 % |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 22 % | 0.8 | 0.0 % | 9 % | 0 % |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 24 % | 0.6 | 0.0 % | 14 % | 0 % |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 29 % | 0.8 | 0.0 % | 17 % | 0 % |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | bope | O | 2000 | 72 % | 12.4 | 0.0 % | 0 % | – |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | ours_v2_beta1 | D | 1885 | 29 % | 0.7 | 0.0 % | 19 % | 0 % |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | ours_v2_beta1 | O | 115 | 94 % | 8.2 | 0.0 % | 1 % | – |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1926 | 25 % | 0.5 | 0.0 % | 20 % | 0 % |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 74 | 85 % | 8.9 | 0.0 % | 0 % | – |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | pbo_eubo | D | 2000 | 73 % | 25.3 | 0.0 % | 0 % | 8 % |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 27 % | 0.7 | 0.0 % | 16 % | 0 % |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 40 % | 1.5 | 0.0 % | 24 % | 0 % |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 34 % | 0.9 | 0.0 % | 22 % | 0 % |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | bope | O | 2000 | 80 % | 30.2 | 0.0 % | 0 % | – |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | ours_v2_beta1 | D | 1901 | 22 % | 0.6 | 0.0 % | 6 % | 0 % |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | ours_v2_beta1 | O | 99 | 94 % | 18.6 | 0.0 % | 0 % | – |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1889 | 22 % | 0.7 | 0.2 % | 8 % | 0 % |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 111 | 77 % | 13.4 | 16.2 % | 15 % | – |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | pbo_eubo | D | 2000 | 50 % | 2.9 | 0.0 % | 0 % | 1 % |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 22 % | 0.6 | 0.0 % | 10 % | 0 % |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 25 % | 0.7 | 0.0 % | 8 % | 0 % |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 27 % | 0.8 | 0.9 % | 10 % | 0 % |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | bope | O | 2000 | 73 % | 15.9 | 0.0 % | 0 % | – |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | ours_v2_beta1 | D | 1972 | 15 % | 0.6 | 0.0 % | 10 % | 0 % |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | ours_v2_beta1 | O | 28 | 89 % | 11.5 | 0.0 % | 0 % | – |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1971 | 17 % | 0.6 | 0.0 % | 8 % | 0 % |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 29 | 86 % | 16.1 | 0.0 % | 0 % | – |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | pbo_eubo | D | 2000 | 41 % | 1.6 | 0.0 % | 0 % | 5 % |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 18 % | 0.7 | 0.0 % | 10 % | 0 % |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 16 % | 0.4 | 0.0 % | 13 % | 0 % |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 16 % | 0.5 | 0.0 % | 10 % | 0 % |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | bope | O | 2000 | 84 % | 24.1 | 0.0 % | 0 % | – |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | ours_v2_beta1 | D | 1930 | 19 % | 0.6 | 0.0 % | 13 % | 0 % |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | ours_v2_beta1 | O | 70 | 86 % | 11.5 | 0.0 % | 0 % | – |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1927 | 19 % | 0.6 | 0.0 % | 14 % | 0 % |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 73 | 75 % | 7.7 | 2.7 % | 3 % | – |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | pbo_eubo | D | 2000 | 69 % | 18.8 | 0.0 % | 0 % | 9 % |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 20 % | 0.6 | 0.0 % | 12 % | 0 % |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 20 % | 0.6 | 0.0 % | 14 % | 0 % |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 20 % | 0.6 | 0.0 % | 12 % | 0 % |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | bope | O | 2000 | 82 % | 19.6 | 0.0 % | 0 % | – |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | ours_v2_beta1 | D | 1960 | 32 % | 1.0 | 0.0 % | 11 % | 0 % |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | ours_v2_beta1 | O | 40 | 85 % | 13.6 | 0.0 % | 0 % | – |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1917 | 32 % | 1.0 | 0.0 % | 8 % | 0 % |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 83 | 82 % | 12.1 | 0.0 % | 0 % | – |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | pbo_eubo | D | 2000 | 65 % | 11.8 | 0.0 % | 0 % | 2 % |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 32 % | 1.0 | 0.0 % | 10 % | 0 % |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 34 % | 1.1 | 0.0 % | 11 % | 0 % |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 35 % | 1.2 | 0.0 % | 11 % | 0 % |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | bope | O | 2000 | 78 % | 17.9 | 0.0 % | 0 % | – |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | ours_v2_beta1 | D | 1869 | 25 % | 0.5 | 0.0 % | 16 % | 0 % |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | ours_v2_beta1 | O | 131 | 94 % | 15.9 | 0.0 % | 28 % | – |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1988 | 24 % | 0.6 | 0.0 % | 12 % | 0 % |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 12 | 75 % | 11.2 | 0.0 % | 0 % | – |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | pbo_eubo | D | 2000 | 72 % | 37.5 | 0.0 % | 0 % | 15 % |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 27 % | 0.7 | 0.0 % | 10 % | 0 % |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 22 % | 0.4 | 0.0 % | 17 % | 0 % |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 28 % | 0.7 | 0.0 % | 16 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | bope | O | 2000 | 78 % | 24.7 | 0.0 % | 0 % | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1 | D | 1892 | 34 % | 1.0 | 0.0 % | 15 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1 | O | 108 | 92 % | 15.2 | 0.0 % | 5 % | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1906 | 33 % | 0.9 | 0.0 % | 12 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 94 | 95 % | 8.4 | 0.0 % | 16 % | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_eubo | D | 2000 | 67 % | 13.2 | 0.0 % | 0 % | 3 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 31 % | 0.9 | 0.0 % | 14 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 36 % | 1.2 | 0.0 % | 14 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 50 % | 2.9 | 0.0 % | 22 % | 0 % |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | bope | O | 2000 | 78 % | 11.3 | 0.0 % | 0 % | – |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | ours_v2_beta1 | D | 1941 | 25 % | 0.6 | 0.0 % | 17 % | 0 % |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | ours_v2_beta1 | O | 59 | 93 % | 14.8 | 0.0 % | 41 % | – |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1947 | 26 % | 0.6 | 0.0 % | 19 % | 0 % |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 53 | 83 % | 8.2 | 0.0 % | 0 % | – |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | pbo_eubo | D | 2000 | 70 % | 35.5 | 0.0 % | 0 % | 8 % |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 26 % | 0.7 | 0.0 % | 15 % | 0 % |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 29 % | 0.7 | 0.0 % | 22 % | 0 % |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 31 % | 0.7 | 0.0 % | 22 % | 0 % |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | bope | O | 2000 | 82 % | 10.5 | 0.0 % | 0 % | – |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | ours_v2_beta1 | D | 1939 | 25 % | 0.8 | 0.0 % | 12 % | 0 % |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | ours_v2_beta1 | O | 61 | 79 % | 5.9 | 0.0 % | 0 % | – |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1862 | 26 % | 0.8 | 0.0 % | 13 % | 0 % |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 138 | 75 % | 6.8 | 0.0 % | 0 % | – |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | pbo_eubo | D | 2000 | 72 % | 12.4 | 0.0 % | 0 % | 5 % |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 24 % | 0.8 | 0.0 % | 15 % | 0 % |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 30 % | 1.0 | 0.0 % | 14 % | 0 % |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 34 % | 1.1 | 0.0 % | 19 % | 0 % |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | bope | O | 2000 | 53 % | 4.1 | 0.0 % | 0 % | – |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | ours_v2_beta1 | D | 1924 | 18 % | 0.6 | 0.0 % | 14 % | 0 % |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | ours_v2_beta1 | O | 76 | 57 % | 3.3 | 0.0 % | 0 % | – |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1919 | 16 % | 0.6 | 0.0 % | 18 % | 0 % |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 81 | 62 % | 3.9 | 0.0 % | 1 % | – |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | pbo_eubo | D | 2000 | 66 % | 7.6 | 0.0 % | 0 % | 6 % |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 19 % | 0.8 | 0.0 % | 15 % | 0 % |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 19 % | 0.7 | 0.0 % | 14 % | 0 % |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 24 % | 0.7 | 0.0 % | 20 % | 0 % |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | bope | O | 2000 | 78 % | 24.7 | 0.0 % | 0 % | – |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | ours_v2_beta1 | D | 1928 | 31 % | 1.1 | 0.0 % | 11 % | 0 % |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | ours_v2_beta1 | O | 72 | 93 % | 17.7 | 0.0 % | 0 % | – |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | ours_v2_beta1_exacth | D | 1960 | 30 % | 0.9 | 0.0 % | 16 % | 0 % |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | ours_v2_beta1_exacth | O | 40 | 85 % | 15.5 | 0.0 % | 0 % | – |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | pbo_eubo | D | 2000 | 73 % | 15.9 | 0.0 % | 0 % | 5 % |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | pbo_v2_beta1 | D | 2000 | 28 % | 1.1 | 0.0 % | 14 % | 0 % |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | sim_design_composite_v2_beta1 | D | 2000 | 40 % | 1.7 | 0.0 % | 18 % | 0 % |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | D | 2000 | 37 % | 1.4 | 0.0 % | 20 % | 0 % |

**Binned reliability, all O-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 18561 | 0.001 | 0.000 | -1.84 |
| [0.02, 0.10) | 1332 | 0.055 | 0.052 | -0.44 |
| [0.10, 0.30) | 2024 | 0.198 | 0.198 | +0.01 |
| [0.30, 0.50) | 3067 | 0.414 | 0.418 | +0.36 |
| [0.50, 0.70) | 3154 | 0.583 | 0.585 | +0.17 |
| [0.70, 0.90) | 1981 | 0.801 | 0.814 | +1.39 |
| [0.90, 0.98) | 1415 | 0.945 | 0.954 | +1.44 |
| [0.98, 1.00) | 19869 | 0.999 | 1.000 | +1.16 |

**Binned reliability, all D-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 34985 | 0.002 | 0.002 | -1.86 |
| [0.02, 0.10) | 10352 | 0.055 | 0.050 | -2.08 |
| [0.10, 0.30) | 21989 | 0.209 | 0.207 | -0.50 |
| [0.30, 0.50) | 70290 | 0.424 | 0.455 | +16.85 |
| [0.50, 0.70) | 70463 | 0.576 | 0.608 | +17.48 |
| [0.70, 0.90) | 22112 | 0.792 | 0.796 | +1.43 |
| [0.90, 0.98) | 10619 | 0.945 | 0.944 | -0.49 |
| [0.98, 1.00) | 43787 | 0.998 | 0.999 | +0.83 |

## C. Information access and budgets — WARN

- **WARN** exact_h runs present ({'ours_v2_beta1_exacth': 480, 'sim_design_composite_v2_beta1_exacth': 480}): these read the TRUE h(x) at any design without a simulation being counted (N_S = 0 in the log). They are diagnostics with unlimited simulator access, not methods at the protocol's budget; never rank them with the others
- **WARN** RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '60.0', 'ours_v2_beta1': '21.8', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '20.9', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '66.0', 'ours_v2_beta1': '27.5', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '30.5', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '60.0', 'ours_v2_beta1': '24.9', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '29.1', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '58.0', 'ours_v2_beta1': '21.4', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '19.1', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '62.0', 'ours_v2_beta1': '35.5', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '40.6', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '60.0', 'ours_v2_beta1': '23.9', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '23.9', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '66.0', 'ours_v2_beta1': '26.1', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '33.9', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '60.0', 'ours_v2_beta1': '24.6', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '24.9', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '66.0', 'ours_v2_beta1': '29.2', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '34.1', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '66.0', 'ours_v2_beta1': '28.9', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '32.2', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '58.0', 'ours_v2_beta1': '21.9', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '25.1', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '60.0', 'ours_v2_beta1': '25.0', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '21.1', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '64.0', 'ours_v2_beta1': '35.0', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '44.2', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '62.0', 'ours_v2_beta1': '33.2', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '35.0', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '66.0', 'ours_v2_beta1': '26.4', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '26.3', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '60.0', 'ours_v2_beta1': '21.5', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '23.8', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '62.0', 'ours_v2_beta1': '30.0', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '34.1', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '66.0', 'ours_v2_beta1': '28.4', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '25.4', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '58.0', 'ours_v2_beta1': '20.6', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '21.8', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '64.0', 'ours_v2_beta1': '36.0', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '33.5', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '60.0', 'ours_v2_beta1': '23.4', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '25.2', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '64.0', 'ours_v2_beta1': '34.8', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '34.9', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE42/priority/held_back/lam=1.82/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '64.0', 'ours_v2_beta1': '37.2', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '41.9', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '64.0', 'ours_v2_beta1': '34.8', 'ours_v2_beta1_exacth': '0.0', 'sim_design_composite_v2_beta1': '36.9', 'sim_design_composite_v2_beta1_exacth': '0.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **NA** λ-invariance of methods without design comparisons: no such method was run independently at two values of λ in this directory
- **PASS** per-run information access, counts and budgets: 0 violation(s) in 3840 runs
- **PASS** initial designs identical across methods (and λ) for the same problem/dimension/seed: 480/480 (problem, seed) cells consistent

**Query counts per task and method (mean [min–max] over seeds)**

| task | method | runs | N_S | N_O | N_D |
| --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | bope | 20 | 60.0 [60–60] | 100.0 [100–100] | 0.0 [0–0] |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | oracle | 20 | 110.0 [110–110] | 0.0 [0–0] | 0.0 [0–0] |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v2_beta1 | 20 | 21.8 [15–32] | 1.9 [0–5] | 98.2 [95–100] |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0 [0–0] | 1.4 [0–7] | 98.6 [93–100] |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 20.9 [14–36] | 0.0 [0–0] | 100.0 [100–100] |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | bope | 20 | 66.0 [66–66] | 100.0 [100–100] | 0.0 [0–0] |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | oracle | 20 | 116.0 [116–116] | 0.0 [0–0] | 0.0 [0–0] |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v2_beta1 | 20 | 27.5 [18–53] | 4.2 [0–10] | 95.8 [90–100] |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0 [0–0] | 4.8 [1–15] | 95.2 [85–99] |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 30.5 [21–66] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | bope | 20 | 60.0 [60–60] | 100.0 [100–100] | 0.0 [0–0] |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | oracle | 20 | 110.0 [110–110] | 0.0 [0–0] | 0.0 [0–0] |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | ours_v2_beta1 | 20 | 24.9 [18–58] | 2.6 [1–6] | 97.3 [94–99] |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0 [0–0] | 3.4 [1–9] | 96.7 [91–99] |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 29.1 [15–60] | 0.0 [0–0] | 100.0 [100–100] |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | bope | 20 | 58.0 [58–58] | 100.0 [100–100] | 0.0 [0–0] |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | oracle | 20 | 108.0 [108–108] | 0.0 [0–0] | 0.0 [0–0] |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1 | 20 | 21.4 [11–51] | 1.3 [0–6] | 98.7 [94–100] |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0 [0–0] | 1.4 [0–20] | 98.6 [80–100] |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 19.1 [11–32] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | bope | 20 | 62.0 [62–62] | 100.0 [100–100] | 0.0 [0–0] |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | oracle | 20 | 112.0 [112–112] | 0.0 [0–0] | 0.0 [0–0] |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1 | 20 | 35.5 [18–62] | 3.2 [0–22] | 96.8 [78–100] |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0 [0–0] | 4.5 [1–14] | 95.5 [86–99] |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 40.6 [20–62] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | bope | 20 | 60.0 [60–60] | 100.0 [100–100] | 0.0 [0–0] |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | oracle | 20 | 110.0 [110–110] | 0.0 [0–0] | 0.0 [0–0] |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1 | 20 | 23.9 [17–38] | 2.5 [0–13] | 97.5 [87–100] |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0 [0–0] | 6.9 [0–62] | 93.1 [38–100] |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 23.9 [16–60] | 0.0 [0–0] | 100.0 [100–100] |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | bope | 20 | 66.0 [66–66] | 100.0 [100–100] | 0.0 [0–0] |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | oracle | 20 | 116.0 [116–116] | 0.0 [0–0] | 0.0 [0–0] |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | 20 | 26.1 [19–35] | 3.0 [0–14] | 97.0 [86–100] |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0 [0–0] | 3.1 [1–9] | 96.9 [91–99] |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 33.9 [20–66] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | bope | 20 | 60.0 [60–60] | 100.0 [100–100] | 0.0 [0–0] |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | oracle | 20 | 110.0 [110–110] | 0.0 [0–0] | 0.0 [0–0] |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | ours_v2_beta1 | 20 | 24.6 [15–58] | 2.1 [0–10] | 97.8 [90–100] |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0 [0–0] | 2.1 [0–6] | 97.8 [94–100] |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 24.9 [14–60] | 0.0 [0–0] | 100.0 [100–100] |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | bope | 20 | 66.0 [66–66] | 100.0 [100–100] | 0.0 [0–0] |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | oracle | 20 | 116.0 [116–116] | 0.0 [0–0] | 0.0 [0–0] |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | ours_v2_beta1 | 20 | 29.2 [19–66] | 4.2 [1–8] | 95.8 [92–99] |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0 [0–0] | 4.3 [0–9] | 95.7 [91–100] |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 34.1 [21–66] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | bope | 20 | 66.0 [66–66] | 100.0 [100–100] | 0.0 [0–0] |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | oracle | 20 | 116.0 [116–116] | 0.0 [0–0] | 0.0 [0–0] |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | ours_v2_beta1 | 20 | 28.9 [20–59] | 5.2 [1–28] | 94.8 [72–99] |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0 [0–0] | 3.7 [1–9] | 96.3 [91–99] |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 32.2 [22–66] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | bope | 20 | 58.0 [58–58] | 100.0 [100–100] | 0.0 [0–0] |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | oracle | 20 | 108.0 [108–108] | 0.0 [0–0] | 0.0 [0–0] |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | ours_v2_beta1 | 20 | 21.9 [14–58] | 3.4 [0–21] | 96.6 [79–100] |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0 [0–0] | 4.6 [0–48] | 95.4 [52–100] |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 25.1 [14–58] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | bope | 20 | 60.0 [60–60] | 100.0 [100–100] | 0.0 [0–0] |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | oracle | 20 | 110.0 [110–110] | 0.0 [0–0] | 0.0 [0–0] |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | ours_v2_beta1 | 20 | 25.0 [16–60] | 2.0 [0–5] | 98.0 [95–100] |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0 [0–0] | 4.2 [0–38] | 95.8 [62–100] |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 21.1 [13–60] | 0.0 [0–0] | 100.0 [100–100] |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | bope | 20 | 64.0 [64–64] | 100.0 [100–100] | 0.0 [0–0] |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | oracle | 20 | 114.0 [114–114] | 0.0 [0–0] | 0.0 [0–0] |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | ours_v2_beta1 | 20 | 35.0 [26–64] | 3.7 [0–23] | 96.3 [77–100] |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0 [0–0] | 4.1 [0–16] | 95.9 [84–100] |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 44.2 [24–64] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | bope | 20 | 62.0 [62–62] | 100.0 [100–100] | 0.0 [0–0] |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | oracle | 20 | 112.0 [112–112] | 0.0 [0–0] | 0.0 [0–0] |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | ours_v2_beta1 | 20 | 33.2 [19–62] | 5.8 [0–49] | 94.2 [51–100] |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0 [0–0] | 3.7 [0–10] | 96.3 [90–100] |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 35.0 [18–62] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | bope | 20 | 66.0 [66–66] | 100.0 [100–100] | 0.0 [0–0] |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | oracle | 20 | 116.0 [116–116] | 0.0 [0–0] | 0.0 [0–0] |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | ours_v2_beta1 | 20 | 26.4 [18–40] | 5.0 [1–11] | 95.0 [89–99] |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0 [0–0] | 5.5 [2–25] | 94.5 [75–98] |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 26.3 [18–66] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | bope | 20 | 60.0 [60–60] | 100.0 [100–100] | 0.0 [0–0] |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | oracle | 20 | 110.0 [110–110] | 0.0 [0–0] | 0.0 [0–0] |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | ours_v2_beta1 | 20 | 21.5 [17–27] | 1.4 [0–4] | 98.6 [96–100] |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0 [0–0] | 1.4 [0–6] | 98.5 [94–100] |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 23.8 [17–50] | 0.0 [0–0] | 100.0 [100–100] |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | bope | 20 | 62.0 [62–62] | 100.0 [100–100] | 0.0 [0–0] |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | oracle | 20 | 112.0 [112–112] | 0.0 [0–0] | 0.0 [0–0] |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | ours_v2_beta1 | 20 | 30.0 [20–62] | 3.5 [1–7] | 96.5 [93–99] |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0 [0–0] | 3.6 [0–7] | 96.3 [93–100] |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 34.1 [16–62] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | bope | 20 | 66.0 [66–66] | 100.0 [100–100] | 0.0 [0–0] |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | oracle | 20 | 116.0 [116–116] | 0.0 [0–0] | 0.0 [0–0] |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | ours_v2_beta1 | 20 | 28.4 [20–59] | 2.0 [0–6] | 98.0 [94–100] |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0 [0–0] | 4.2 [0–11] | 95.8 [89–100] |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 25.4 [20–33] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | bope | 20 | 58.0 [58–58] | 100.0 [100–100] | 0.0 [0–0] |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | oracle | 20 | 108.0 [108–108] | 0.0 [0–0] | 0.0 [0–0] |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | ours_v2_beta1 | 20 | 20.6 [11–58] | 6.5 [0–54] | 93.5 [46–100] |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0 [0–0] | 0.6 [0–4] | 99.4 [96–100] |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 21.8 [11–58] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | bope | 20 | 64.0 [64–64] | 100.0 [100–100] | 0.0 [0–0] |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | oracle | 20 | 114.0 [114–114] | 0.0 [0–0] | 0.0 [0–0] |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1 | 20 | 36.0 [23–64] | 5.4 [1–37] | 94.6 [63–99] |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0 [0–0] | 4.7 [0–40] | 95.3 [60–100] |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 33.5 [19–64] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | bope | 20 | 60.0 [60–60] | 100.0 [100–100] | 0.0 [0–0] |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | oracle | 20 | 110.0 [110–110] | 0.0 [0–0] | 0.0 [0–0] |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | ours_v2_beta1 | 20 | 23.4 [16–58] | 3.0 [0–34] | 97.0 [66–100] |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0 [0–0] | 2.6 [0–17] | 97.3 [83–100] |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 25.2 [15–60] | 0.0 [0–0] | 100.0 [100–100] |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | bope | 20 | 64.0 [64–64] | 100.0 [100–100] | 0.0 [0–0] |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | oracle | 20 | 114.0 [114–114] | 0.0 [0–0] | 0.0 [0–0] |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | ours_v2_beta1 | 20 | 34.8 [26–64] | 3.0 [1–7] | 97.0 [93–99] |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0 [0–0] | 6.9 [1–45] | 93.1 [55–99] |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 34.9 [19–64] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | bope | 20 | 64.0 [64–64] | 100.0 [100–100] | 0.0 [0–0] |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | oracle | 20 | 114.0 [114–114] | 0.0 [0–0] | 0.0 [0–0] |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | ours_v2_beta1 | 20 | 37.2 [21–64] | 3.8 [0–8] | 96.2 [92–100] |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0 [0–0] | 4.0 [0–11] | 96.0 [89–100] |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 41.9 [23–64] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | bope | 20 | 64.0 [64–64] | 100.0 [100–100] | 0.0 [0–0] |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | oracle | 20 | 114.0 [114–114] | 0.0 [0–0] | 0.0 [0–0] |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | ours_v2_beta1 | 20 | 34.8 [18–64] | 3.6 [1–10] | 96.4 [90–99] |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0.0 [0–0] | 2.0 [0–5] | 98.0 [95–100] |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 36.9 [24–64] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |

## D. Completeness, balance, mixtures — WARN

- **WARN** mixed engines in one directory: {'pilot': ['bope', 'pbo_eubo'], 'oracle': ['oracle'], 'v2': ['ours_v2_beta1', 'ours_v2_beta1_exacth', 'pbo_v2_beta1', 'sim_design_composite_v2_beta1', 'sim_design_composite_v2_beta1_exacth']}
- **WARN** run options vary within the directory: {'a_coords': ['[0, 1, 2]', '[0, 1]']}
- **NA** no task list given (--tasks): cells or whole methods/problems that never produced a log cannot be detected, only imbalance among what is present
- PASS × 28 (e.g. 3840/3840 logs have the full checkpoint sequence)

**Seeds present per task and method**

| task | method | n | seeds | missing vs union |
| --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |

## E. Model health — WARN

- **WARN** pbo_eubo: fit exceptions 2, other fit events {'map_failed': 1}
- **WARN** RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100: ours_v2_beta1 has not learned the unmeasured part: corr(â, a) = 0.29 at the final checkpoint
- **WARN** RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100: ours_v2_beta1_exacth has not learned the unmeasured part: corr(â, a) = 0.25 at the final checkpoint
- **WARN** RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100: sim_design_composite_v2_beta1 has not learned the unmeasured part: corr(â, a) = 0.24 at the final checkpoint
- **WARN** RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100: sim_design_composite_v2_beta1_exacth has not learned the unmeasured part: corr(â, a) = 0.20 at the final checkpoint
- **WARN** RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 5 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.34; ours_v2_beta1: slope_gh = 0.43, slope_a = 0.38; ours_v2_beta1_exacth: slope_gh = 0.44, slope_a = 0.41; sim_design_composite_v2_beta1: slope_gh = 0.30, slope_a = 0.38; sim_design_composite_v2_beta1_exacth: slope_gh = 0.50, slope_a = 0.47
- **WARN** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 6 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.35; ours_v2_beta1: slope_U = 0.42, slope_gh = 0.32, slope_a = 0.39; ours_v2_beta1_exacth: slope_U = 0.39, slope_gh = 0.35, slope_a = 0.31; pbo_v2_beta1: slope_U = 0.34; sim_design_composite_v2_beta1: slope_U = 0.32, slope_gh = 0.27, slope_a = 0.27; sim_design_composite_v2_beta1_exacth: slope_gh = 0.29
- **WARN** RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 6 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.47; ours_v2_beta1: slope_gh = 0.43; ours_v2_beta1_exacth: slope_gh = 0.42; pbo_v2_beta1: slope_U = 0.33; sim_design_composite_v2_beta1: slope_gh = 0.19; sim_design_composite_v2_beta1_exacth: slope_gh = 0.22
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 6 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.35; ours_v2_beta1: slope_gh = 0.14; ours_v2_beta1_exacth: slope_gh = 0.32, slope_a = 0.47; pbo_v2_beta1: slope_U = 0.25; sim_design_composite_v2_beta1: slope_gh = 0.14; sim_design_composite_v2_beta1_exacth: slope_U = 0.48, slope_gh = 0.30, slope_a = 0.40
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 6 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.44; ours_v2_beta1: slope_gh = 0.34; ours_v2_beta1_exacth: slope_U = 0.38, slope_gh = 0.32, slope_a = 0.36; pbo_v2_beta1: slope_U = 0.28; sim_design_composite_v2_beta1: slope_gh = 0.05; sim_design_composite_v2_beta1_exacth: slope_U = 0.48, slope_gh = 0.05, slope_a = 0.48
- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 6 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.31; ours_v2_beta1: slope_U = 0.32, slope_gh = 0.36, slope_a = 0.31; ours_v2_beta1_exacth: slope_U = 0.33, slope_gh = 0.42, slope_a = 0.32; pbo_v2_beta1: slope_U = 0.19; sim_design_composite_v2_beta1: slope_U = 0.40, slope_gh = 0.33, slope_a = 0.42; sim_design_composite_v2_beta1_exacth: slope_U = 0.34, slope_gh = 0.31, slope_a = 0.35
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 6 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.33; ours_v2_beta1: slope_U = 0.48, slope_gh = 0.46, slope_a = 0.49; ours_v2_beta1_exacth: slope_gh = 0.49; pbo_v2_beta1: slope_U = 0.29; sim_design_composite_v2_beta1: slope_gh = 0.35; sim_design_composite_v2_beta1_exacth: slope_U = 0.48, slope_gh = 0.37, slope_a = 0.48
- **WARN** RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 5 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.36; ours_v2_beta1: slope_gh = 0.43, slope_a = 0.39; ours_v2_beta1_exacth: slope_gh = 0.33, slope_a = 0.32; sim_design_composite_v2_beta1: slope_gh = 0.39, slope_a = 0.41; sim_design_composite_v2_beta1_exacth: slope_gh = 0.36, slope_a = 0.44
- **WARN** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 6 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.32; ours_v2_beta1: slope_U = 0.44, slope_gh = 0.35, slope_a = 0.44; ours_v2_beta1_exacth: slope_gh = 0.31; pbo_v2_beta1: slope_U = 0.21; sim_design_composite_v2_beta1: slope_gh = 0.13; sim_design_composite_v2_beta1_exacth: slope_gh = 0.25
- **WARN** RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 6 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.34; ours_v2_beta1: slope_gh = 0.49; ours_v2_beta1_exacth: slope_gh = 0.32; pbo_v2_beta1: slope_U = 0.32; sim_design_composite_v2_beta1: slope_gh = 0.26; sim_design_composite_v2_beta1_exacth: slope_gh = 0.22
- **WARN** RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 5 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_gh = 0.23; ours_v2_beta1_exacth: slope_gh = 0.21; pbo_v2_beta1: slope_U = 0.46; sim_design_composite_v2_beta1: slope_gh = 0.19; sim_design_composite_v2_beta1_exacth: slope_gh = 0.21
- **WARN** RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 6 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.32; ours_v2_beta1: slope_U = 0.30, slope_gh = 0.24, slope_a = 0.32; ours_v2_beta1_exacth: slope_U = 0.41, slope_gh = 0.36, slope_a = 0.43; pbo_v2_beta1: slope_U = 0.22; sim_design_composite_v2_beta1: slope_U = 0.38, slope_gh = 0.16, slope_a = 0.42; sim_design_composite_v2_beta1_exacth: slope_U = 0.31, slope_gh = 0.22, slope_a = 0.32
- **WARN** RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 3 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - pbo_v2_beta1: slope_U = 0.44; sim_design_composite_v2_beta1: slope_gh = 0.43; sim_design_composite_v2_beta1_exacth: slope_gh = 0.24
- **WARN** RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 6 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.41; ours_v2_beta1: slope_U = 0.47, slope_gh = 0.36, slope_a = 0.47; ours_v2_beta1_exacth: slope_U = 0.44, slope_gh = 0.27, slope_a = 0.45; pbo_v2_beta1: slope_U = 0.27; sim_design_composite_v2_beta1: slope_gh = 0.06; sim_design_composite_v2_beta1_exacth: slope_U = 0.39, slope_gh = 0.14, slope_a = 0.39
- **WARN** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 6 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.09; ours_v2_beta1: slope_U = 0.15, slope_gh = 0.11, slope_a = 0.22; ours_v2_beta1_exacth: slope_U = 0.14, slope_gh = 0.11, slope_a = 0.23; pbo_v2_beta1: slope_U = 0.15; sim_design_composite_v2_beta1: slope_U = 0.20, slope_gh = 0.08, slope_a = 0.34; sim_design_composite_v2_beta1_exacth: slope_U = 0.26, slope_gh = 0.11, slope_a = 0.41
- **WARN** RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 6 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.12; ours_v2_beta1: slope_U = 0.34, slope_gh = 0.21, slope_a = 0.20; ours_v2_beta1_exacth: slope_U = 0.42, slope_gh = 0.23, slope_a = 0.35; pbo_v2_beta1: slope_U = 0.19; sim_design_composite_v2_beta1: slope_U = 0.37, slope_gh = 0.23, slope_a = 0.19; sim_design_composite_v2_beta1_exacth: slope_U = 0.39, slope_gh = 0.23, slope_a = 0.15
- **WARN** RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 6 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.13; ours_v2_beta1: slope_U = 0.25, slope_gh = 0.13, slope_a = 0.27; ours_v2_beta1_exacth: slope_U = 0.22, slope_gh = 0.12, slope_a = 0.22; pbo_v2_beta1: slope_U = 0.23; sim_design_composite_v2_beta1: slope_U = 0.31, slope_gh = 0.12, slope_a = 0.41; sim_design_composite_v2_beta1_exacth: slope_U = 0.29, slope_gh = 0.05, slope_a = 0.36
- **WARN** RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 6 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.13; ours_v2_beta1: slope_U = 0.42, slope_gh = 0.21, slope_a = 0.47; ours_v2_beta1_exacth: slope_U = 0.50, slope_gh = 0.18; pbo_v2_beta1: slope_U = 0.20; sim_design_composite_v2_beta1: slope_U = 0.35, slope_gh = 0.12, slope_a = 0.39; sim_design_composite_v2_beta1_exacth: slope_gh = 0.17
- **WARN** RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 6 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.16; ours_v2_beta1: slope_U = 0.39, slope_gh = 0.16, slope_a = 0.42; ours_v2_beta1_exacth: slope_U = 0.32, slope_gh = 0.20, slope_a = 0.26; pbo_v2_beta1: slope_U = 0.23; sim_design_composite_v2_beta1: slope_U = 0.38, slope_gh = 0.11, slope_a = 0.42; sim_design_composite_v2_beta1_exacth: slope_U = 0.37, slope_gh = 0.20, slope_a = 0.31
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 6 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.15; ours_v2_beta1: slope_U = 0.36, slope_gh = 0.15, slope_a = 0.41; ours_v2_beta1_exacth: slope_U = 0.29, slope_gh = 0.14, slope_a = 0.32; pbo_v2_beta1: slope_U = 0.18; sim_design_composite_v2_beta1: slope_U = 0.31, slope_gh = 0.06, slope_a = 0.35; sim_design_composite_v2_beta1_exacth: slope_U = 0.46, slope_gh = 0.04
- **WARN** RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 6 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.16; ours_v2_beta1: slope_U = 0.30, slope_gh = 0.10, slope_a = 0.28; ours_v2_beta1_exacth: slope_U = 0.39, slope_gh = 0.14, slope_a = 0.37; pbo_v2_beta1: slope_U = 0.20; sim_design_composite_v2_beta1: slope_U = 0.32, slope_gh = 0.09, slope_a = 0.31; sim_design_composite_v2_beta1_exacth: slope_U = 0.38, slope_gh = 0.16, slope_a = 0.35
- **WARN** RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 5 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.48, slope_gh = 0.37, slope_a = 0.42; ours_v2_beta1_exacth: slope_gh = 0.32; pbo_v2_beta1: slope_U = 0.34; sim_design_composite_v2_beta1: slope_gh = 0.16; sim_design_composite_v2_beta1_exacth: slope_gh = 0.11
- **WARN** RE42/priority/held_back/lam=1.82/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 4 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1_exacth: slope_gh = 0.41; pbo_v2_beta1: slope_U = 0.46; sim_design_composite_v2_beta1: slope_gh = 0.45; sim_design_composite_v2_beta1_exacth: slope_gh = 0.30
- **WARN** RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 6 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.15; ours_v2_beta1: slope_U = 0.26, slope_gh = 0.11, slope_a = 0.33; ours_v2_beta1_exacth: slope_U = 0.29, slope_gh = 0.09, slope_a = 0.36; pbo_v2_beta1: slope_U = 0.16; sim_design_composite_v2_beta1: slope_U = 0.32, slope_gh = 0.05, slope_a = 0.40; sim_design_composite_v2_beta1_exacth: slope_U = 0.38, slope_gh = 0.05, slope_a = 0.50
- **WARN** RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100: bope — final recommendation is an exact cube vertex in 19/20 runs (true optimum is not a vertex: 0/4 coordinates on a bound); its regret is then the regret of a corner (best corner: 0.2702), not evidence of learning
- **WARN** RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100: bope — recommendation never changes over the whole run in 15 % of runs
- **WARN** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: bope — final recommendation is an exact cube vertex in 8/20 runs (true optimum is not a vertex: 0/7 coordinates on a bound); its regret is then the regret of a corner (best corner: 0.1064), not evidence of learning
- **WARN** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: bope — recommendation never changes over the whole run in 5 % of runs
- **WARN** RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100: bope — final recommendation is an exact cube vertex in 20/20 runs (true optimum is not a vertex: 1/4 coordinates on a bound); its regret is then the regret of a corner (best corner: 0.4351), not evidence of learning
- **WARN** RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100: bope — recommendation never changes over the whole run in 90 % of runs
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100: bope — final recommendation is an exact cube vertex in 15/20 runs (true optimum is not a vertex: 2/5 coordinates on a bound); its regret is then the regret of a corner (best corner: 0.3270), not evidence of learning
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100: bope — recommendation never changes over the whole run in 10 % of runs
- **WARN** RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100: bope — final recommendation is an exact cube vertex in 19/20 runs (true optimum is not a vertex: 1/4 coordinates on a bound); its regret is then the regret of a corner (best corner: 0.6102), not evidence of learning
- **WARN** RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100: bope — recommendation frozen (bit-identical) over the second half of the run in 85 % of runs
- **WARN** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: bope — final recommendation is an exact cube vertex in 11/20 runs (true optimum is not a vertex: 0/7 coordinates on a bound); its regret is then the regret of a corner (best corner: 0.2625), not evidence of learning
- **WARN** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: bope — recommendation never changes over the whole run in 5 % of runs
- **WARN** RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100: bope — final recommendation is an exact cube vertex in 11/20 runs (true optimum is not a vertex: 4/7 coordinates on a bound); its regret is then the regret of a corner (best corner: 0.3759), not evidence of learning
- **WARN** RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100: bope — recommendation never changes over the whole run in 10 % of runs
- **WARN** RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100: bope — final recommendation is an exact cube vertex in 10/20 runs (true optimum is not a vertex: 2/5 coordinates on a bound); its regret is then the regret of a corner (best corner: 1.0488), not evidence of learning
- **WARN** RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100: bope — recommendation never changes over the whole run in 30 % of runs
- **WARN** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: bope — recommendation never changes over the whole run in 5 % of runs
- **WARN** RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100: bope — final recommendation is an exact cube vertex in 13/20 runs (true optimum is not a vertex: 2/5 coordinates on a bound); its regret is then the regret of a corner (best corner: 0.4052), not evidence of learning
- **WARN** RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100: bope — recommendation never changes over the whole run in 40 % of runs
- **WARN** RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 4/20 seeds and identical recommendations at every checkpoint in 4/20 — the two settings do not differ in effect
- **WARN** RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100: ours_v2_beta1_exacth and sim_design_composite_v2_beta1_exacth have identical comparison sequences in 7/20 seeds and identical recommendations at every checkpoint in 7/20 — the two settings do not differ in effect
- **WARN** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 1/20 seeds and identical recommendations at every checkpoint in 1/20 — the two settings do not differ in effect
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 9/20 seeds and identical recommendations at every checkpoint in 9/20 — the two settings do not differ in effect
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100: ours_v2_beta1_exacth and sim_design_composite_v2_beta1_exacth have identical comparison sequences in 11/20 seeds and identical recommendations at every checkpoint in 11/20 — the two settings do not differ in effect
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 2/20 seeds and identical recommendations at every checkpoint in 2/20 — the two settings do not differ in effect
- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 2/20 seeds and identical recommendations at every checkpoint in 2/20 — the two settings do not differ in effect
- **WARN** RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100: ours_v2_beta1_exacth and sim_design_composite_v2_beta1_exacth have identical comparison sequences in 1/20 seeds and identical recommendations at every checkpoint in 1/20 — the two settings do not differ in effect
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 2/20 seeds and identical recommendations at every checkpoint in 2/20 — the two settings do not differ in effect
- **WARN** RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 4/20 seeds and identical recommendations at every checkpoint in 4/20 — the two settings do not differ in effect
- **WARN** RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100: ours_v2_beta1_exacth and sim_design_composite_v2_beta1_exacth have identical comparison sequences in 3/20 seeds and identical recommendations at every checkpoint in 3/20 — the two settings do not differ in effect
- **WARN** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: ours_v2_beta1_exacth and sim_design_composite_v2_beta1_exacth have identical comparison sequences in 1/20 seeds and identical recommendations at every checkpoint in 1/20 — the two settings do not differ in effect
- **WARN** RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 9/20 seeds and identical recommendations at every checkpoint in 9/20 — the two settings do not differ in effect
- **WARN** RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100: ours_v2_beta1_exacth and sim_design_composite_v2_beta1_exacth have identical comparison sequences in 6/20 seeds and identical recommendations at every checkpoint in 6/20 — the two settings do not differ in effect
- **WARN** RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 2/20 seeds and identical recommendations at every checkpoint in 2/20 — the two settings do not differ in effect
- **WARN** RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100: ours_v2_beta1_exacth and sim_design_composite_v2_beta1_exacth have identical comparison sequences in 1/20 seeds and identical recommendations at every checkpoint in 1/20 — the two settings do not differ in effect
- **WARN** RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 3/20 seeds and identical recommendations at every checkpoint in 3/20 — the two settings do not differ in effect
- **WARN** RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100: ours_v2_beta1_exacth and sim_design_composite_v2_beta1_exacth have identical comparison sequences in 2/20 seeds and identical recommendations at every checkpoint in 2/20 — the two settings do not differ in effect
- **WARN** RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 1/20 seeds and identical recommendations at every checkpoint in 1/20 — the two settings do not differ in effect
- **WARN** RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100: ours_v2_beta1_exacth and sim_design_composite_v2_beta1_exacth have identical comparison sequences in 1/20 seeds and identical recommendations at every checkpoint in 1/20 — the two settings do not differ in effect
- **WARN** RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 6/20 seeds and identical recommendations at every checkpoint in 6/20 — the two settings do not differ in effect
- **WARN** RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100: ours_v2_beta1_exacth and sim_design_composite_v2_beta1_exacth have identical comparison sequences in 7/20 seeds and identical recommendations at every checkpoint in 7/20 — the two settings do not differ in effect
- **WARN** RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100: ours_v2_beta1_exacth and sim_design_composite_v2_beta1_exacth have identical comparison sequences in 1/20 seeds and identical recommendations at every checkpoint in 1/20 — the two settings do not differ in effect
- **WARN** RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 3/20 seeds and identical recommendations at every checkpoint in 3/20 — the two settings do not differ in effect
- **WARN** RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100: ours_v2_beta1_exacth and sim_design_composite_v2_beta1_exacth have identical comparison sequences in 1/20 seeds and identical recommendations at every checkpoint in 1/20 — the two settings do not differ in effect
- **WARN** RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 8/20 seeds and identical recommendations at every checkpoint in 8/20 — the two settings do not differ in effect
- **WARN** RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100: ours_v2_beta1_exacth and sim_design_composite_v2_beta1_exacth have identical comparison sequences in 12/20 seeds and identical recommendations at every checkpoint in 12/20 — the two settings do not differ in effect
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100: ours_v2_beta1_exacth and sim_design_composite_v2_beta1_exacth have identical comparison sequences in 1/20 seeds and identical recommendations at every checkpoint in 1/20 — the two settings do not differ in effect
- **WARN** RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 4/20 seeds and identical recommendations at every checkpoint in 4/20 — the two settings do not differ in effect
- **WARN** RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100: ours_v2_beta1_exacth and sim_design_composite_v2_beta1_exacth have identical comparison sequences in 6/20 seeds and identical recommendations at every checkpoint in 6/20 — the two settings do not differ in effect
- **WARN** RE42/priority/held_back/lam=1.82/native/err=0.3/b100: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 2/20 seeds and identical recommendations at every checkpoint in 2/20 — the two settings do not differ in effect
- **WARN** RE42/priority/held_back/lam=1.82/native/err=0.3/b100: ours_v2_beta1_exacth and sim_design_composite_v2_beta1_exacth have identical comparison sequences in 1/20 seeds and identical recommendations at every checkpoint in 1/20 — the two settings do not differ in effect
- **WARN** RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100: ours_v2_beta1_exacth and sim_design_composite_v2_beta1_exacth have identical comparison sequences in 1/20 seeds and identical recommendations at every checkpoint in 1/20 — the two settings do not differ in effect
- **NA** hyperparameter bounds/priors are not logged: pile-up at the directory-wide extreme is used as a proxy for 'at bound'
- **NA** identical-queries-across-λ: only one λ per method in this directory
- **NA** fields absent from the logs that would make model-health checks direct: `hyperparameters` (kernel hyperparameters after every fit, with their bounds/priors); `fit_log` (per-fit convergence flag, iterations, gradient norm); `env` (OMP/MKL thread env, hostname, device)
- **INFO** identical-trajectory test across methods done for every method pair with common seeds
- **PASS** non-finite values: 0 log(s) affected

**Fit status (as logged)**

| method | runs | non-converged fits / run | per human comparison | fit exceptions | other events |
| --- | --- | --- | --- | --- | --- |
| bope | 480 | 0.0 | 0.00 | 0 | – |
| ours_v2_beta1 | 480 | 0.2 | 0.00 | 0 | – |
| ours_v2_beta1_exacth | 480 | 0.3 | 0.00 | 0 | – |
| pbo_eubo | 480 | 0.1 | 0.00 | 2 | {'map_failed': 1} |
| pbo_v2_beta1 | 480 | 0.0 | 0.00 | 0 | – |
| sim_design_composite_v2_beta1 | 480 | 0.4 | 0.00 | 0 | – |
| sim_design_composite_v2_beta1_exacth | 480 | 0.9 | 0.01 | 0 | – |

**Logged hyperparameters (checkpoint diagnostics); pile-up = share within 1 % of the directory-wide min / max**

| hyperparameter | method | n values | min | median | max | at min | at max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ls_a | ours_v2_beta1 | 24800 | 0.025 | 0.690 | 14.454 | 0 % | 0 % |
| ls_a | ours_v2_beta1_exacth | 24800 | 0.051 | 0.692 | 13.236 | 0 % | 0 % |
| ls_a | pbo_v2_beta1 | 24800 | 0.032 | 0.718 | 10.002 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_beta1 | 24800 | 0.026 | 0.726 | 13.226 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_beta1_exacth | 24800 | 0.049 | 0.748 | 12.367 | 0 % | 0 % |
| rho | ours_v2_beta1 | 4800 | 0.187 | 1.619 | 61.521 | 0 % | 0 % |
| rho | ours_v2_beta1_exacth | 4800 | 0.228 | 1.579 | 145.336 | 0 % | 0 % |
| rho | sim_design_composite_v2_beta1 | 4800 | 0.121 | 1.920 | 77.533 | 0 % | 0 % |
| rho | sim_design_composite_v2_beta1_exacth | 4800 | 0.250 | 1.930 | 72.626 | 0 % | 0 % |
| s2 | ours_v2_beta1 | 4800 | 1.808 | 13.984 | 1000.000 | 0 % | 0 % |
| s2 | ours_v2_beta1_exacth | 4800 | 1.990 | 14.664 | 1000.000 | 0 % | 0 % |
| s2 | pbo_v2_beta1 | 4800 | 1.817 | 15.718 | 1000.000 | 0 % | 0 % |
| s2 | sim_design_composite_v2_beta1 | 4800 | 1.143 | 14.018 | 1000.000 | 0 % | 0 % |
| s2 | sim_design_composite_v2_beta1_exacth | 4800 | 2.216 | 14.556 | 1000.000 | 0 % | 0 % |

**Logged model diagnostics at the final checkpoint (mean over seeds; computed by pmpbo, not re-derived)**

| task | method | slope Û | slope ĝĥ | slope â | corr â | corr Û | corr ĝĥ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | bope | – | 0.34 | – | – | 0.20 | 0.75 |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v2_beta1 | 1.01 | 0.43 | 0.38 | 0.39 | 0.79 | 0.72 |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.99 | 0.44 | 0.41 | 0.39 | 0.77 | 0.69 |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_eubo | – | – | – | – | 0.44 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_v2_beta1 | 0.52 | – | – | – | 0.72 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.96 | 0.30 | 0.38 | 0.34 | 0.73 | 0.56 |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 1.30 | 0.50 | 0.47 | 0.32 | 0.77 | 0.64 |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | bope | – | 0.35 | – | – | 0.63 | 0.79 |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v2_beta1 | 0.42 | 0.32 | 0.39 | 0.65 | 0.82 | 0.89 |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.39 | 0.35 | 0.31 | 0.59 | 0.83 | 0.86 |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_eubo | – | – | – | – | 0.56 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_v2_beta1 | 0.34 | – | – | – | 0.68 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.32 | 0.27 | 0.27 | 0.61 | 0.82 | 0.84 |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 0.64 | 0.29 | 0.68 | 0.64 | 0.80 | 0.67 |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | bope | – | 0.47 | – | – | 0.50 | 0.90 |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | ours_v2_beta1 | 0.66 | 0.43 | 0.66 | 0.81 | 0.86 | 0.94 |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.62 | 0.42 | 0.64 | 0.77 | 0.84 | 0.89 |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | pbo_eubo | – | – | – | – | 0.69 | – |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | pbo_v2_beta1 | 0.33 | – | – | – | 0.83 | – |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.71 | 0.19 | 0.77 | 0.79 | 0.86 | 0.75 |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 0.67 | 0.22 | 0.70 | 0.77 | 0.86 | 0.87 |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | bope | – | 0.35 | – | – | 0.38 | 0.73 |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1 | 0.55 | 0.14 | 0.53 | 0.83 | 0.86 | 0.29 |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.55 | 0.32 | 0.47 | 0.77 | 0.87 | 0.48 |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_eubo | – | – | – | – | 0.70 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v2_beta1 | 0.25 | – | – | – | 0.87 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.55 | 0.14 | 0.52 | 0.80 | 0.87 | 0.29 |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 0.48 | 0.30 | 0.40 | 0.77 | 0.88 | 0.50 |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | bope | – | 0.44 | – | – | 0.37 | 0.86 |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1 | 0.63 | 0.34 | 0.62 | 0.85 | 0.88 | 0.75 |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.38 | 0.32 | 0.36 | 0.77 | 0.80 | 0.81 |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_eubo | – | – | – | – | 0.60 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v2_beta1 | 0.28 | – | – | – | 0.87 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.66 | 0.05 | 0.66 | 0.82 | 0.87 | 0.23 |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 0.48 | 0.05 | 0.48 | 0.83 | 0.87 | 0.24 |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | bope | – | 0.31 | – | – | 0.55 | 0.76 |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1 | 0.32 | 0.36 | 0.31 | 0.84 | 0.87 | 0.77 |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.33 | 0.42 | 0.32 | 0.80 | 0.85 | 0.73 |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | pbo_eubo | – | – | – | – | 0.66 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | pbo_v2_beta1 | 0.19 | – | – | – | 0.88 | – |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.40 | 0.33 | 0.42 | 0.85 | 0.87 | 0.71 |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 0.34 | 0.31 | 0.35 | 0.85 | 0.87 | 0.74 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | bope | – | 0.33 | – | – | 0.33 | 0.63 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | 0.48 | 0.46 | 0.49 | 0.84 | 0.84 | 0.55 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.55 | 0.49 | 0.55 | 0.86 | 0.87 | 0.64 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_eubo | – | – | – | – | 0.60 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v2_beta1 | 0.29 | – | – | – | 0.84 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.60 | 0.35 | 0.61 | 0.85 | 0.86 | 0.52 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 0.48 | 0.37 | 0.48 | 0.81 | 0.81 | 0.57 |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | bope | – | 0.36 | – | – | 0.47 | 0.90 |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | ours_v2_beta1 | 0.99 | 0.43 | 0.39 | 0.41 | 0.83 | 0.87 |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | ours_v2_beta1_exacth | 1.01 | 0.33 | 0.32 | 0.41 | 0.80 | 0.70 |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | pbo_eubo | – | – | – | – | 0.60 | – |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | pbo_v2_beta1 | 0.66 | – | – | – | 0.80 | – |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 1.42 | 0.39 | 0.41 | 0.32 | 0.78 | 0.74 |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 1.39 | 0.36 | 0.44 | 0.33 | 0.82 | 0.72 |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | bope | – | 0.32 | – | – | 0.68 | 0.83 |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | ours_v2_beta1 | 0.44 | 0.35 | 0.44 | 0.60 | 0.83 | 0.94 |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.51 | 0.31 | 0.54 | 0.68 | 0.83 | 0.87 |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | pbo_eubo | – | – | – | – | 0.51 | – |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | pbo_v2_beta1 | 0.21 | – | – | – | 0.75 | – |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.67 | 0.13 | 0.92 | 0.69 | 0.82 | 0.68 |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 0.55 | 0.25 | 0.64 | 0.69 | 0.84 | 0.79 |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | bope | – | 0.34 | – | – | 0.55 | 0.86 |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | ours_v2_beta1 | 0.62 | 0.49 | 0.63 | 0.70 | 0.80 | 0.84 |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.81 | 0.32 | 0.88 | 0.74 | 0.83 | 0.66 |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | pbo_eubo | – | – | – | – | 0.46 | – |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | pbo_v2_beta1 | 0.32 | – | – | – | 0.76 | – |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.74 | 0.26 | 0.81 | 0.72 | 0.81 | 0.69 |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 1.04 | 0.22 | 1.16 | 0.74 | 0.84 | 0.64 |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | bope | – | 0.51 | – | – | 0.32 | 0.83 |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | ours_v2_beta1 | 0.83 | 0.23 | 0.68 | 0.74 | 0.86 | 0.36 |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.98 | 0.21 | 0.87 | 0.78 | 0.88 | 0.30 |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | pbo_eubo | – | – | – | – | 0.72 | – |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | pbo_v2_beta1 | 0.46 | – | – | – | 0.87 | – |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 1.01 | 0.19 | 0.85 | 0.71 | 0.85 | 0.31 |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 0.94 | 0.21 | 0.77 | 0.76 | 0.87 | 0.25 |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | bope | – | 0.32 | – | – | 0.67 | 0.89 |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | ours_v2_beta1 | 0.30 | 0.24 | 0.32 | 0.78 | 0.83 | 0.74 |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.41 | 0.36 | 0.43 | 0.78 | 0.84 | 0.86 |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | pbo_eubo | – | – | – | – | 0.66 | – |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | pbo_v2_beta1 | 0.22 | – | – | – | 0.87 | – |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.38 | 0.16 | 0.42 | 0.82 | 0.86 | 0.68 |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 0.31 | 0.22 | 0.32 | 0.76 | 0.82 | 0.74 |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | bope | – | 0.74 | – | – | 0.21 | 0.89 |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | ours_v2_beta1 | 0.75 | 0.62 | 0.69 | 0.77 | 0.81 | 0.67 |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.78 | 0.53 | 0.71 | 0.68 | 0.75 | 0.65 |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | pbo_eubo | – | – | – | – | 0.48 | – |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | pbo_v2_beta1 | 0.44 | – | – | – | 0.79 | – |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.93 | 0.43 | 0.87 | 0.75 | 0.80 | 0.50 |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 1.05 | 0.24 | 1.03 | 0.76 | 0.80 | 0.39 |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | bope | – | 0.41 | – | – | 0.37 | 0.85 |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | ours_v2_beta1 | 0.47 | 0.36 | 0.47 | 0.84 | 0.87 | 0.83 |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.44 | 0.27 | 0.45 | 0.84 | 0.85 | 0.70 |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | pbo_eubo | – | – | – | – | 0.60 | – |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | pbo_v2_beta1 | 0.27 | – | – | – | 0.87 | – |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.57 | 0.06 | 0.59 | 0.82 | 0.85 | 0.35 |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 0.39 | 0.14 | 0.39 | 0.81 | 0.84 | 0.63 |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | bope | – | 0.09 | – | – | 0.76 | 0.75 |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | ours_v2_beta1 | 0.15 | 0.11 | 0.22 | 0.52 | 0.76 | 0.81 |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.14 | 0.11 | 0.23 | 0.59 | 0.77 | 0.83 |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | pbo_eubo | – | – | – | – | 0.39 | – |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | pbo_v2_beta1 | 0.15 | – | – | – | 0.76 | – |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.20 | 0.08 | 0.34 | 0.51 | 0.77 | 0.75 |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 0.26 | 0.11 | 0.41 | 0.54 | 0.81 | 0.74 |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | bope | – | 0.12 | – | – | 0.34 | 0.57 |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | ours_v2_beta1 | 0.34 | 0.21 | 0.20 | 0.29 | 0.71 | 0.74 |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.42 | 0.23 | 0.35 | 0.25 | 0.68 | 0.68 |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | pbo_eubo | – | – | – | – | 0.40 | – |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | pbo_v2_beta1 | 0.19 | – | – | – | 0.56 | – |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.37 | 0.23 | 0.19 | 0.24 | 0.69 | 0.69 |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 0.39 | 0.23 | 0.15 | 0.20 | 0.69 | 0.69 |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | bope | – | 0.13 | – | – | 0.78 | 0.80 |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | ours_v2_beta1 | 0.25 | 0.13 | 0.27 | 0.48 | 0.78 | 0.73 |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.22 | 0.12 | 0.22 | 0.45 | 0.79 | 0.72 |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | pbo_eubo | – | – | – | – | 0.58 | – |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | pbo_v2_beta1 | 0.23 | – | – | – | 0.86 | – |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.31 | 0.12 | 0.41 | 0.51 | 0.76 | 0.72 |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 0.29 | 0.05 | 0.36 | 0.47 | 0.81 | 0.46 |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | bope | – | 0.13 | – | – | 0.58 | 0.74 |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | ours_v2_beta1 | 0.42 | 0.21 | 0.47 | 0.64 | 0.77 | 0.76 |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.50 | 0.18 | 0.62 | 0.70 | 0.82 | 0.74 |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | pbo_eubo | – | – | – | – | 0.54 | – |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | pbo_v2_beta1 | 0.20 | – | – | – | 0.82 | – |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.35 | 0.12 | 0.39 | 0.70 | 0.82 | 0.67 |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 0.55 | 0.17 | 0.63 | 0.69 | 0.83 | 0.74 |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | bope | – | 0.16 | – | – | 0.48 | 0.67 |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | ours_v2_beta1 | 0.39 | 0.16 | 0.42 | 0.70 | 0.84 | 0.50 |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.32 | 0.20 | 0.26 | 0.70 | 0.89 | 0.66 |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | pbo_eubo | – | – | – | – | 0.67 | – |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | pbo_v2_beta1 | 0.23 | – | – | – | 0.86 | – |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.38 | 0.11 | 0.42 | 0.69 | 0.84 | 0.40 |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 0.37 | 0.20 | 0.31 | 0.69 | 0.88 | 0.62 |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | bope | – | 0.15 | – | – | 0.56 | 0.73 |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1 | 0.36 | 0.15 | 0.41 | 0.80 | 0.85 | 0.67 |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.29 | 0.14 | 0.32 | 0.81 | 0.86 | 0.73 |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_eubo | – | – | – | – | 0.55 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v2_beta1 | 0.18 | – | – | – | 0.84 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.31 | 0.06 | 0.35 | 0.79 | 0.86 | 0.43 |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 0.46 | 0.04 | 0.55 | 0.77 | 0.86 | 0.20 |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | bope | – | 0.16 | – | – | 0.58 | 0.68 |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | ours_v2_beta1 | 0.30 | 0.10 | 0.28 | 0.74 | 0.83 | 0.44 |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.39 | 0.14 | 0.37 | 0.78 | 0.86 | 0.52 |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | pbo_eubo | – | – | – | – | 0.65 | – |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | pbo_v2_beta1 | 0.20 | – | – | – | 0.88 | – |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.32 | 0.09 | 0.31 | 0.77 | 0.85 | 0.45 |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 0.38 | 0.16 | 0.35 | 0.80 | 0.88 | 0.54 |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | bope | – | 0.59 | – | – | 0.31 | 0.76 |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | ours_v2_beta1 | 0.48 | 0.37 | 0.42 | 0.72 | 0.79 | 0.70 |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.77 | 0.32 | 0.73 | 0.72 | 0.78 | 0.57 |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | pbo_eubo | – | – | – | – | 0.46 | – |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | pbo_v2_beta1 | 0.34 | – | – | – | 0.77 | – |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.70 | 0.16 | 0.67 | 0.72 | 0.80 | 0.42 |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 0.79 | 0.11 | 0.81 | 0.76 | 0.82 | 0.28 |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | bope | – | 0.74 | – | – | 0.35 | 0.89 |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | ours_v2_beta1 | 0.86 | 0.64 | 0.71 | 0.55 | 0.69 | 0.65 |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.74 | 0.41 | 0.69 | 0.62 | 0.69 | 0.74 |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | pbo_eubo | – | – | – | – | 0.52 | – |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | pbo_v2_beta1 | 0.46 | – | – | – | 0.68 | – |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.78 | 0.45 | 0.58 | 0.59 | 0.73 | 0.58 |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 0.97 | 0.30 | 0.82 | 0.67 | 0.79 | 0.52 |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | bope | – | 0.15 | – | – | 0.65 | 0.73 |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | ours_v2_beta1 | 0.26 | 0.11 | 0.33 | 0.67 | 0.77 | 0.69 |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | ours_v2_beta1_exacth | 0.29 | 0.09 | 0.36 | 0.67 | 0.79 | 0.63 |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | pbo_eubo | – | – | – | – | 0.44 | – |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | pbo_v2_beta1 | 0.16 | – | – | – | 0.76 | – |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 0.32 | 0.05 | 0.40 | 0.65 | 0.77 | 0.32 |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 0.38 | 0.05 | 0.50 | 0.64 | 0.77 | 0.39 |

**Recommendations: cube corners and frozen recommendations**

| task | method | runs | final rec on exact vertex | final-rec coords exactly 0/1 | x* coords on bound | compared designs on vertex | frozen over 2nd half | never changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | bope | 20 | 19/20 | 99 % | 0/4 | – | 90 % | 15 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0/20 | 0 % | 0/4 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0/20 | 2 % | 0/4 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_eubo | 20 | 0/20 | 9 % | 0/4 | 5 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0/20 | 5 % | 0/4 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0/20 | 1 % | 0/4 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0/20 | 2 % | 0/4 | 0 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | bope | 20 | 8/20 | 86 % | 0/7 | – | 15 % | 5 % |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0/20 | 50 % | 0/7 | 0 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0/20 | 40 % | 0/7 | 0 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_eubo | 20 | 0/20 | 48 % | 0/7 | 2 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0/20 | 46 % | 0/7 | 0 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0/20 | 51 % | 0/7 | 0 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0/20 | 48 % | 0/7 | 0 % | 0 % | 0 % |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | bope | 20 | 20/20 | 100 % | 1/4 | – | 95 % | 90 % |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0/20 | 32 % | 1/4 | 0 % | 0 % | 0 % |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0/20 | 32 % | 1/4 | 0 % | 0 % | 0 % |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | pbo_eubo | 20 | 0/20 | 44 % | 1/4 | 19 % | 0 % | 0 % |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0/20 | 32 % | 1/4 | 1 % | 0 % | 0 % |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0/20 | 34 % | 1/4 | 0 % | 0 % | 0 % |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0/20 | 31 % | 1/4 | 0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | bope | 20 | 0/20 | 32 % | 0/3 | – | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0/20 | 0 % | 0/3 | 0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0/20 | 2 % | 0/3 | 0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_eubo | 20 | 0/20 | 0 % | 0/3 | 16 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0/20 | 0 % | 0/3 | 1 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0/20 | 0 % | 0/3 | 0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0/20 | 0 % | 0/3 | 0 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | bope | 20 | 15/20 | 91 % | 2/5 | – | 55 % | 10 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0/20 | 39 % | 2/5 | 0 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0/20 | 37 % | 2/5 | 0 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_eubo | 20 | 0/20 | 38 % | 2/5 | 10 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0/20 | 39 % | 2/5 | 0 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0/20 | 36 % | 2/5 | 0 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0/20 | 37 % | 2/5 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | bope | 20 | 0/20 | 59 % | 1/4 | – | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0/20 | 16 % | 1/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0/20 | 21 % | 1/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | pbo_eubo | 20 | 0/20 | 16 % | 1/4 | 8 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0/20 | 19 % | 1/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0/20 | 19 % | 1/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0/20 | 20 % | 1/4 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | bope | 20 | 0/20 | 81 % | 2/7 | – | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0/20 | 34 % | 2/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0/20 | 33 % | 2/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_eubo | 20 | 0/20 | 36 % | 2/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0/20 | 36 % | 2/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0/20 | 36 % | 2/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0/20 | 35 % | 2/7 | 0 % | 0 % | 0 % |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | bope | 20 | 19/20 | 99 % | 1/4 | – | 85 % | 0 % |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0/20 | 16 % | 1/4 | 0 % | 0 % | 0 % |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0/20 | 15 % | 1/4 | 0 % | 0 % | 0 % |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | pbo_eubo | 20 | 0/20 | 15 % | 1/4 | 3 % | 0 % | 0 % |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0/20 | 12 % | 1/4 | 0 % | 0 % | 0 % |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0/20 | 12 % | 1/4 | 0 % | 0 % | 0 % |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0/20 | 10 % | 1/4 | 0 % | 0 % | 0 % |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | bope | 20 | 11/20 | 91 % | 0/7 | – | 30 % | 5 % |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0/20 | 41 % | 0/7 | 0 % | 0 % | 0 % |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0/20 | 41 % | 0/7 | 0 % | 0 % | 0 % |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | pbo_eubo | 20 | 0/20 | 48 % | 0/7 | 2 % | 0 % | 0 % |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0/20 | 45 % | 0/7 | 0 % | 0 % | 0 % |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0/20 | 49 % | 0/7 | 0 % | 0 % | 0 % |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0/20 | 39 % | 0/7 | 0 % | 0 % | 0 % |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | bope | 20 | 11/20 | 94 % | 4/7 | – | 20 % | 0 % |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0/20 | 44 % | 4/7 | 0 % | 0 % | 0 % |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0/20 | 43 % | 4/7 | 0 % | 0 % | 0 % |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | pbo_eubo | 20 | 0/20 | 50 % | 4/7 | 1 % | 0 % | 0 % |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0/20 | 46 % | 4/7 | 0 % | 0 % | 0 % |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0/20 | 46 % | 4/7 | 0 % | 0 % | 0 % |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0/20 | 46 % | 4/7 | 0 % | 0 % | 0 % |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | bope | 20 | 4/20 | 63 % | 0/3 | – | 0 % | 0 % |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0/20 | 0 % | 0/3 | 0 % | 0 % | 0 % |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0/20 | 0 % | 0/3 | 0 % | 0 % | 0 % |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | pbo_eubo | 20 | 0/20 | 10 % | 0/3 | 12 % | 0 % | 0 % |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0/20 | 3 % | 0/3 | 1 % | 0 % | 0 % |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0/20 | 2 % | 0/3 | 0 % | 0 % | 0 % |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0/20 | 0 % | 0/3 | 0 % | 0 % | 0 % |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | bope | 20 | 6/20 | 82 % | 0/4 | – | 10 % | 10 % |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0/20 | 14 % | 0/4 | 0 % | 0 % | 0 % |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0/20 | 18 % | 0/4 | 0 % | 0 % | 0 % |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | pbo_eubo | 20 | 0/20 | 21 % | 0/4 | 8 % | 0 % | 0 % |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0/20 | 22 % | 0/4 | 0 % | 0 % | 0 % |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0/20 | 15 % | 0/4 | 0 % | 0 % | 0 % |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0/20 | 21 % | 0/4 | 0 % | 0 % | 0 % |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | bope | 20 | 7/20 | 88 % | 3/6 | – | 15 % | 0 % |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0/20 | 46 % | 3/6 | 0 % | 0 % | 0 % |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0/20 | 42 % | 3/6 | 0 % | 0 % | 0 % |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | pbo_eubo | 20 | 0/20 | 40 % | 3/6 | 1 % | 0 % | 0 % |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0/20 | 42 % | 3/6 | 0 % | 0 % | 0 % |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0/20 | 42 % | 3/6 | 0 % | 0 % | 0 % |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0/20 | 43 % | 3/6 | 0 % | 0 % | 0 % |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | bope | 20 | 10/20 | 90 % | 2/5 | – | 45 % | 30 % |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0/20 | 38 % | 2/5 | 0 % | 0 % | 0 % |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0/20 | 37 % | 2/5 | 0 % | 0 % | 0 % |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | pbo_eubo | 20 | 0/20 | 36 % | 2/5 | 8 % | 0 % | 0 % |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0/20 | 40 % | 2/5 | 0 % | 0 % | 0 % |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0/20 | 36 % | 2/5 | 0 % | 0 % | 0 % |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0/20 | 37 % | 2/5 | 0 % | 0 % | 0 % |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | bope | 20 | 4/20 | 82 % | 0/7 | – | 5 % | 5 % |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0/20 | 38 % | 0/7 | 0 % | 0 % | 0 % |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0/20 | 31 % | 0/7 | 0 % | 0 % | 0 % |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | pbo_eubo | 20 | 0/20 | 38 % | 0/7 | 1 % | 0 % | 0 % |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0/20 | 47 % | 0/7 | 0 % | 0 % | 0 % |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0/20 | 37 % | 0/7 | 0 % | 0 % | 0 % |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0/20 | 34 % | 0/7 | 0 % | 0 % | 0 % |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | bope | 20 | 7/20 | 80 % | 0/4 | – | 25 % | 0 % |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0/20 | 2 % | 0/4 | 0 % | 0 % | 0 % |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0/20 | 1 % | 0/4 | 0 % | 0 % | 0 % |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | pbo_eubo | 20 | 0/20 | 6 % | 0/4 | 5 % | 0 % | 0 % |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0/20 | 9 % | 0/4 | 0 % | 0 % | 0 % |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0/20 | 2 % | 0/4 | 0 % | 0 % | 0 % |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0/20 | 1 % | 0/4 | 0 % | 0 % | 0 % |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | bope | 20 | 13/20 | 93 % | 2/5 | – | 65 % | 40 % |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0/20 | 44 % | 2/5 | 0 % | 0 % | 0 % |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0/20 | 40 % | 2/5 | 0 % | 0 % | 0 % |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | pbo_eubo | 20 | 0/20 | 39 % | 2/5 | 9 % | 0 % | 0 % |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0/20 | 39 % | 2/5 | 0 % | 0 % | 0 % |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0/20 | 43 % | 2/5 | 0 % | 0 % | 0 % |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0/20 | 37 % | 2/5 | 0 % | 0 % | 0 % |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | bope | 20 | 0/20 | 71 % | 2/7 | – | 0 % | 0 % |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0/20 | 32 % | 2/7 | 0 % | 0 % | 0 % |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0/20 | 36 % | 2/7 | 0 % | 0 % | 0 % |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | pbo_eubo | 20 | 0/20 | 41 % | 2/7 | 2 % | 0 % | 0 % |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0/20 | 38 % | 2/7 | 0 % | 0 % | 0 % |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0/20 | 29 % | 2/7 | 0 % | 0 % | 0 % |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0/20 | 27 % | 2/7 | 0 % | 0 % | 0 % |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | bope | 20 | 0/20 | 28 % | 0/3 | – | 0 % | 0 % |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0/20 | 0 % | 0/3 | 0 % | 0 % | 0 % |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0/20 | 0 % | 0/3 | 0 % | 0 % | 0 % |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | pbo_eubo | 20 | 0/20 | 0 % | 0/3 | 15 % | 0 % | 0 % |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0/20 | 0 % | 0/3 | 0 % | 0 % | 0 % |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0/20 | 0 % | 0/3 | 0 % | 0 % | 0 % |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0/20 | 0 % | 0/3 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | bope | 20 | 0/20 | 79 % | 3/6 | – | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0/20 | 46 % | 3/6 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0/20 | 48 % | 3/6 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_eubo | 20 | 0/20 | 41 % | 3/6 | 3 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0/20 | 46 % | 3/6 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0/20 | 43 % | 3/6 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0/20 | 48 % | 3/6 | 0 % | 0 % | 0 % |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | bope | 20 | 1/20 | 69 % | 1/4 | – | 0 % | 0 % |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0/20 | 15 % | 1/4 | 0 % | 0 % | 0 % |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0/20 | 18 % | 1/4 | 0 % | 0 % | 0 % |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | pbo_eubo | 20 | 0/20 | 10 % | 1/4 | 8 % | 0 % | 0 % |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0/20 | 16 % | 1/4 | 0 % | 0 % | 0 % |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0/20 | 18 % | 1/4 | 0 % | 0 % | 0 % |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0/20 | 21 % | 1/4 | 0 % | 0 % | 0 % |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | bope | 20 | 0/20 | 81 % | 2/6 | – | 0 % | 0 % |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0/20 | 50 % | 2/6 | 0 % | 0 % | 0 % |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0/20 | 46 % | 2/6 | 0 % | 0 % | 0 % |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | pbo_eubo | 20 | 0/20 | 53 % | 2/6 | 5 % | 0 % | 0 % |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0/20 | 52 % | 2/6 | 0 % | 0 % | 0 % |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0/20 | 46 % | 2/6 | 0 % | 0 % | 0 % |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0/20 | 47 % | 2/6 | 0 % | 0 % | 0 % |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | bope | 20 | 7/20 | 88 % | 4/6 | – | 15 % | 0 % |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0/20 | 55 % | 4/6 | 0 % | 0 % | 0 % |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0/20 | 52 % | 4/6 | 0 % | 0 % | 0 % |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | pbo_eubo | 20 | 0/20 | 59 % | 4/6 | 6 % | 0 % | 0 % |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0/20 | 62 % | 4/6 | 0 % | 0 % | 0 % |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0/20 | 57 % | 4/6 | 0 % | 0 % | 0 % |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0/20 | 53 % | 4/6 | 0 % | 0 % | 0 % |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | bope | 20 | 0/20 | 79 % | 4/6 | – | 0 % | 0 % |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | ours_v2_beta1 | 20 | 0/20 | 52 % | 4/6 | 0 % | 0 % | 0 % |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | ours_v2_beta1_exacth | 20 | 0/20 | 52 % | 4/6 | 0 % | 0 % | 0 % |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | pbo_eubo | 20 | 0/20 | 51 % | 4/6 | 5 % | 0 % | 0 % |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | pbo_v2_beta1 | 20 | 0/20 | 53 % | 4/6 | 0 % | 0 % | 0 % |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | sim_design_composite_v2_beta1 | 20 | 0/20 | 51 % | 4/6 | 0 % | 0 % | 0 % |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | sim_design_composite_v2_beta1_exacth | 20 | 0/20 | 56 % | 4/6 | 0 % | 0 % | 0 % |

**Methods sharing a prefix of identical comparisons (same seed); expected when they share a code path and schedule**

| task | method 1 | method 2 | seeds | mean identical prefix (comparisons) | fully identical | identical recommendations |
| --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 26.5 | 4 | 4 |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v2_beta1_exacth | sim_design_composite_v2_beta1_exacth | 20 | 37.8 | 7 | 7 |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 7.2 | 1 | 1 |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v2_beta1_exacth | sim_design_composite_v2_beta1_exacth | 20 | 2.4 | 0 | 0 |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | sim_design_composite_v2_beta1 | sim_design_composite_v2_beta1_exacth | 20 | 1.2 | 0 | 0 |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 1.1 | 0 | 0 |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | ours_v2_beta1_exacth | sim_design_composite_v2_beta1_exacth | 20 | 1.1 | 0 | 0 |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 56.4 | 9 | 9 |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1_exacth | sim_design_composite_v2_beta1_exacth | 20 | 66.8 | 11 | 11 |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 14.8 | 2 | 2 |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1_exacth | sim_design_composite_v2_beta1_exacth | 20 | 4.0 | 0 | 0 |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 14.4 | 2 | 2 |
| RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 | ours_v2_beta1_exacth | sim_design_composite_v2_beta1_exacth | 20 | 8.2 | 1 | 1 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 19.5 | 2 | 2 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1_exacth | sim_design_composite_v2_beta1_exacth | 20 | 3.0 | 0 | 0 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v2_beta1 | sim_design_composite_v2_beta1_exacth | 20 | 1.0 | 0 | 0 |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 26.5 | 4 | 4 |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | ours_v2_beta1_exacth | sim_design_composite_v2_beta1_exacth | 20 | 23.3 | 3 | 3 |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 2.2 | 0 | 0 |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | ours_v2_beta1_exacth | sim_design_composite_v2_beta1_exacth | 20 | 7.0 | 1 | 1 |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 3.3 | 0 | 0 |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | ours_v2_beta1_exacth | sim_design_composite_v2_beta1_exacth | 20 | 2.9 | 0 | 0 |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 63.7 | 9 | 9 |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | ours_v2_beta1_exacth | sim_design_composite_v2_beta1_exacth | 20 | 60.2 | 6 | 6 |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 11.9 | 2 | 2 |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | ours_v2_beta1_exacth | sim_design_composite_v2_beta1_exacth | 20 | 6.9 | 1 | 1 |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 17.6 | 3 | 3 |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | ours_v2_beta1_exacth | sim_design_composite_v2_beta1_exacth | 20 | 15.3 | 2 | 2 |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 8.8 | 1 | 1 |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | ours_v2_beta1_exacth | sim_design_composite_v2_beta1_exacth | 20 | 8.9 | 1 | 1 |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 2.0 | 0 | 0 |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | ours_v2_beta1_exacth | sim_design_composite_v2_beta1_exacth | 20 | 2.9 | 0 | 0 |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | sim_design_composite_v2_beta1 | sim_design_composite_v2_beta1_exacth | 20 | 1.1 | 0 | 0 |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 32.8 | 6 | 6 |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | ours_v2_beta1_exacth | sim_design_composite_v2_beta1_exacth | 20 | 37.9 | 7 | 7 |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 2.1 | 0 | 0 |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | ours_v2_beta1_exacth | sim_design_composite_v2_beta1_exacth | 20 | 8.0 | 1 | 1 |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 18.9 | 3 | 3 |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | ours_v2_beta1_exacth | sim_design_composite_v2_beta1_exacth | 20 | 9.5 | 1 | 1 |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 48.9 | 8 | 8 |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | ours_v2_beta1_exacth | sim_design_composite_v2_beta1_exacth | 20 | 68.0 | 12 | 12 |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 3.5 | 0 | 0 |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1_exacth | sim_design_composite_v2_beta1_exacth | 20 | 11.9 | 1 | 1 |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 25.2 | 4 | 4 |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | ours_v2_beta1_exacth | sim_design_composite_v2_beta1_exacth | 20 | 34.2 | 6 | 6 |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | sim_design_composite_v2_beta1 | sim_design_composite_v2_beta1_exacth | 20 | 1.1 | 0 | 0 |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 3.6 | 0 | 0 |
| RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 | ours_v2_beta1_exacth | sim_design_composite_v2_beta1_exacth | 20 | 5.2 | 0 | 0 |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 12.7 | 2 | 2 |
| RE42/priority/held_back/lam=1.82/native/err=0.3/b100 | ours_v2_beta1_exacth | sim_design_composite_v2_beta1_exacth | 20 | 9.6 | 1 | 1 |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 3.4 | 0 | 0 |
| RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 | ours_v2_beta1_exacth | sim_design_composite_v2_beta1_exacth | 20 | 12.7 | 1 | 1 |

## F. Determinism (reruns) — PASS

- **INFO** determinism: 3/3 randomly chosen logs reproduced bit-identically with a snapshot of /pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521_suite (content hash bdad7f6e3f9c); candidates: 3360 of 3840 logs
- **PASS** rerun of RE34_priority_bump_lam3.37_dnat_648b7a__ours_v2_beta1__b100__s17.json: 126 queries and 10 checkpoint regrets bit-identical (threads 1)
- **PASS** rerun of RE61_chebyshev_bump_lam2.76_dnat_85c11a__pbo_v2_beta1__b100__s18.json: 100 queries and 10 checkpoint regrets bit-identical (threads 1)
- **PASS** rerun of RE34_chebyshev_bump_lam3.28_dnat_7668b1__pbo_v2_beta1__b100__s16.json: 100 queries and 10 checkpoint regrets bit-identical (threads 1)

## G. Statistics (independent recomputation) — WARN

- **WARN** 2 different tasks in this directory share λ = 1.82 (RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100; RE42/priority/held_back/lam=1.82/native/err=0.3/b100): a summary or figure keyed by (λ, method) would overwrite or pool runs of different tasks — check the project's summary with --diff-summary
- **NA** no project summary given (--diff-summary FILE): the audit's tables were not diffed against the project's
- **INFO** statistics written to reports/suite/suite_breadth_stats.csv (one row per task × method × checkpoint, and per method pair)
- **PASS** independent statistics computed per task for 24 task(s); nothing is pooled across tasks; paired differences use the seed intersection

**RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.02696**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.2662 ± 0.0041 | 9.87 | 0.2702 |
| oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0001 ± 0.0000 | 0.00 | 6.0e-05 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0062 ± 0.0007 | 0.23 | 0.0067 |
| ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0101 ± 0.0013 | 0.38 | 0.0088 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0197 ± 0.0032 | 0.73 | 0.0167 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0110 ± 0.0020 | 0.41 | 0.0110 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0084 ± 0.0016 | 0.31 | 0.0079 |
| sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0099 ± 0.0015 | 0.37 | 0.0099 |

**RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − oracle | 20 | +0.2660 ± 0.0041 | +9.87 | 0/20 |
| bope − ours_v2_beta1 | 20 | +0.2600 ± 0.0043 | +9.64 | 0/20 |
| bope − ours_v2_beta1_exacth | 20 | +0.2560 ± 0.0042 | +9.49 | 0/20 |
| bope − pbo_eubo | 20 | +0.2464 ± 0.0048 | +9.14 | 0/20 |
| bope − pbo_v2_beta1 | 20 | +0.2552 ± 0.0046 | +9.46 | 0/20 |
| bope − sim_design_composite_v2_beta1 | 20 | +0.2578 ± 0.0052 | +9.56 | 0/20 |
| bope − sim_design_composite_v2_beta1_exacth | 20 | +0.2562 ± 0.0041 | +9.50 | 0/20 |
| oracle − ours_v2_beta1 | 20 | -0.0061 ± 0.0007 | -0.23 | 20/20 |
| oracle − ours_v2_beta1_exacth | 20 | -0.0100 ± 0.0013 | -0.37 | 20/20 |
| oracle − pbo_eubo | 20 | -0.0196 ± 0.0032 | -0.73 | 20/20 |
| oracle − pbo_v2_beta1 | 20 | -0.0109 ± 0.0021 | -0.40 | 20/20 |
| oracle − sim_design_composite_v2_beta1 | 20 | -0.0083 ± 0.0016 | -0.31 | 20/20 |
| oracle − sim_design_composite_v2_beta1_exacth | 20 | -0.0098 ± 0.0016 | -0.36 | 20/20 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 20 | -0.0039 ± 0.0018 | -0.15 | 11/20 |
| ours_v2_beta1 − pbo_eubo | 20 | -0.0135 ± 0.0031 | -0.50 | 19/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | -0.0048 ± 0.0024 | -0.18 | 13/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0022 ± 0.0015 | -0.08 | 10/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | -0.0037 ± 0.0018 | -0.14 | 10/20 |
| ours_v2_beta1_exacth − pbo_eubo | 20 | -0.0096 ± 0.0036 | -0.36 | 17/20 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 20 | -0.0009 ± 0.0023 | -0.03 | 8/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 20 | +0.0017 ± 0.0023 | +0.06 | 9/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 20 | +0.0002 ± 0.0018 | +0.01 | 5/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | +0.0087 ± 0.0038 | +0.32 | 3/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | +0.0113 ± 0.0034 | +0.42 | 3/20 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 20 | +0.0098 ± 0.0034 | +0.36 | 4/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0026 ± 0.0029 | +0.10 | 9/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | +0.0010 ± 0.0025 | +0.04 | 10/20 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | -0.0015 ± 0.0025 | -0.06 | 11/20 |

**RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.02740**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.2895 ± 0.0047 | 10.57 | 0.2953 |
| oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0026 ± 0.0004 | 0.09 | 0.0024 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0212 ± 0.0020 | 0.78 | 0.0206 |
| ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0234 ± 0.0033 | 0.85 | 0.0189 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0287 ± 0.0027 | 1.05 | 0.0247 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0206 ± 0.0020 | 0.75 | 0.0199 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0242 ± 0.0036 | 0.88 | 0.0193 |
| sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0185 ± 0.0027 | 0.67 | 0.0175 |

**RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − oracle | 20 | +0.2869 ± 0.0048 | +10.47 | 0/20 |
| bope − ours_v2_beta1 | 20 | +0.2683 ± 0.0063 | +9.79 | 0/20 |
| bope − ours_v2_beta1_exacth | 20 | +0.2661 ± 0.0060 | +9.71 | 0/20 |
| bope − pbo_eubo | 20 | +0.2608 ± 0.0051 | +9.52 | 0/20 |
| bope − pbo_v2_beta1 | 20 | +0.2689 ± 0.0050 | +9.81 | 0/20 |
| bope − sim_design_composite_v2_beta1 | 20 | +0.2653 ± 0.0051 | +9.68 | 0/20 |
| bope − sim_design_composite_v2_beta1_exacth | 20 | +0.2710 ± 0.0054 | +9.89 | 0/20 |
| oracle − ours_v2_beta1 | 20 | -0.0187 ± 0.0020 | -0.68 | 20/20 |
| oracle − ours_v2_beta1_exacth | 20 | -0.0208 ± 0.0032 | -0.76 | 20/20 |
| oracle − pbo_eubo | 20 | -0.0261 ± 0.0029 | -0.95 | 20/20 |
| oracle − pbo_v2_beta1 | 20 | -0.0180 ± 0.0020 | -0.66 | 20/20 |
| oracle − sim_design_composite_v2_beta1 | 20 | -0.0216 ± 0.0037 | -0.79 | 20/20 |
| oracle − sim_design_composite_v2_beta1_exacth | 20 | -0.0159 ± 0.0027 | -0.58 | 19/20 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 20 | -0.0021 ± 0.0035 | -0.08 | 10/20 |
| ours_v2_beta1 − pbo_eubo | 20 | -0.0074 ± 0.0038 | -0.27 | 11/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | +0.0007 ± 0.0028 | +0.02 | 8/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0029 ± 0.0045 | -0.11 | 8/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | +0.0028 ± 0.0030 | +0.10 | 7/20 |
| ours_v2_beta1_exacth − pbo_eubo | 20 | -0.0053 ± 0.0047 | -0.19 | 12/20 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 20 | +0.0028 ± 0.0040 | +0.10 | 11/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 20 | -0.0008 ± 0.0050 | -0.03 | 11/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 20 | +0.0049 ± 0.0045 | +0.18 | 6/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | +0.0081 ± 0.0035 | +0.29 | 8/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | +0.0045 ± 0.0047 | +0.16 | 7/20 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 20 | +0.0102 ± 0.0035 | +0.37 | 3/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0036 ± 0.0032 | -0.13 | 9/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | +0.0021 ± 0.0031 | +0.08 | 7/20 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | +0.0057 ± 0.0047 | +0.21 | 9/20 |

**RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.07800**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.7810 ± 0.0000 | 10.01 | 0.7810 |
| oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0001 ± 0.0000 | 0.00 | 4.8e-05 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0230 ± 0.0065 | 0.30 | 0.0188 |
| ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0235 ± 0.0066 | 0.30 | 0.0135 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0489 ± 0.0088 | 0.63 | 0.0352 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0219 ± 0.0066 | 0.28 | 0.0171 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0184 ± 0.0031 | 0.24 | 0.0140 |
| sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0254 ± 0.0138 | 0.33 | 0.0080 |

**RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − oracle | 20 | +0.7809 ± 0.0000 | +10.01 | 0/20 |
| bope − ours_v2_beta1 | 20 | +0.7579 ± 0.0065 | +9.72 | 0/20 |
| bope − ours_v2_beta1_exacth | 20 | +0.7575 ± 0.0066 | +9.71 | 0/20 |
| bope − pbo_eubo | 20 | +0.7321 ± 0.0088 | +9.39 | 0/20 |
| bope − pbo_v2_beta1 | 20 | +0.7590 ± 0.0066 | +9.73 | 0/20 |
| bope − sim_design_composite_v2_beta1 | 20 | +0.7626 ± 0.0031 | +9.78 | 0/20 |
| bope − sim_design_composite_v2_beta1_exacth | 20 | +0.7555 ± 0.0138 | +9.69 | 0/20 |
| oracle − ours_v2_beta1 | 20 | -0.0229 ± 0.0065 | -0.29 | 20/20 |
| oracle − ours_v2_beta1_exacth | 20 | -0.0234 ± 0.0066 | -0.30 | 20/20 |
| oracle − pbo_eubo | 20 | -0.0488 ± 0.0088 | -0.63 | 20/20 |
| oracle − pbo_v2_beta1 | 20 | -0.0219 ± 0.0066 | -0.28 | 20/20 |
| oracle − sim_design_composite_v2_beta1 | 20 | -0.0183 ± 0.0031 | -0.23 | 20/20 |
| oracle − sim_design_composite_v2_beta1_exacth | 20 | -0.0253 ± 0.0138 | -0.32 | 20/20 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 20 | -0.0004 ± 0.0101 | -0.01 | 10/20 |
| ours_v2_beta1 − pbo_eubo | 20 | -0.0258 ± 0.0115 | -0.33 | 17/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | +0.0011 ± 0.0099 | +0.01 | 11/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0047 ± 0.0082 | +0.06 | 11/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | -0.0024 ± 0.0155 | -0.03 | 9/20 |
| ours_v2_beta1_exacth − pbo_eubo | 20 | -0.0254 ± 0.0114 | -0.33 | 16/20 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 20 | +0.0015 ± 0.0099 | +0.02 | 8/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 20 | +0.0051 ± 0.0071 | +0.07 | 9/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 20 | -0.0020 ± 0.0149 | -0.03 | 6/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | +0.0269 ± 0.0102 | +0.34 | 3/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | +0.0305 ± 0.0099 | +0.39 | 3/20 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 20 | +0.0234 ± 0.0122 | +0.30 | 4/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0036 ± 0.0070 | +0.05 | 10/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | -0.0035 ± 0.0149 | -0.04 | 8/20 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | -0.0071 ± 0.0145 | -0.09 | 5/20 |

**RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.00940**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0941 ± 0.0060 | 10.01 | 0.0960 |
| oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0000 ± 0.0000 | 0.00 | 1.5e-05 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0007 ± 0.0002 | 0.08 | 0.0003 |
| ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0027 ± 0.0014 | 0.29 | 0.0011 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0043 ± 0.0007 | 0.45 | 0.0035 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0008 ± 0.0001 | 0.08 | 0.0008 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0015 ± 0.0005 | 0.16 | 0.0007 |
| sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0013 ± 0.0003 | 0.14 | 0.0010 |

**RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − oracle | 20 | +0.0941 ± 0.0060 | +10.01 | 0/20 |
| bope − ours_v2_beta1 | 20 | +0.0934 ± 0.0060 | +9.94 | 0/20 |
| bope − ours_v2_beta1_exacth | 20 | +0.0914 ± 0.0065 | +9.72 | 0/20 |
| bope − pbo_eubo | 20 | +0.0899 ± 0.0060 | +9.56 | 0/20 |
| bope − pbo_v2_beta1 | 20 | +0.0933 ± 0.0060 | +9.93 | 0/20 |
| bope − sim_design_composite_v2_beta1 | 20 | +0.0926 ± 0.0060 | +9.85 | 0/20 |
| bope − sim_design_composite_v2_beta1_exacth | 20 | +0.0928 ± 0.0061 | +9.87 | 0/20 |
| oracle − ours_v2_beta1 | 20 | -0.0007 ± 0.0002 | -0.07 | 19/20 |
| oracle − ours_v2_beta1_exacth | 20 | -0.0027 ± 0.0014 | -0.29 | 20/20 |
| oracle − pbo_eubo | 20 | -0.0042 ± 0.0007 | -0.45 | 20/20 |
| oracle − pbo_v2_beta1 | 20 | -0.0008 ± 0.0001 | -0.08 | 19/20 |
| oracle − sim_design_composite_v2_beta1 | 20 | -0.0015 ± 0.0005 | -0.16 | 20/20 |
| oracle − sim_design_composite_v2_beta1_exacth | 20 | -0.0013 ± 0.0003 | -0.14 | 20/20 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 20 | -0.0020 ± 0.0014 | -0.21 | 14/20 |
| ours_v2_beta1 − pbo_eubo | 20 | -0.0035 ± 0.0008 | -0.38 | 19/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | -0.0001 ± 0.0002 | -0.01 | 11/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0008 ± 0.0005 | -0.09 | 7/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | -0.0006 ± 0.0003 | -0.07 | 13/20 |
| ours_v2_beta1_exacth − pbo_eubo | 20 | -0.0015 ± 0.0017 | -0.16 | 14/20 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 20 | +0.0019 ± 0.0014 | +0.21 | 7/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 20 | +0.0012 ± 0.0012 | +0.13 | 6/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 20 | +0.0014 ± 0.0014 | +0.15 | 5/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | +0.0035 ± 0.0007 | +0.37 | 1/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | +0.0027 ± 0.0008 | +0.29 | 2/20 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 20 | +0.0029 ± 0.0008 | +0.31 | 5/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0007 ± 0.0005 | -0.08 | 13/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | -0.0005 ± 0.0003 | -0.06 | 12/20 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | +0.0002 ± 0.0006 | +0.02 | 13/20 |

**RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.03279**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.3197 ± 0.0071 | 9.75 | 0.3270 |
| oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0001 ± 0.0000 | 0.00 | 8.4e-05 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0070 ± 0.0028 | 0.21 | 0.0036 |
| ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0115 ± 0.0042 | 0.35 | 0.0044 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0335 ± 0.0104 | 1.02 | 0.0076 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0032 ± 0.0005 | 0.10 | 0.0027 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0085 ± 0.0021 | 0.26 | 0.0043 |
| sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0057 ± 0.0011 | 0.17 | 0.0042 |

**RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − oracle | 20 | +0.3196 ± 0.0071 | +9.75 | 0/20 |
| bope − ours_v2_beta1 | 20 | +0.3127 ± 0.0077 | +9.54 | 0/20 |
| bope − ours_v2_beta1_exacth | 20 | +0.3082 ± 0.0078 | +9.40 | 0/20 |
| bope − pbo_eubo | 20 | +0.2862 ± 0.0114 | +8.73 | 0/20 |
| bope − pbo_v2_beta1 | 20 | +0.3165 ± 0.0072 | +9.65 | 0/20 |
| bope − sim_design_composite_v2_beta1 | 20 | +0.3112 ± 0.0074 | +9.49 | 0/20 |
| bope − sim_design_composite_v2_beta1_exacth | 20 | +0.3140 ± 0.0070 | +9.58 | 0/20 |
| oracle − ours_v2_beta1 | 20 | -0.0069 ± 0.0028 | -0.21 | 20/20 |
| oracle − ours_v2_beta1_exacth | 20 | -0.0114 ± 0.0042 | -0.35 | 20/20 |
| oracle − pbo_eubo | 20 | -0.0334 ± 0.0104 | -1.02 | 20/20 |
| oracle − pbo_v2_beta1 | 20 | -0.0031 ± 0.0005 | -0.09 | 19/20 |
| oracle − sim_design_composite_v2_beta1 | 20 | -0.0084 ± 0.0021 | -0.26 | 20/20 |
| oracle − sim_design_composite_v2_beta1_exacth | 20 | -0.0056 ± 0.0011 | -0.17 | 20/20 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 20 | -0.0045 ± 0.0052 | -0.14 | 12/20 |
| ours_v2_beta1 − pbo_eubo | 20 | -0.0265 ± 0.0108 | -0.81 | 15/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | +0.0038 ± 0.0026 | +0.12 | 4/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0015 ± 0.0036 | -0.05 | 11/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | +0.0013 ± 0.0033 | +0.04 | 11/20 |
| ours_v2_beta1_exacth − pbo_eubo | 20 | -0.0220 ± 0.0111 | -0.67 | 14/20 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 20 | +0.0083 ± 0.0044 | +0.25 | 6/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 20 | +0.0030 ± 0.0047 | +0.09 | 11/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 20 | +0.0058 ± 0.0044 | +0.18 | 9/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | +0.0303 ± 0.0103 | +0.92 | 1/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | +0.0250 ± 0.0104 | +0.76 | 7/20 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 20 | +0.0278 ± 0.0110 | +0.85 | 7/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0053 ± 0.0021 | -0.16 | 14/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | -0.0025 ± 0.0014 | -0.08 | 11/20 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | +0.0028 ± 0.0023 | +0.09 | 7/20 |

**RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.1586 ± 0.0068 | 9.65 | 0.1666 |
| oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0001 ± 0.0000 | 0.01 | 2.6e-05 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0045 ± 0.0013 | 0.27 | 0.0031 |
| ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0044 ± 0.0012 | 0.27 | 0.0022 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0150 ± 0.0042 | 0.91 | 0.0094 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0019 ± 0.0004 | 0.12 | 0.0015 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0039 ± 0.0007 | 0.23 | 0.0028 |
| sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0051 ± 0.0016 | 0.31 | 0.0023 |

**RE37/chebyshev/bump[0,1,2]/lam=3.93/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − oracle | 20 | +0.1585 ± 0.0068 | +9.64 | 0/20 |
| bope − ours_v2_beta1 | 20 | +0.1541 ± 0.0067 | +9.37 | 0/20 |
| bope − ours_v2_beta1_exacth | 20 | +0.1542 ± 0.0070 | +9.38 | 0/20 |
| bope − pbo_eubo | 20 | +0.1436 ± 0.0076 | +8.73 | 0/20 |
| bope − pbo_v2_beta1 | 20 | +0.1567 ± 0.0068 | +9.53 | 0/20 |
| bope − sim_design_composite_v2_beta1 | 20 | +0.1548 ± 0.0065 | +9.41 | 0/20 |
| bope − sim_design_composite_v2_beta1_exacth | 20 | +0.1536 ± 0.0071 | +9.34 | 0/20 |
| oracle − ours_v2_beta1 | 20 | -0.0044 ± 0.0013 | -0.27 | 20/20 |
| oracle − ours_v2_beta1_exacth | 20 | -0.0043 ± 0.0012 | -0.26 | 19/20 |
| oracle − pbo_eubo | 20 | -0.0150 ± 0.0042 | -0.91 | 20/20 |
| oracle − pbo_v2_beta1 | 20 | -0.0019 ± 0.0004 | -0.11 | 20/20 |
| oracle − sim_design_composite_v2_beta1 | 20 | -0.0038 ± 0.0007 | -0.23 | 20/20 |
| oracle − sim_design_composite_v2_beta1_exacth | 20 | -0.0050 ± 0.0016 | -0.30 | 19/20 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 20 | +0.0001 ± 0.0018 | +0.01 | 10/20 |
| ours_v2_beta1 − pbo_eubo | 20 | -0.0106 ± 0.0044 | -0.64 | 16/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | +0.0026 ± 0.0014 | +0.16 | 5/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0006 ± 0.0012 | +0.04 | 8/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | -0.0006 ± 0.0020 | -0.03 | 8/20 |
| ours_v2_beta1_exacth − pbo_eubo | 20 | -0.0106 ± 0.0043 | -0.65 | 16/20 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 20 | +0.0025 ± 0.0012 | +0.15 | 8/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 20 | +0.0005 ± 0.0016 | +0.03 | 12/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 20 | -0.0007 ± 0.0015 | -0.04 | 9/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | +0.0131 ± 0.0039 | +0.80 | 2/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | +0.0112 ± 0.0043 | +0.68 | 4/20 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 20 | +0.0100 ± 0.0044 | +0.61 | 4/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0019 ± 0.0008 | -0.12 | 14/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | -0.0031 ± 0.0016 | -0.19 | 13/20 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | -0.0012 ± 0.0017 | -0.07 | 11/20 |

**RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.01254**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.1235 ± 0.0050 | 9.84 | 0.1152 |
| oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0002 ± 0.0000 | 0.02 | 0.0002 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0132 ± 0.0032 | 1.05 | 0.0066 |
| ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0107 ± 0.0018 | 0.85 | 0.0078 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0190 ± 0.0036 | 1.52 | 0.0156 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0079 ± 0.0017 | 0.63 | 0.0050 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0088 ± 0.0017 | 0.70 | 0.0062 |
| sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0055 ± 0.0008 | 0.44 | 0.0047 |

**RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − oracle | 20 | +0.1233 ± 0.0050 | +9.83 | 0/20 |
| bope − ours_v2_beta1 | 20 | +0.1103 ± 0.0061 | +8.79 | 0/20 |
| bope − ours_v2_beta1_exacth | 20 | +0.1128 ± 0.0051 | +8.99 | 0/20 |
| bope − pbo_eubo | 20 | +0.1045 ± 0.0067 | +8.33 | 0/20 |
| bope − pbo_v2_beta1 | 20 | +0.1156 ± 0.0057 | +9.21 | 0/20 |
| bope − sim_design_composite_v2_beta1 | 20 | +0.1147 ± 0.0057 | +9.14 | 0/20 |
| bope − sim_design_composite_v2_beta1_exacth | 20 | +0.1180 ± 0.0052 | +9.41 | 0/20 |
| oracle − ours_v2_beta1 | 20 | -0.0130 ± 0.0032 | -1.03 | 20/20 |
| oracle − ours_v2_beta1_exacth | 20 | -0.0105 ± 0.0018 | -0.83 | 20/20 |
| oracle − pbo_eubo | 20 | -0.0188 ± 0.0036 | -1.50 | 20/20 |
| oracle − pbo_v2_beta1 | 20 | -0.0077 ± 0.0017 | -0.61 | 20/20 |
| oracle − sim_design_composite_v2_beta1 | 20 | -0.0086 ± 0.0017 | -0.69 | 20/20 |
| oracle − sim_design_composite_v2_beta1_exacth | 20 | -0.0053 ± 0.0008 | -0.42 | 20/20 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 20 | +0.0025 ± 0.0040 | +0.20 | 11/20 |
| ours_v2_beta1 − pbo_eubo | 20 | -0.0058 ± 0.0047 | -0.47 | 14/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | +0.0053 ± 0.0037 | +0.42 | 7/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0044 ± 0.0027 | +0.35 | 7/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | +0.0077 ± 0.0032 | +0.61 | 5/20 |
| ours_v2_beta1_exacth − pbo_eubo | 20 | -0.0084 ± 0.0040 | -0.67 | 13/20 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 20 | +0.0028 ± 0.0028 | +0.22 | 8/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 20 | +0.0018 ± 0.0027 | +0.15 | 8/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 20 | +0.0052 ± 0.0019 | +0.41 | 4/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | +0.0111 ± 0.0040 | +0.89 | 4/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | +0.0102 ± 0.0035 | +0.81 | 3/20 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 20 | +0.0136 ± 0.0034 | +1.08 | 3/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0009 ± 0.0025 | -0.07 | 12/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | +0.0024 ± 0.0018 | +0.19 | 11/20 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | +0.0034 ± 0.0018 | +0.27 | 6/20 |

**RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.07527**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.7342 ± 0.0166 | 9.75 | 0.7508 |
| oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0001 ± 0.0000 | 0.00 | 7.2e-05 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0241 ± 0.0060 | 0.32 | 0.0152 |
| ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0182 ± 0.0045 | 0.24 | 0.0101 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0284 ± 0.0058 | 0.38 | 0.0217 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0226 ± 0.0044 | 0.30 | 0.0166 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0349 ± 0.0097 | 0.46 | 0.0211 |
| sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0157 ± 0.0034 | 0.21 | 0.0102 |

**RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − oracle | 20 | +0.7341 ± 0.0166 | +9.75 | 0/20 |
| bope − ours_v2_beta1 | 20 | +0.7101 ± 0.0175 | +9.43 | 0/20 |
| bope − ours_v2_beta1_exacth | 20 | +0.7160 ± 0.0191 | +9.51 | 0/20 |
| bope − pbo_eubo | 20 | +0.7058 ± 0.0173 | +9.38 | 0/20 |
| bope − pbo_v2_beta1 | 20 | +0.7116 ± 0.0162 | +9.45 | 0/20 |
| bope − sim_design_composite_v2_beta1 | 20 | +0.6993 ± 0.0187 | +9.29 | 0/20 |
| bope − sim_design_composite_v2_beta1_exacth | 20 | +0.7185 ± 0.0169 | +9.54 | 0/20 |
| oracle − ours_v2_beta1 | 20 | -0.0240 ± 0.0060 | -0.32 | 20/20 |
| oracle − ours_v2_beta1_exacth | 20 | -0.0181 ± 0.0045 | -0.24 | 20/20 |
| oracle − pbo_eubo | 20 | -0.0283 ± 0.0058 | -0.38 | 20/20 |
| oracle − pbo_v2_beta1 | 20 | -0.0225 ± 0.0044 | -0.30 | 20/20 |
| oracle − sim_design_composite_v2_beta1 | 20 | -0.0348 ± 0.0097 | -0.46 | 20/20 |
| oracle − sim_design_composite_v2_beta1_exacth | 20 | -0.0156 ± 0.0034 | -0.21 | 20/20 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 20 | +0.0059 ± 0.0080 | +0.08 | 7/20 |
| ours_v2_beta1 − pbo_eubo | 20 | -0.0043 ± 0.0090 | -0.06 | 12/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | +0.0015 ± 0.0067 | +0.02 | 10/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0108 ± 0.0092 | -0.14 | 10/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | +0.0084 ± 0.0068 | +0.11 | 9/20 |
| ours_v2_beta1_exacth − pbo_eubo | 20 | -0.0102 ± 0.0078 | -0.14 | 14/20 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 20 | -0.0044 ± 0.0068 | -0.06 | 11/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 20 | -0.0167 ± 0.0108 | -0.22 | 12/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 20 | +0.0025 ± 0.0057 | +0.03 | 7/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | +0.0058 ± 0.0078 | +0.08 | 8/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | -0.0065 ± 0.0117 | -0.09 | 8/20 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 20 | +0.0127 ± 0.0061 | +0.17 | 7/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0123 ± 0.0115 | -0.16 | 12/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | +0.0069 ± 0.0064 | +0.09 | 9/20 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | +0.0192 ± 0.0105 | +0.25 | 7/20 |

**RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.06733**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.7110 ± 0.0010 | 10.56 | 0.7108 |
| oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0056 ± 0.0008 | 0.08 | 0.0045 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0638 ± 0.0053 | 0.95 | 0.0539 |
| ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0310 ± 0.0058 | 0.46 | 0.0260 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0891 ± 0.0125 | 1.32 | 0.0808 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0543 ± 0.0051 | 0.81 | 0.0476 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0480 ± 0.0110 | 0.71 | 0.0370 |
| sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0334 ± 0.0080 | 0.50 | 0.0256 |

**RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − oracle | 20 | +0.7054 ± 0.0011 | +10.48 | 0/20 |
| bope − ours_v2_beta1 | 20 | +0.6472 ± 0.0057 | +9.61 | 0/20 |
| bope − ours_v2_beta1_exacth | 20 | +0.6800 ± 0.0059 | +10.10 | 0/20 |
| bope − pbo_eubo | 20 | +0.6219 ± 0.0125 | +9.24 | 0/20 |
| bope − pbo_v2_beta1 | 20 | +0.6567 ± 0.0055 | +9.75 | 0/20 |
| bope − sim_design_composite_v2_beta1 | 20 | +0.6630 ± 0.0109 | +9.85 | 0/20 |
| bope − sim_design_composite_v2_beta1_exacth | 20 | +0.6776 ± 0.0084 | +10.06 | 0/20 |
| oracle − ours_v2_beta1 | 20 | -0.0582 ± 0.0054 | -0.86 | 20/20 |
| oracle − ours_v2_beta1_exacth | 20 | -0.0254 ± 0.0059 | -0.38 | 18/20 |
| oracle − pbo_eubo | 20 | -0.0834 ± 0.0124 | -1.24 | 20/20 |
| oracle − pbo_v2_beta1 | 20 | -0.0487 ± 0.0056 | -0.72 | 20/20 |
| oracle − sim_design_composite_v2_beta1 | 20 | -0.0424 ± 0.0108 | -0.63 | 20/20 |
| oracle − sim_design_composite_v2_beta1_exacth | 20 | -0.0278 ± 0.0079 | -0.41 | 15/20 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 20 | +0.0328 ± 0.0082 | +0.49 | 3/20 |
| ours_v2_beta1 − pbo_eubo | 20 | -0.0253 ± 0.0134 | -0.38 | 13/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | +0.0095 ± 0.0075 | +0.14 | 7/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0158 ± 0.0123 | +0.24 | 3/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | +0.0304 ± 0.0104 | +0.45 | 4/20 |
| ours_v2_beta1_exacth − pbo_eubo | 20 | -0.0580 ± 0.0153 | -0.86 | 15/20 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 20 | -0.0233 ± 0.0072 | -0.35 | 17/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 20 | -0.0170 ± 0.0123 | -0.25 | 12/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 20 | -0.0024 ± 0.0104 | -0.04 | 9/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | +0.0347 ± 0.0141 | +0.52 | 6/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | +0.0411 ± 0.0162 | +0.61 | 5/20 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 20 | +0.0556 ± 0.0156 | +0.83 | 4/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0064 ± 0.0128 | +0.09 | 5/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | +0.0209 ± 0.0099 | +0.31 | 5/20 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | +0.0146 ± 0.0133 | +0.22 | 7/20 |

**RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.07374**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.7472 ± 0.0032 | 10.13 | 0.7412 |
| oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0002 ± 0.0000 | 0.00 | 0.0001 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0604 ± 0.0082 | 0.82 | 0.0570 |
| ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0663 ± 0.0103 | 0.90 | 0.0669 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.1191 ± 0.0117 | 1.61 | 0.1198 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0339 ± 0.0068 | 0.46 | 0.0264 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0493 ± 0.0075 | 0.67 | 0.0481 |
| sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0618 ± 0.0098 | 0.84 | 0.0549 |

**RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − oracle | 20 | +0.7471 ± 0.0032 | +10.13 | 0/20 |
| bope − ours_v2_beta1 | 20 | +0.6868 ± 0.0086 | +9.31 | 0/20 |
| bope − ours_v2_beta1_exacth | 20 | +0.6810 ± 0.0094 | +9.23 | 0/20 |
| bope − pbo_eubo | 20 | +0.6282 ± 0.0130 | +8.52 | 0/20 |
| bope − pbo_v2_beta1 | 20 | +0.7133 ± 0.0088 | +9.67 | 0/20 |
| bope − sim_design_composite_v2_beta1 | 20 | +0.6980 ± 0.0082 | +9.47 | 0/20 |
| bope − sim_design_composite_v2_beta1_exacth | 20 | +0.6854 ± 0.0110 | +9.29 | 0/20 |
| oracle − ours_v2_beta1 | 20 | -0.0603 ± 0.0082 | -0.82 | 20/20 |
| oracle − ours_v2_beta1_exacth | 20 | -0.0661 ± 0.0103 | -0.90 | 20/20 |
| oracle − pbo_eubo | 20 | -0.1189 ± 0.0117 | -1.61 | 20/20 |
| oracle − pbo_v2_beta1 | 20 | -0.0337 ± 0.0068 | -0.46 | 20/20 |
| oracle − sim_design_composite_v2_beta1 | 20 | -0.0491 ± 0.0075 | -0.67 | 20/20 |
| oracle − sim_design_composite_v2_beta1_exacth | 20 | -0.0617 ± 0.0098 | -0.84 | 20/20 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 20 | -0.0058 ± 0.0150 | -0.08 | 10/20 |
| ours_v2_beta1 − pbo_eubo | 20 | -0.0586 ± 0.0148 | -0.79 | 17/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | +0.0266 ± 0.0099 | +0.36 | 6/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0112 ± 0.0102 | +0.15 | 9/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | -0.0014 ± 0.0102 | -0.02 | 13/20 |
| ours_v2_beta1_exacth − pbo_eubo | 20 | -0.0528 ± 0.0154 | -0.72 | 17/20 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 20 | +0.0324 ± 0.0143 | +0.44 | 8/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 20 | +0.0170 ± 0.0125 | +0.23 | 8/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 20 | +0.0044 ± 0.0148 | +0.06 | 8/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | +0.0852 ± 0.0141 | +1.16 | 3/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | +0.0698 ± 0.0131 | +0.95 | 2/20 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 20 | +0.0572 ± 0.0158 | +0.78 | 5/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0154 ± 0.0092 | -0.21 | 14/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | -0.0279 ± 0.0113 | -0.38 | 15/20 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | -0.0126 ± 0.0108 | -0.17 | 9/20 |

**RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.16234**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 1.5454 ± 0.0516 | 9.52 | 1.5796 |
| oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0003 ± 0.0001 | 0.00 | 0.0001 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0322 ± 0.0103 | 0.20 | 0.0142 |
| ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0483 ± 0.0092 | 0.30 | 0.0375 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0924 ± 0.0257 | 0.57 | 0.0414 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0262 ± 0.0098 | 0.16 | 0.0093 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0398 ± 0.0141 | 0.24 | 0.0196 |
| sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0615 ± 0.0113 | 0.38 | 0.0476 |

**RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − oracle | 20 | +1.5451 ± 0.0516 | +9.52 | 0/20 |
| bope − ours_v2_beta1 | 20 | +1.5132 ± 0.0546 | +9.32 | 0/20 |
| bope − ours_v2_beta1_exacth | 20 | +1.4972 ± 0.0559 | +9.22 | 0/20 |
| bope − pbo_eubo | 20 | +1.4531 ± 0.0580 | +8.95 | 0/20 |
| bope − pbo_v2_beta1 | 20 | +1.5193 ± 0.0520 | +9.36 | 0/20 |
| bope − sim_design_composite_v2_beta1 | 20 | +1.5057 ± 0.0548 | +9.27 | 0/20 |
| bope − sim_design_composite_v2_beta1_exacth | 20 | +1.4840 ± 0.0568 | +9.14 | 0/20 |
| oracle − ours_v2_beta1 | 20 | -0.0319 ± 0.0103 | -0.20 | 20/20 |
| oracle − ours_v2_beta1_exacth | 20 | -0.0480 ± 0.0092 | -0.30 | 20/20 |
| oracle − pbo_eubo | 20 | -0.0920 ± 0.0257 | -0.57 | 19/20 |
| oracle − pbo_v2_beta1 | 20 | -0.0259 ± 0.0098 | -0.16 | 20/20 |
| oracle − sim_design_composite_v2_beta1 | 20 | -0.0395 ± 0.0141 | -0.24 | 20/20 |
| oracle − sim_design_composite_v2_beta1_exacth | 20 | -0.0611 ± 0.0113 | -0.38 | 20/20 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 20 | -0.0160 ± 0.0113 | -0.10 | 14/20 |
| ours_v2_beta1 − pbo_eubo | 20 | -0.0601 ± 0.0273 | -0.37 | 14/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | +0.0061 ± 0.0152 | +0.04 | 7/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0075 ± 0.0074 | -0.05 | 8/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | -0.0292 ± 0.0109 | -0.18 | 14/20 |
| ours_v2_beta1_exacth − pbo_eubo | 20 | -0.0441 ± 0.0275 | -0.27 | 12/20 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 20 | +0.0221 ± 0.0131 | +0.14 | 5/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 20 | +0.0085 ± 0.0137 | +0.05 | 10/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 20 | -0.0132 ± 0.0096 | -0.08 | 10/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | +0.0662 ± 0.0199 | +0.41 | 4/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | +0.0526 ± 0.0278 | +0.32 | 5/20 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 20 | +0.0309 ± 0.0235 | +0.19 | 10/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0136 ± 0.0188 | -0.08 | 13/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | -0.0353 ± 0.0118 | -0.22 | 16/20 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | -0.0217 ± 0.0130 | -0.13 | 11/20 |

**RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.06421**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.6429 ± 0.0003 | 10.01 | 0.6430 |
| oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0002 ± 0.0000 | 0.00 | 0.0002 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0090 ± 0.0016 | 0.14 | 0.0070 |
| ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0116 ± 0.0022 | 0.18 | 0.0096 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0379 ± 0.0096 | 0.59 | 0.0189 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0044 ± 0.0009 | 0.07 | 0.0028 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0168 ± 0.0038 | 0.26 | 0.0092 |
| sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0149 ± 0.0034 | 0.23 | 0.0092 |

**RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − oracle | 20 | +0.6427 ± 0.0003 | +10.01 | 0/20 |
| bope − ours_v2_beta1 | 20 | +0.6339 ± 0.0016 | +9.87 | 0/20 |
| bope − ours_v2_beta1_exacth | 20 | +0.6313 ± 0.0021 | +9.83 | 0/20 |
| bope − pbo_eubo | 20 | +0.6050 ± 0.0095 | +9.42 | 0/20 |
| bope − pbo_v2_beta1 | 20 | +0.6385 ± 0.0011 | +9.94 | 0/20 |
| bope − sim_design_composite_v2_beta1 | 20 | +0.6261 ± 0.0038 | +9.75 | 0/20 |
| bope − sim_design_composite_v2_beta1_exacth | 20 | +0.6280 ± 0.0034 | +9.78 | 0/20 |
| oracle − ours_v2_beta1 | 20 | -0.0088 ± 0.0016 | -0.14 | 20/20 |
| oracle − ours_v2_beta1_exacth | 20 | -0.0114 ± 0.0022 | -0.18 | 20/20 |
| oracle − pbo_eubo | 20 | -0.0376 ± 0.0096 | -0.59 | 20/20 |
| oracle − pbo_v2_beta1 | 20 | -0.0042 ± 0.0009 | -0.07 | 20/20 |
| oracle − sim_design_composite_v2_beta1 | 20 | -0.0166 ± 0.0038 | -0.26 | 20/20 |
| oracle − sim_design_composite_v2_beta1_exacth | 20 | -0.0147 ± 0.0033 | -0.23 | 20/20 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 20 | -0.0026 ± 0.0025 | -0.04 | 12/20 |
| ours_v2_beta1 − pbo_eubo | 20 | -0.0289 ± 0.0103 | -0.45 | 15/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | +0.0046 ± 0.0013 | +0.07 | 5/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0078 ± 0.0041 | -0.12 | 11/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | -0.0059 ± 0.0041 | -0.09 | 12/20 |
| ours_v2_beta1_exacth − pbo_eubo | 20 | -0.0263 ± 0.0098 | -0.41 | 14/20 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 20 | +0.0072 ± 0.0023 | +0.11 | 5/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 20 | -0.0052 ± 0.0049 | -0.08 | 10/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 20 | -0.0033 ± 0.0043 | -0.05 | 10/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | +0.0335 ± 0.0099 | +0.52 | 1/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | +0.0210 ± 0.0106 | +0.33 | 7/20 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 20 | +0.0230 ± 0.0104 | +0.36 | 5/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0124 ± 0.0039 | -0.19 | 15/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | -0.0105 ± 0.0036 | -0.16 | 16/20 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | +0.0019 ± 0.0044 | +0.03 | 9/20 |

**RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.19072**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 2.2408 ± 0.2107 | 11.75 | 1.9104 |
| oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0036 ± 0.0031 | 0.02 | 0.0003 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0819 ± 0.0165 | 0.43 | 0.0645 |
| ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0680 ± 0.0123 | 0.36 | 0.0651 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.2017 ± 0.0417 | 1.06 | 0.1310 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0698 ± 0.0170 | 0.37 | 0.0651 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0868 ± 0.0188 | 0.45 | 0.0728 |
| sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0885 ± 0.0181 | 0.46 | 0.0747 |

**RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − oracle | 20 | +2.2372 ± 0.2096 | +11.73 | 0/20 |
| bope − ours_v2_beta1 | 20 | +2.1589 ± 0.2105 | +11.32 | 0/20 |
| bope − ours_v2_beta1_exacth | 20 | +2.1728 ± 0.2167 | +11.39 | 0/20 |
| bope − pbo_eubo | 20 | +2.0391 ± 0.2177 | +10.69 | 0/20 |
| bope − pbo_v2_beta1 | 20 | +2.1710 ± 0.2119 | +11.38 | 0/20 |
| bope − sim_design_composite_v2_beta1 | 20 | +2.1540 ± 0.2065 | +11.29 | 0/20 |
| bope − sim_design_composite_v2_beta1_exacth | 20 | +2.1523 ± 0.2108 | +11.29 | 0/20 |
| oracle − ours_v2_beta1 | 20 | -0.0783 ± 0.0171 | -0.41 | 19/20 |
| oracle − ours_v2_beta1_exacth | 20 | -0.0645 ± 0.0134 | -0.34 | 19/20 |
| oracle − pbo_eubo | 20 | -0.1981 ± 0.0411 | -1.04 | 20/20 |
| oracle − pbo_v2_beta1 | 20 | -0.0662 ± 0.0178 | -0.35 | 19/20 |
| oracle − sim_design_composite_v2_beta1 | 20 | -0.0832 ± 0.0167 | -0.44 | 20/20 |
| oracle − sim_design_composite_v2_beta1_exacth | 20 | -0.0849 ± 0.0186 | -0.45 | 20/20 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 20 | +0.0139 ± 0.0189 | +0.07 | 7/20 |
| ours_v2_beta1 − pbo_eubo | 20 | -0.1198 ± 0.0449 | -0.63 | 13/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | +0.0121 ± 0.0249 | +0.06 | 9/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0049 ± 0.0276 | -0.03 | 8/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | -0.0066 ± 0.0237 | -0.03 | 9/20 |
| ours_v2_beta1_exacth − pbo_eubo | 20 | -0.1336 ± 0.0418 | -0.70 | 16/20 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 20 | -0.0018 ± 0.0210 | -0.01 | 10/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 20 | -0.0187 ± 0.0252 | -0.10 | 12/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 20 | -0.0204 ± 0.0209 | -0.11 | 11/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | +0.1319 ± 0.0465 | +0.69 | 4/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | +0.1149 ± 0.0451 | +0.60 | 6/20 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 20 | +0.1132 ± 0.0471 | +0.59 | 6/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0170 ± 0.0291 | -0.09 | 13/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | -0.0187 ± 0.0132 | -0.10 | 13/20 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | -0.0017 ± 0.0275 | -0.01 | 8/20 |

**RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.09746**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 1.8125 ± 0.1991 | 18.60 | 1.6064 |
| oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0002 ± 0.0000 | 0.00 | 0.0002 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0160 ± 0.0043 | 0.16 | 0.0103 |
| ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0234 ± 0.0055 | 0.24 | 0.0189 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0451 ± 0.0098 | 0.46 | 0.0337 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0122 ± 0.0033 | 0.13 | 0.0093 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0207 ± 0.0051 | 0.21 | 0.0155 |
| sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0191 ± 0.0053 | 0.20 | 0.0098 |

**RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − oracle | 20 | +1.8124 ± 0.1991 | +18.60 | 0/20 |
| bope − ours_v2_beta1 | 20 | +1.7965 ± 0.1986 | +18.43 | 0/20 |
| bope − ours_v2_beta1_exacth | 20 | +1.7891 ± 0.1991 | +18.36 | 0/20 |
| bope − pbo_eubo | 20 | +1.7674 ± 0.1957 | +18.13 | 0/20 |
| bope − pbo_v2_beta1 | 20 | +1.8003 ± 0.1990 | +18.47 | 0/20 |
| bope − sim_design_composite_v2_beta1 | 20 | +1.7918 ± 0.1986 | +18.38 | 0/20 |
| bope − sim_design_composite_v2_beta1_exacth | 20 | +1.7935 ± 0.2007 | +18.40 | 0/20 |
| oracle − ours_v2_beta1 | 20 | -0.0158 ± 0.0043 | -0.16 | 20/20 |
| oracle − ours_v2_beta1_exacth | 20 | -0.0232 ± 0.0055 | -0.24 | 20/20 |
| oracle − pbo_eubo | 20 | -0.0450 ± 0.0098 | -0.46 | 20/20 |
| oracle − pbo_v2_beta1 | 20 | -0.0120 ± 0.0033 | -0.12 | 20/20 |
| oracle − sim_design_composite_v2_beta1 | 20 | -0.0206 ± 0.0051 | -0.21 | 20/20 |
| oracle − sim_design_composite_v2_beta1_exacth | 20 | -0.0189 ± 0.0053 | -0.19 | 20/20 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 20 | -0.0074 ± 0.0073 | -0.08 | 10/20 |
| ours_v2_beta1 − pbo_eubo | 20 | -0.0291 ± 0.0103 | -0.30 | 16/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | +0.0038 ± 0.0056 | +0.04 | 8/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0047 ± 0.0047 | -0.05 | 11/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | -0.0031 ± 0.0055 | -0.03 | 9/20 |
| ours_v2_beta1_exacth − pbo_eubo | 20 | -0.0217 ± 0.0107 | -0.22 | 12/20 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 20 | +0.0112 ± 0.0070 | +0.11 | 6/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 20 | +0.0027 ± 0.0077 | +0.03 | 9/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 20 | +0.0043 ± 0.0083 | +0.04 | 6/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | +0.0329 ± 0.0097 | +0.34 | 4/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | +0.0244 ± 0.0116 | +0.25 | 6/20 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 20 | +0.0261 ± 0.0117 | +0.27 | 2/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0085 ± 0.0063 | -0.09 | 14/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | -0.0069 ± 0.0067 | -0.07 | 10/20 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | +0.0017 ± 0.0056 | +0.02 | 6/20 |

**RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.06022**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.6401 ± 0.0030 | 10.63 | 0.6383 |
| oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0063 ± 0.0011 | 0.11 | 0.0045 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0645 ± 0.0084 | 1.07 | 0.0561 |
| ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0389 ± 0.0065 | 0.65 | 0.0336 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0968 ± 0.0117 | 1.61 | 0.0925 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0500 ± 0.0058 | 0.83 | 0.0442 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0574 ± 0.0052 | 0.95 | 0.0544 |
| sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0377 ± 0.0062 | 0.63 | 0.0366 |

**RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − oracle | 20 | +0.6337 ± 0.0036 | +10.52 | 0/20 |
| bope − ours_v2_beta1 | 20 | +0.5756 ± 0.0088 | +9.56 | 0/20 |
| bope − ours_v2_beta1_exacth | 20 | +0.6012 ± 0.0065 | +9.98 | 0/20 |
| bope − pbo_eubo | 20 | +0.5433 ± 0.0117 | +9.02 | 0/20 |
| bope − pbo_v2_beta1 | 20 | +0.5901 ± 0.0059 | +9.80 | 0/20 |
| bope − sim_design_composite_v2_beta1 | 20 | +0.5827 ± 0.0058 | +9.68 | 0/20 |
| bope − sim_design_composite_v2_beta1_exacth | 20 | +0.6024 ± 0.0068 | +10.00 | 0/20 |
| oracle − ours_v2_beta1 | 20 | -0.0581 ± 0.0084 | -0.97 | 20/20 |
| oracle − ours_v2_beta1_exacth | 20 | -0.0325 ± 0.0069 | -0.54 | 17/20 |
| oracle − pbo_eubo | 20 | -0.0905 ± 0.0120 | -1.50 | 20/20 |
| oracle − pbo_v2_beta1 | 20 | -0.0437 ± 0.0061 | -0.73 | 20/20 |
| oracle − sim_design_composite_v2_beta1 | 20 | -0.0511 ± 0.0050 | -0.85 | 20/20 |
| oracle − sim_design_composite_v2_beta1_exacth | 20 | -0.0313 ± 0.0060 | -0.52 | 18/20 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 20 | +0.0256 ± 0.0109 | +0.43 | 5/20 |
| ours_v2_beta1 − pbo_eubo | 20 | -0.0324 ± 0.0152 | -0.54 | 15/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | +0.0144 ± 0.0104 | +0.24 | 8/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0071 ± 0.0099 | +0.12 | 10/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | +0.0268 ± 0.0067 | +0.45 | 3/20 |
| ours_v2_beta1_exacth − pbo_eubo | 20 | -0.0580 ± 0.0108 | -0.96 | 18/20 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 20 | -0.0112 ± 0.0071 | -0.19 | 12/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 20 | -0.0185 ± 0.0070 | -0.31 | 16/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 20 | +0.0012 ± 0.0085 | +0.02 | 8/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | +0.0468 ± 0.0142 | +0.78 | 5/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | +0.0394 ± 0.0129 | +0.65 | 4/20 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 20 | +0.0592 ± 0.0135 | +0.98 | 4/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0074 ± 0.0075 | -0.12 | 14/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | +0.0124 ± 0.0091 | +0.21 | 7/20 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | +0.0197 ± 0.0082 | +0.33 | 4/20 |

**RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.06921**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.4975 ± 0.0414 | 7.19 | 0.4845 |
| oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0012 ± 0.0002 | 0.02 | 0.0010 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0263 ± 0.0041 | 0.38 | 0.0228 |
| ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0280 ± 0.0050 | 0.41 | 0.0232 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0479 ± 0.0071 | 0.69 | 0.0429 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0480 ± 0.0055 | 0.69 | 0.0479 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0259 ± 0.0069 | 0.37 | 0.0174 |
| sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0246 ± 0.0039 | 0.36 | 0.0219 |

**RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − oracle | 20 | +0.4963 ± 0.0414 | +7.17 | 0/20 |
| bope − ours_v2_beta1 | 20 | +0.4712 ± 0.0423 | +6.81 | 0/20 |
| bope − ours_v2_beta1_exacth | 20 | +0.4695 ± 0.0406 | +6.78 | 0/20 |
| bope − pbo_eubo | 20 | +0.4497 ± 0.0421 | +6.50 | 0/20 |
| bope − pbo_v2_beta1 | 20 | +0.4495 ± 0.0425 | +6.50 | 0/20 |
| bope − sim_design_composite_v2_beta1 | 20 | +0.4716 ± 0.0413 | +6.81 | 0/20 |
| bope − sim_design_composite_v2_beta1_exacth | 20 | +0.4729 ± 0.0428 | +6.83 | 0/20 |
| oracle − ours_v2_beta1 | 20 | -0.0251 ± 0.0041 | -0.36 | 20/20 |
| oracle − ours_v2_beta1_exacth | 20 | -0.0268 ± 0.0050 | -0.39 | 19/20 |
| oracle − pbo_eubo | 20 | -0.0467 ± 0.0071 | -0.67 | 20/20 |
| oracle − pbo_v2_beta1 | 20 | -0.0468 ± 0.0055 | -0.68 | 20/20 |
| oracle − sim_design_composite_v2_beta1 | 20 | -0.0247 ± 0.0068 | -0.36 | 20/20 |
| oracle − sim_design_composite_v2_beta1_exacth | 20 | -0.0234 ± 0.0039 | -0.34 | 19/20 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 20 | -0.0017 ± 0.0058 | -0.03 | 9/20 |
| ours_v2_beta1 − pbo_eubo | 20 | -0.0216 ± 0.0077 | -0.31 | 16/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | -0.0217 ± 0.0060 | -0.31 | 17/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0003 ± 0.0061 | +0.01 | 5/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | +0.0017 ± 0.0052 | +0.02 | 8/20 |
| ours_v2_beta1_exacth − pbo_eubo | 20 | -0.0198 ± 0.0081 | -0.29 | 14/20 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 20 | -0.0200 ± 0.0067 | -0.29 | 15/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 20 | +0.0021 ± 0.0071 | +0.03 | 8/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 20 | +0.0034 ± 0.0047 | +0.05 | 6/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | -0.0001 ± 0.0087 | -0.00 | 10/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | +0.0219 ± 0.0094 | +0.32 | 5/20 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 20 | +0.0232 ± 0.0073 | +0.34 | 3/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0220 ± 0.0091 | +0.32 | 4/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | +0.0234 ± 0.0063 | +0.34 | 6/20 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | +0.0013 ± 0.0078 | +0.02 | 10/20 |

**RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.09662**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.8557 ± 0.0466 | 8.86 | 0.9674 |
| oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0001 ± 0.0000 | 0.00 | 0.0001 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0396 ± 0.0099 | 0.41 | 0.0121 |
| ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0296 ± 0.0097 | 0.31 | 0.0181 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0922 ± 0.0140 | 0.95 | 0.0908 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0210 ± 0.0053 | 0.22 | 0.0112 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0317 ± 0.0066 | 0.33 | 0.0199 |
| sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0365 ± 0.0069 | 0.38 | 0.0285 |

**RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − oracle | 20 | +0.8555 ± 0.0466 | +8.85 | 0/20 |
| bope − ours_v2_beta1 | 20 | +0.8161 ± 0.0462 | +8.45 | 0/20 |
| bope − ours_v2_beta1_exacth | 20 | +0.8261 ± 0.0458 | +8.55 | 0/20 |
| bope − pbo_eubo | 20 | +0.7635 ± 0.0495 | +7.90 | 0/20 |
| bope − pbo_v2_beta1 | 20 | +0.8346 ± 0.0490 | +8.64 | 0/20 |
| bope − sim_design_composite_v2_beta1 | 20 | +0.8240 ± 0.0471 | +8.53 | 0/20 |
| bope − sim_design_composite_v2_beta1_exacth | 20 | +0.8191 ± 0.0493 | +8.48 | 0/20 |
| oracle − ours_v2_beta1 | 20 | -0.0395 ± 0.0099 | -0.41 | 20/20 |
| oracle − ours_v2_beta1_exacth | 20 | -0.0294 ± 0.0097 | -0.30 | 20/20 |
| oracle − pbo_eubo | 20 | -0.0920 ± 0.0140 | -0.95 | 20/20 |
| oracle − pbo_v2_beta1 | 20 | -0.0209 ± 0.0054 | -0.22 | 20/20 |
| oracle − sim_design_composite_v2_beta1 | 20 | -0.0315 ± 0.0066 | -0.33 | 20/20 |
| oracle − sim_design_composite_v2_beta1_exacth | 20 | -0.0364 ± 0.0069 | -0.38 | 20/20 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 20 | +0.0100 ± 0.0120 | +0.10 | 12/20 |
| ours_v2_beta1 − pbo_eubo | 20 | -0.0526 ± 0.0193 | -0.54 | 14/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | +0.0186 ± 0.0115 | +0.19 | 9/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0079 ± 0.0101 | +0.08 | 13/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | +0.0031 ± 0.0119 | +0.03 | 11/20 |
| ours_v2_beta1_exacth − pbo_eubo | 20 | -0.0626 ± 0.0193 | -0.65 | 16/20 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 20 | +0.0085 ± 0.0118 | +0.09 | 6/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 20 | -0.0021 ± 0.0126 | -0.02 | 11/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 20 | -0.0070 ± 0.0123 | -0.07 | 12/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | +0.0711 ± 0.0137 | +0.74 | 2/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | +0.0605 ± 0.0133 | +0.63 | 2/20 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 20 | +0.0557 ± 0.0167 | +0.58 | 5/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0107 ± 0.0075 | -0.11 | 14/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | -0.0155 ± 0.0086 | -0.16 | 13/20 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | -0.0048 ± 0.0103 | -0.05 | 11/20 |

**RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.11375**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.7261 ± 0.0625 | 6.38 | 0.7028 |
| oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0042 ± 0.0007 | 0.04 | 0.0039 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0793 ± 0.0097 | 0.70 | 0.0651 |
| ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0866 ± 0.0122 | 0.76 | 0.0643 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.1682 ± 0.0240 | 1.48 | 0.1246 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0914 ± 0.0103 | 0.80 | 0.0760 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0842 ± 0.0126 | 0.74 | 0.0699 |
| sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.1113 ± 0.0112 | 0.98 | 0.1271 |

**RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − oracle | 20 | +0.7220 ± 0.0626 | +6.35 | 0/20 |
| bope − ours_v2_beta1 | 20 | +0.6469 ± 0.0600 | +5.69 | 1/20 |
| bope − ours_v2_beta1_exacth | 20 | +0.6396 ± 0.0642 | +5.62 | 0/20 |
| bope − pbo_eubo | 20 | +0.5579 ± 0.0567 | +4.90 | 1/20 |
| bope − pbo_v2_beta1 | 20 | +0.6347 ± 0.0666 | +5.58 | 1/20 |
| bope − sim_design_composite_v2_beta1 | 20 | +0.6420 ± 0.0619 | +5.64 | 1/20 |
| bope − sim_design_composite_v2_beta1_exacth | 20 | +0.6148 ± 0.0654 | +5.40 | 1/20 |
| oracle − ours_v2_beta1 | 20 | -0.0751 ± 0.0096 | -0.66 | 19/20 |
| oracle − ours_v2_beta1_exacth | 20 | -0.0824 ± 0.0120 | -0.72 | 20/20 |
| oracle − pbo_eubo | 20 | -0.1641 ± 0.0240 | -1.44 | 20/20 |
| oracle − pbo_v2_beta1 | 20 | -0.0872 ± 0.0103 | -0.77 | 20/20 |
| oracle − sim_design_composite_v2_beta1 | 20 | -0.0800 ± 0.0126 | -0.70 | 20/20 |
| oracle − sim_design_composite_v2_beta1_exacth | 20 | -0.1072 ± 0.0113 | -0.94 | 20/20 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 20 | -0.0073 ± 0.0158 | -0.06 | 9/20 |
| ours_v2_beta1 − pbo_eubo | 20 | -0.0890 ± 0.0202 | -0.78 | 17/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | -0.0122 ± 0.0157 | -0.11 | 9/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0049 ± 0.0141 | -0.04 | 8/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | -0.0321 ± 0.0148 | -0.28 | 14/20 |
| ours_v2_beta1_exacth − pbo_eubo | 20 | -0.0817 ± 0.0293 | -0.72 | 14/20 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 20 | -0.0048 ± 0.0155 | -0.04 | 10/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 20 | +0.0024 ± 0.0179 | +0.02 | 8/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 20 | -0.0248 ± 0.0176 | -0.22 | 14/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | +0.0768 ± 0.0273 | +0.68 | 6/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | +0.0841 ± 0.0243 | +0.74 | 2/20 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 20 | +0.0569 ± 0.0282 | +0.50 | 8/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0072 ± 0.0181 | +0.06 | 8/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | -0.0199 ± 0.0121 | -0.18 | 14/20 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | -0.0271 ± 0.0179 | -0.24 | 13/20 |

**RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.19729**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 1.5907 ± 0.1132 | 8.06 | 1.6334 |
| oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0020 ± 0.0006 | 0.01 | 0.0010 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0263 ± 0.0077 | 0.13 | 0.0213 |
| ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0277 ± 0.0040 | 0.14 | 0.0230 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0803 ± 0.0172 | 0.41 | 0.0609 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0247 ± 0.0060 | 0.13 | 0.0169 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0249 ± 0.0076 | 0.13 | 0.0116 |
| sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0198 ± 0.0037 | 0.10 | 0.0139 |

**RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − oracle | 20 | +1.5887 ± 0.1133 | +8.05 | 0/20 |
| bope − ours_v2_beta1 | 20 | +1.5644 ± 0.1151 | +7.93 | 0/20 |
| bope − ours_v2_beta1_exacth | 20 | +1.5630 ± 0.1135 | +7.92 | 0/20 |
| bope − pbo_eubo | 20 | +1.5104 ± 0.1194 | +7.66 | 0/20 |
| bope − pbo_v2_beta1 | 20 | +1.5660 ± 0.1129 | +7.94 | 0/20 |
| bope − sim_design_composite_v2_beta1 | 20 | +1.5658 ± 0.1120 | +7.94 | 0/20 |
| bope − sim_design_composite_v2_beta1_exacth | 20 | +1.5709 ± 0.1126 | +7.96 | 0/20 |
| oracle − ours_v2_beta1 | 20 | -0.0243 ± 0.0077 | -0.12 | 19/20 |
| oracle − ours_v2_beta1_exacth | 20 | -0.0257 ± 0.0040 | -0.13 | 20/20 |
| oracle − pbo_eubo | 20 | -0.0783 ± 0.0173 | -0.40 | 20/20 |
| oracle − pbo_v2_beta1 | 20 | -0.0227 ± 0.0061 | -0.12 | 18/20 |
| oracle − sim_design_composite_v2_beta1 | 20 | -0.0229 ± 0.0077 | -0.12 | 19/20 |
| oracle − sim_design_composite_v2_beta1_exacth | 20 | -0.0178 ± 0.0039 | -0.09 | 19/20 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 20 | -0.0014 ± 0.0076 | -0.01 | 10/20 |
| ours_v2_beta1 − pbo_eubo | 20 | -0.0540 ± 0.0202 | -0.27 | 15/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | +0.0016 ± 0.0106 | +0.01 | 9/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0014 ± 0.0080 | +0.01 | 5/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | +0.0065 ± 0.0071 | +0.03 | 8/20 |
| ours_v2_beta1_exacth − pbo_eubo | 20 | -0.0526 ± 0.0186 | -0.27 | 14/20 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 20 | +0.0030 ± 0.0067 | +0.02 | 6/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 20 | +0.0028 ± 0.0094 | +0.01 | 7/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 20 | +0.0079 ± 0.0030 | +0.04 | 0/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | +0.0556 ± 0.0176 | +0.28 | 4/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | +0.0554 ± 0.0201 | +0.28 | 3/20 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 20 | +0.0605 ± 0.0180 | +0.31 | 5/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0002 ± 0.0106 | -0.00 | 10/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | +0.0049 ± 0.0075 | +0.02 | 10/20 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | +0.0051 ± 0.0087 | +0.03 | 12/20 |

**RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.11597**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 3.3716 ± 0.3626 | 29.07 | 3.8177 |
| oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0007 ± 0.0002 | 0.01 | 0.0004 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0412 ± 0.0080 | 0.36 | 0.0317 |
| ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0560 ± 0.0332 | 0.48 | 0.0134 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.1402 ± 0.0392 | 1.21 | 0.0669 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0457 ± 0.0080 | 0.39 | 0.0445 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0748 ± 0.0271 | 0.65 | 0.0425 |
| sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0315 ± 0.0076 | 0.27 | 0.0153 |

**RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − oracle | 20 | +3.3709 ± 0.3625 | +29.07 | 0/20 |
| bope − ours_v2_beta1 | 20 | +3.3303 ± 0.3633 | +28.72 | 0/20 |
| bope − ours_v2_beta1_exacth | 20 | +3.3155 ± 0.3753 | +28.59 | 0/20 |
| bope − pbo_eubo | 20 | +3.2314 ± 0.3665 | +27.86 | 0/20 |
| bope − pbo_v2_beta1 | 20 | +3.3259 ± 0.3626 | +28.68 | 0/20 |
| bope − sim_design_composite_v2_beta1 | 20 | +3.2968 ± 0.3675 | +28.43 | 0/20 |
| bope − sim_design_composite_v2_beta1_exacth | 20 | +3.3401 ± 0.3662 | +28.80 | 0/20 |
| oracle − ours_v2_beta1 | 20 | -0.0405 ± 0.0080 | -0.35 | 20/20 |
| oracle − ours_v2_beta1_exacth | 20 | -0.0553 ± 0.0332 | -0.48 | 20/20 |
| oracle − pbo_eubo | 20 | -0.1394 ± 0.0392 | -1.20 | 20/20 |
| oracle − pbo_v2_beta1 | 20 | -0.0450 ± 0.0080 | -0.39 | 19/20 |
| oracle − sim_design_composite_v2_beta1 | 20 | -0.0741 ± 0.0271 | -0.64 | 20/20 |
| oracle − sim_design_composite_v2_beta1_exacth | 20 | -0.0308 ± 0.0076 | -0.27 | 20/20 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 20 | -0.0148 ± 0.0357 | -0.13 | 7/20 |
| ours_v2_beta1 − pbo_eubo | 20 | -0.0989 ± 0.0377 | -0.85 | 15/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | -0.0044 ± 0.0128 | -0.04 | 11/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0336 ± 0.0269 | -0.29 | 11/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | +0.0097 ± 0.0121 | +0.08 | 8/20 |
| ours_v2_beta1_exacth − pbo_eubo | 20 | -0.0841 ± 0.0532 | -0.73 | 15/20 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 20 | +0.0104 ± 0.0320 | +0.09 | 12/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 20 | -0.0188 ± 0.0442 | -0.16 | 14/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 20 | +0.0245 ± 0.0335 | +0.21 | 8/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | +0.0945 ± 0.0398 | +0.81 | 9/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | +0.0653 ± 0.0515 | +0.56 | 8/20 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 20 | +0.1087 ± 0.0404 | +0.94 | 5/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0291 ± 0.0293 | -0.25 | 11/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | +0.0142 ± 0.0121 | +0.12 | 8/20 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | +0.0433 ± 0.0294 | +0.37 | 7/20 |

**RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.06797**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.6712 ± 0.0304 | 9.87 | 0.6400 |
| oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0004 ± 0.0001 | 0.01 | 0.0004 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0160 ± 0.0038 | 0.23 | 0.0109 |
| ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0137 ± 0.0028 | 0.20 | 0.0102 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0584 ± 0.0120 | 0.86 | 0.0498 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0150 ± 0.0058 | 0.22 | 0.0075 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0147 ± 0.0026 | 0.22 | 0.0153 |
| sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0105 ± 0.0026 | 0.15 | 0.0086 |

**RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − oracle | 20 | +0.6708 ± 0.0304 | +9.87 | 0/20 |
| bope − ours_v2_beta1 | 20 | +0.6552 ± 0.0310 | +9.64 | 0/20 |
| bope − ours_v2_beta1_exacth | 20 | +0.6574 ± 0.0306 | +9.67 | 0/20 |
| bope − pbo_eubo | 20 | +0.6128 ± 0.0327 | +9.02 | 0/20 |
| bope − pbo_v2_beta1 | 20 | +0.6561 ± 0.0312 | +9.65 | 0/20 |
| bope − sim_design_composite_v2_beta1 | 20 | +0.6565 ± 0.0306 | +9.66 | 0/20 |
| bope − sim_design_composite_v2_beta1_exacth | 20 | +0.6607 ± 0.0298 | +9.72 | 0/20 |
| oracle − ours_v2_beta1 | 20 | -0.0156 ± 0.0037 | -0.23 | 19/20 |
| oracle − ours_v2_beta1_exacth | 20 | -0.0133 ± 0.0028 | -0.20 | 20/20 |
| oracle − pbo_eubo | 20 | -0.0580 ± 0.0120 | -0.85 | 20/20 |
| oracle − pbo_v2_beta1 | 20 | -0.0146 ± 0.0057 | -0.22 | 20/20 |
| oracle − sim_design_composite_v2_beta1 | 20 | -0.0143 ± 0.0026 | -0.21 | 20/20 |
| oracle − sim_design_composite_v2_beta1_exacth | 20 | -0.0101 ± 0.0026 | -0.15 | 19/20 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 20 | +0.0022 ± 0.0042 | +0.03 | 9/20 |
| ours_v2_beta1 − pbo_eubo | 20 | -0.0424 ± 0.0134 | -0.62 | 16/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | +0.0010 ± 0.0063 | +0.01 | 11/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0013 ± 0.0043 | +0.02 | 9/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | +0.0055 ± 0.0044 | +0.08 | 10/20 |
| ours_v2_beta1_exacth − pbo_eubo | 20 | -0.0446 ± 0.0124 | -0.66 | 15/20 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 20 | -0.0013 ± 0.0055 | -0.02 | 10/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 20 | -0.0009 ± 0.0037 | -0.01 | 11/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 20 | +0.0033 ± 0.0037 | +0.05 | 8/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | +0.0434 ± 0.0133 | +0.64 | 2/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | +0.0437 ± 0.0114 | +0.64 | 5/20 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 20 | +0.0479 ± 0.0108 | +0.71 | 4/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0003 ± 0.0055 | +0.00 | 12/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | +0.0046 ± 0.0064 | +0.07 | 11/20 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | +0.0042 ± 0.0030 | +0.06 | 7/20 |

**RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.02462**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.2240 ± 0.0088 | 9.10 | 0.2179 |
| oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0042 ± 0.0003 | 0.17 | 0.0039 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0158 ± 0.0020 | 0.64 | 0.0136 |
| ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0143 ± 0.0019 | 0.58 | 0.0113 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0409 ± 0.0068 | 1.66 | 0.0333 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0172 ± 0.0024 | 0.70 | 0.0145 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0129 ± 0.0022 | 0.53 | 0.0099 |
| sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0134 ± 0.0018 | 0.55 | 0.0137 |

**RE42/chebyshev/held_back/lam=2.73/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − oracle | 20 | +0.2197 ± 0.0086 | +8.93 | 0/20 |
| bope − ours_v2_beta1 | 20 | +0.2081 ± 0.0084 | +8.45 | 0/20 |
| bope − ours_v2_beta1_exacth | 20 | +0.2097 ± 0.0091 | +8.52 | 0/20 |
| bope − pbo_eubo | 20 | +0.1830 ± 0.0111 | +7.43 | 0/20 |
| bope − pbo_v2_beta1 | 20 | +0.2067 ± 0.0083 | +8.40 | 0/20 |
| bope − sim_design_composite_v2_beta1 | 20 | +0.2110 ± 0.0093 | +8.57 | 0/20 |
| bope − sim_design_composite_v2_beta1_exacth | 20 | +0.2105 ± 0.0088 | +8.55 | 0/20 |
| oracle − ours_v2_beta1 | 20 | -0.0116 ± 0.0020 | -0.47 | 20/20 |
| oracle − ours_v2_beta1_exacth | 20 | -0.0100 ± 0.0020 | -0.41 | 19/20 |
| oracle − pbo_eubo | 20 | -0.0367 ± 0.0068 | -1.49 | 20/20 |
| oracle − pbo_v2_beta1 | 20 | -0.0130 ± 0.0024 | -0.53 | 19/20 |
| oracle − sim_design_composite_v2_beta1 | 20 | -0.0087 ± 0.0021 | -0.35 | 18/20 |
| oracle − sim_design_composite_v2_beta1_exacth | 20 | -0.0092 ± 0.0019 | -0.37 | 18/20 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 20 | +0.0016 ± 0.0029 | +0.06 | 9/20 |
| ours_v2_beta1 − pbo_eubo | 20 | -0.0251 ± 0.0069 | -1.02 | 15/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | -0.0014 ± 0.0022 | -0.06 | 11/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0029 ± 0.0027 | +0.12 | 7/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | +0.0024 ± 0.0028 | +0.10 | 9/20 |
| ours_v2_beta1_exacth − pbo_eubo | 20 | -0.0267 ± 0.0073 | -1.08 | 17/20 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 20 | -0.0030 ± 0.0035 | -0.12 | 14/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 20 | +0.0013 ± 0.0028 | +0.05 | 10/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 20 | +0.0008 ± 0.0025 | +0.03 | 9/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | +0.0237 ± 0.0071 | +0.96 | 4/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | +0.0280 ± 0.0076 | +1.14 | 5/20 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 20 | +0.0275 ± 0.0075 | +1.12 | 3/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0043 ± 0.0036 | +0.17 | 7/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | +0.0038 ± 0.0029 | +0.15 | 8/20 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | -0.0005 ± 0.0032 | -0.02 | 11/20 |

**RE42/priority/held_back/lam=1.82/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.19072**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 1.7799 ± 0.1237 | 9.33 | 1.9141 |
| oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0489 ± 0.0047 | 0.26 | 0.0481 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.1685 ± 0.0209 | 0.88 | 0.1406 |
| ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.1593 ± 0.0191 | 0.84 | 0.1417 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.2834 ± 0.0367 | 1.49 | 0.3232 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.1604 ± 0.0226 | 0.84 | 0.1257 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.1863 ± 0.0205 | 0.98 | 0.1633 |
| sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.1647 ± 0.0254 | 0.86 | 0.1603 |

**RE42/priority/held_back/lam=1.82/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − oracle | 20 | +1.7311 ± 0.1224 | +9.08 | 0/20 |
| bope − ours_v2_beta1 | 20 | +1.6114 ± 0.1368 | +8.45 | 0/20 |
| bope − ours_v2_beta1_exacth | 20 | +1.6206 ± 0.1303 | +8.50 | 0/20 |
| bope − pbo_eubo | 20 | +1.4966 ± 0.1206 | +7.85 | 0/20 |
| bope − pbo_v2_beta1 | 20 | +1.6196 ± 0.1329 | +8.49 | 0/20 |
| bope − sim_design_composite_v2_beta1 | 20 | +1.5936 ± 0.1309 | +8.36 | 0/20 |
| bope − sim_design_composite_v2_beta1_exacth | 20 | +1.6152 ± 0.1325 | +8.47 | 0/20 |
| oracle − ours_v2_beta1 | 20 | -0.1197 ± 0.0211 | -0.63 | 20/20 |
| oracle − ours_v2_beta1_exacth | 20 | -0.1104 ± 0.0182 | -0.58 | 20/20 |
| oracle − pbo_eubo | 20 | -0.2345 ± 0.0374 | -1.23 | 18/20 |
| oracle − pbo_v2_beta1 | 20 | -0.1115 ± 0.0248 | -0.58 | 18/20 |
| oracle − sim_design_composite_v2_beta1 | 20 | -0.1374 ± 0.0205 | -0.72 | 19/20 |
| oracle − sim_design_composite_v2_beta1_exacth | 20 | -0.1159 ± 0.0257 | -0.61 | 19/20 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 20 | +0.0092 ± 0.0257 | +0.05 | 8/20 |
| ours_v2_beta1 − pbo_eubo | 20 | -0.1148 ± 0.0410 | -0.60 | 14/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | +0.0082 ± 0.0286 | +0.04 | 11/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0178 ± 0.0280 | -0.09 | 11/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | +0.0038 ± 0.0320 | +0.02 | 11/20 |
| ours_v2_beta1_exacth − pbo_eubo | 20 | -0.1241 ± 0.0464 | -0.65 | 13/20 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 20 | -0.0010 ± 0.0345 | -0.01 | 7/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 20 | -0.0270 ± 0.0293 | -0.14 | 12/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 20 | -0.0054 ± 0.0300 | -0.03 | 9/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | +0.1230 ± 0.0444 | +0.65 | 9/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | +0.0971 ± 0.0452 | +0.51 | 7/20 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 20 | +0.1186 ± 0.0461 | +0.62 | 7/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0259 ± 0.0238 | -0.14 | 13/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | -0.0044 ± 0.0377 | -0.02 | 11/20 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | +0.0216 ± 0.0287 | +0.11 | 9/20 |

**RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.11597**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 2.4185 ± 0.2477 | 20.85 | 2.3509 |
| oracle | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.0277 ± 0.0054 | 0.24 | 0.0228 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.1171 ± 0.0229 | 1.01 | 0.0858 |
| ours_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.1188 ± 0.0178 | 1.02 | 0.1160 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.2769 ± 0.0494 | 2.39 | 0.2208 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.1193 ± 0.0187 | 1.03 | 0.0927 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.1341 ± 0.0308 | 1.16 | 0.0760 |
| sim_design_composite_v2_beta1_exacth | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – | – | 0.1326 ± 0.0241 | 1.14 | 0.1289 |

**RE42/target_then_min/held_back/lam=0.981/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − oracle | 20 | +2.3907 ± 0.2467 | +20.61 | 0/20 |
| bope − ours_v2_beta1 | 20 | +2.3013 ± 0.2454 | +19.84 | 0/20 |
| bope − ours_v2_beta1_exacth | 20 | +2.2997 ± 0.2429 | +19.83 | 0/20 |
| bope − pbo_eubo | 20 | +2.1416 ± 0.2455 | +18.47 | 0/20 |
| bope − pbo_v2_beta1 | 20 | +2.2992 ± 0.2409 | +19.83 | 0/20 |
| bope − sim_design_composite_v2_beta1 | 20 | +2.2844 ± 0.2606 | +19.70 | 0/20 |
| bope − sim_design_composite_v2_beta1_exacth | 20 | +2.2859 ± 0.2427 | +19.71 | 0/20 |
| oracle − ours_v2_beta1 | 20 | -0.0894 ± 0.0227 | -0.77 | 18/20 |
| oracle − ours_v2_beta1_exacth | 20 | -0.0911 ± 0.0184 | -0.79 | 19/20 |
| oracle − pbo_eubo | 20 | -0.2492 ± 0.0482 | -2.15 | 20/20 |
| oracle − pbo_v2_beta1 | 20 | -0.0915 ± 0.0188 | -0.79 | 18/20 |
| oracle − sim_design_composite_v2_beta1 | 20 | -0.1064 ± 0.0321 | -0.92 | 15/20 |
| oracle − sim_design_composite_v2_beta1_exacth | 20 | -0.1049 ± 0.0251 | -0.90 | 17/20 |
| ours_v2_beta1 − ours_v2_beta1_exacth | 20 | -0.0017 ± 0.0286 | -0.01 | 12/20 |
| ours_v2_beta1 − pbo_eubo | 20 | -0.1598 ± 0.0472 | -1.38 | 17/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | -0.0021 ± 0.0316 | -0.02 | 9/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0170 ± 0.0448 | -0.15 | 10/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | -0.0155 ± 0.0387 | -0.13 | 10/20 |
| ours_v2_beta1_exacth − pbo_eubo | 20 | -0.1581 ± 0.0513 | -1.36 | 15/20 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 20 | -0.0005 ± 0.0250 | -0.00 | 12/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1 | 20 | -0.0153 ± 0.0367 | -0.13 | 10/20 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 20 | -0.0138 ± 0.0266 | -0.12 | 9/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | +0.1577 ± 0.0555 | +1.36 | 7/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | +0.1428 ± 0.0630 | +1.23 | 5/20 |
| pbo_eubo − sim_design_composite_v2_beta1_exacth | 20 | +0.1443 ± 0.0522 | +1.24 | 4/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0148 ± 0.0334 | -0.13 | 9/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | -0.0133 ± 0.0283 | -0.12 | 10/20 |
| sim_design_composite_v2_beta1 − sim_design_composite_v2_beta1_exacth | 20 | +0.0015 ± 0.0429 | +0.01 | 10/20 |

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
