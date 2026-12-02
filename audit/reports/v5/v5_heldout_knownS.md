# Audit report — /pscratch/sd/i/istewart/prefbo_runs/v5_heldout_knownS

Generated 2026-11-30 19:01 by `audit/audit.py` (audit seed 20261130). Logs: 2990 runs, 23 task(s). Code dir: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v5_R3` (snapshot 651fdb824130). Wall time 585 s.

## Verdict: **FAIL + CANNOT AUDIT**

| check | status | FAIL | CANNOT AUDIT | WARN | not checkable |
| --- | --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | FAIL | 138 | 0 | 55 | 18 |
| B. Simulated human (calibration, orientation, dependence, query quality) | WARN | 0 | 0 | 70 | 0 |
| C. Information access and budgets | FAIL | 1402 | 12 | 23 | 1 |
| D. Completeness, balance, mixtures | WARN | 0 | 0 | 1 | 1 |
| E. Model health | FAIL | 2 | 0 | 50 | 3 |
| F. Determinism (reruns) | PASS | 0 | 0 | 0 | 0 |
| G. Statistics (independent recomputation) | PASS | 0 | 0 | 0 | 1 |
| H. Metamorphic tests on the code | NA | 0 | 0 | 0 | 1 |

## CANNOT AUDIT (harness limitation — these parts are neither PASS nor FAIL)

- **C** CANNOT AUDIT: unknown method.act3=['"staged"'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **C** CANNOT AUDIT: unknown method.chal_raw=['256'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **C** CANNOT AUDIT: unknown method.cont=['true'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **C** CANNOT AUDIT: unknown method.ka_known_S=['false', 'true'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **C** CANNOT AUDIT: unknown method.ka_saas=['false', 'true'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **C** CANNOT AUDIT: unknown method.max_frac_O=['0.5'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **C** CANNOT AUDIT: unknown method.n_O_fixed=['null'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **C** CANNOT AUDIT: unknown method.n_chal=['16'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **C** CANNOT AUDIT: unknown method.opt_maxiter=['100'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **C** CANNOT AUDIT: unknown method.opt_restarts=['8'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **C** CANNOT AUDIT: unknown method.sim3=['"paced"'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **C** CANNOT AUDIT: unknown method.tau_O=['1.0'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted

## All FAIL findings

- **A** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: logged optimum is beaten: u_opt(log) = -0.0945364342 < -0.0909322292 found by design in RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_knownS__b100__s1.json (+ polish) (gap 0.0036 = 0.132 s); every regret of this task is too small by that amount
- **A** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: a design logged by ours_v2_beta1 seed 3 has U = -0.0919524031 above the cached optimum -0.0945364342
- **A** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: a design logged by ours_v2_beta1 seed 8 has U = -0.0927387384 above the cached optimum -0.0945364342
- **A** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: a design logged by ours_v3 seed 5 has U = -0.0933467973 above the cached optimum -0.0945364342
- **A** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: a design logged by ours_v3_knownS seed 0 has U = -0.0938910271 above the cached optimum -0.0945364342
- **A** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: a design logged by ours_v3_knownS seed 1 has U = -0.0942062033 above the cached optimum -0.0945364342
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_knownS__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_knownS__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_knownS__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_knownS__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_knownS__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_knownS__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_knownS__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_knownS__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_knownS__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_knownS__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_sparse__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_sparse__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_sparse__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_sparse__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_sparse__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_sparse__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_sparse__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_sparse__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_sparse__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_sparse__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **A** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: 1 run(s) with regret below −0.0001 s — RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s3.json (-0.00258)
- **A** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: reference levels written in the logs (`refs`: BOPE floor 0.28218, best corner 0.10581) DIFFER from the audit's (0.29125, 0.10642)
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s0.json: 67 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s1.json: 67 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s2.json: 67 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s3.json: 67 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s4.json: 67 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s5.json: 67 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s6.json: 67 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s7.json: 67 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s8.json: 67 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s9.json: 67 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__ours_v3__b100__s8.json: 90 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__ours_v3_knownS__b100__s0.json: 91 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__ours_v3_knownS__b100__s1.json: 88 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__ours_v3_knownS__b100__s2.json: 90 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__ours_v3_knownS__b100__s3.json: 85 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__ours_v3_knownS__b100__s4.json: 91 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__ours_v3_knownS__b100__s5.json: 89 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__ours_v3_knownS__b100__s6.json: 82 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__ours_v3_knownS__b100__s7.json: 91 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__ours_v3_knownS__b100__s8.json: 86 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__ours_v3_sparse__b100__s0.json: 89 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__ours_v3_sparse__b100__s1.json: 91 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__ours_v3_sparse__b100__s2.json: 86 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__ours_v3_sparse__b100__s3.json: 90 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__ours_v3_sparse__b100__s4.json: 91 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__ours_v3_sparse__b100__s6.json: 90 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__ours_v3_sparse__b100__s8.json: 90 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__ours_v3_sparse__b100__s9.json: 91 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__sim_design_composite_v3__b100__s2.json: 91 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__sim_design_composite_v3__b100__s7.json: 91 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__sim_design_composite_v3_knownS__b100__s1.json: 89 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__sim_design_composite_v3_knownS__b100__s2.json: 86 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__sim_design_composite_v3_knownS__b100__s3.json: 86 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__sim_design_composite_v3_knownS__b100__s4.json: 88 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__sim_design_composite_v3_knownS__b100__s5.json: 81 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__sim_design_composite_v3_knownS__b100__s6.json: 87 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__sim_design_composite_v3_knownS__b100__s7.json: 81 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__sim_design_composite_v3_knownS__b100__s8.json: 85 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__sim_design_composite_v3_knownS__b100__s9.json: 90 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__sim_design_composite_v3_sparse__b100__s1.json: 90 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__sim_design_composite_v3_sparse__b100__s5.json: 91 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.504_L20_6d3300__sim_design_composite_v3_sparse__b100__s8.json: 91 simulations, protocol says 92
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s0.json: 47 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s1.json: 47 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s2.json: 47 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s3.json: 47 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s4.json: 47 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s5.json: 47 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s6.json: 47 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s7.json: 47 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s8.json: 47 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s9.json: 47 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3__b100__s0.json: 71 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3__b100__s3.json: 71 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3__b100__s4.json: 68 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3__b100__s6.json: 67 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3__b100__s8.json: 70 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3_knownS__b100__s0.json: 67 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3_knownS__b100__s1.json: 63 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3_knownS__b100__s2.json: 69 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3_knownS__b100__s3.json: 66 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3_knownS__b100__s4.json: 64 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3_knownS__b100__s5.json: 63 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3_knownS__b100__s6.json: 70 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3_knownS__b100__s7.json: 67 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3_knownS__b100__s8.json: 60 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3_knownS__b100__s9.json: 70 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3_sparse__b100__s0.json: 49 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3_sparse__b100__s2.json: 70 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3_sparse__b100__s3.json: 60 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3_sparse__b100__s4.json: 71 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3_sparse__b100__s5.json: 71 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3_sparse__b100__s7.json: 64 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3_sparse__b100__s8.json: 67 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3_sparse__b100__s9.json: 69 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3__b100__s0.json: 70 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3__b100__s2.json: 71 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3__b100__s3.json: 71 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3__b100__s5.json: 71 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3__b100__s6.json: 69 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3__b100__s7.json: 71 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3__b100__s8.json: 66 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3_knownS__b100__s0.json: 64 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3_knownS__b100__s1.json: 67 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3_knownS__b100__s2.json: 69 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3_knownS__b100__s3.json: 65 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3_knownS__b100__s4.json: 65 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3_knownS__b100__s5.json: 71 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3_knownS__b100__s6.json: 70 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3_knownS__b100__s7.json: 68 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3_knownS__b100__s8.json: 64 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3_knownS__b100__s9.json: 71 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3_sparse__b100__s0.json: 69 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3_sparse__b100__s1.json: 68 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3_sparse__b100__s2.json: 67 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3_sparse__b100__s3.json: 68 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3_sparse__b100__s4.json: 67 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3_sparse__b100__s5.json: 70 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3_sparse__b100__s6.json: 69 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3_sparse__b100__s7.json: 62 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3_sparse__b100__s9.json: 67 simulations, protocol says 72
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s0.json: 35 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s1.json: 35 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s2.json: 35 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s3.json: 35 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s4.json: 35 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s5.json: 35 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s6.json: 35 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s7.json: 35 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s8.json: 35 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s9.json: 35 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3__b100__s0.json: 57 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3__b100__s1.json: 58 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3__b100__s2.json: 47 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3__b100__s3.json: 51 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3__b100__s4.json: 52 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3__b100__s5.json: 55 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3__b100__s6.json: 53 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3__b100__s7.json: 54 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3__b100__s8.json: 51 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3__b100__s9.json: 58 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_knownS__b100__s0.json: 56 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_knownS__b100__s1.json: 54 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_knownS__b100__s2.json: 55 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_knownS__b100__s3.json: 56 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_knownS__b100__s4.json: 49 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_knownS__b100__s5.json: 54 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_knownS__b100__s6.json: 57 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_knownS__b100__s7.json: 56 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_knownS__b100__s8.json: 53 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_knownS__b100__s9.json: 50 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_sparse__b100__s0.json: 58 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_sparse__b100__s1.json: 58 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_sparse__b100__s2.json: 56 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_sparse__b100__s3.json: 57 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_sparse__b100__s4.json: 51 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_sparse__b100__s5.json: 55 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_sparse__b100__s6.json: 56 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_sparse__b100__s7.json: 54 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_sparse__b100__s8.json: 52 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_sparse__b100__s9.json: 57 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3__b100__s0.json: 47 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3__b100__s1.json: 50 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3__b100__s2.json: 49 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3__b100__s3.json: 49 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3__b100__s4.json: 51 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3__b100__s5.json: 55 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3__b100__s6.json: 54 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3__b100__s7.json: 51 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3__b100__s8.json: 49 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3__b100__s9.json: 54 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_knownS__b100__s0.json: 49 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_knownS__b100__s1.json: 51 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_knownS__b100__s2.json: 53 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_knownS__b100__s3.json: 43 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_knownS__b100__s4.json: 46 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_knownS__b100__s5.json: 46 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_knownS__b100__s6.json: 51 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_knownS__b100__s7.json: 48 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_knownS__b100__s8.json: 48 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_knownS__b100__s9.json: 51 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_sparse__b100__s0.json: 54 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_sparse__b100__s1.json: 46 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_sparse__b100__s2.json: 52 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_sparse__b100__s3.json: 47 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_sparse__b100__s4.json: 49 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_sparse__b100__s5.json: 56 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_sparse__b100__s6.json: 39 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_sparse__b100__s7.json: 55 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_sparse__b100__s8.json: 47 simulations, protocol says 60
- **C** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_sparse__b100__s9.json: 50 simulations, protocol says 60
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s0.json: 127 simulations, protocol says 152
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s1.json: 127 simulations, protocol says 152
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s2.json: 127 simulations, protocol says 152
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s3.json: 127 simulations, protocol says 152
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s4.json: 127 simulations, protocol says 152
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s5.json: 127 simulations, protocol says 152
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s6.json: 127 simulations, protocol says 152
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s7.json: 127 simulations, protocol says 152
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s8.json: 127 simulations, protocol says 152
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s9.json: 127 simulations, protocol says 152
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__ours_v3_knownS__b100__s0.json: 150 simulations, protocol says 152
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__ours_v3_knownS__b100__s1.json: 137 simulations, protocol says 152
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__ours_v3_knownS__b100__s2.json: 150 simulations, protocol says 152
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__ours_v3_knownS__b100__s3.json: 148 simulations, protocol says 152
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__ours_v3_knownS__b100__s4.json: 137 simulations, protocol says 152
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__ours_v3_knownS__b100__s5.json: 147 simulations, protocol says 152
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__ours_v3_knownS__b100__s6.json: 144 simulations, protocol says 152
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__ours_v3_knownS__b100__s7.json: 150 simulations, protocol says 152
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__ours_v3_knownS__b100__s8.json: 151 simulations, protocol says 152
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__ours_v3_knownS__b100__s9.json: 149 simulations, protocol says 152
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__ours_v3_sparse__b100__s1.json: 149 simulations, protocol says 152
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__ours_v3_sparse__b100__s2.json: 150 simulations, protocol says 152
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__ours_v3_sparse__b100__s3.json: 151 simulations, protocol says 152
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__ours_v3_sparse__b100__s4.json: 141 simulations, protocol says 152
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__ours_v3_sparse__b100__s7.json: 149 simulations, protocol says 152
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__ours_v3_sparse__b100__s8.json: 150 simulations, protocol says 152
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__ours_v3_sparse__b100__s9.json: 151 simulations, protocol says 152
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__sim_design_composite_v3_knownS__b100__s0.json: 150 simulations, protocol says 152
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__sim_design_composite_v3_knownS__b100__s1.json: 145 simulations, protocol says 152
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__sim_design_composite_v3_knownS__b100__s2.json: 148 simulations, protocol says 152
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__sim_design_composite_v3_knownS__b100__s3.json: 149 simulations, protocol says 152
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__sim_design_composite_v3_knownS__b100__s4.json: 150 simulations, protocol says 152
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__sim_design_composite_v3_knownS__b100__s5.json: 144 simulations, protocol says 152
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__sim_design_composite_v3_knownS__b100__s6.json: 151 simulations, protocol says 152
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__sim_design_composite_v3_knownS__b100__s7.json: 151 simulations, protocol says 152
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__sim_design_composite_v3_knownS__b100__s8.json: 149 simulations, protocol says 152
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__sim_design_composite_v3_knownS__b100__s9.json: 148 simulations, protocol says 152
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__sim_design_composite_v3_sparse__b100__s3.json: 150 simulations, protocol says 152
- **C** RE34_chebyshev_bump_lam2.72_L50_9e563e__sim_design_composite_v3_sparse__b100__s6.json: 151 simulations, protocol says 152
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s0.json: 67 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s1.json: 67 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s2.json: 67 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s3.json: 67 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s4.json: 67 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s5.json: 67 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s6.json: 67 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s7.json: 67 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s8.json: 67 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s9.json: 67 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__ours_v3_knownS__b100__s0.json: 86 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__ours_v3_knownS__b100__s1.json: 83 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__ours_v3_knownS__b100__s2.json: 86 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__ours_v3_knownS__b100__s3.json: 83 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__ours_v3_knownS__b100__s4.json: 84 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__ours_v3_knownS__b100__s5.json: 84 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__ours_v3_knownS__b100__s6.json: 88 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__ours_v3_knownS__b100__s7.json: 82 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__ours_v3_knownS__b100__s8.json: 79 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__ours_v3_knownS__b100__s9.json: 85 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__ours_v3_sparse__b100__s0.json: 87 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__ours_v3_sparse__b100__s1.json: 87 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__ours_v3_sparse__b100__s2.json: 89 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__ours_v3_sparse__b100__s4.json: 86 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__ours_v3_sparse__b100__s6.json: 89 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__ours_v3_sparse__b100__s7.json: 89 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__ours_v3_sparse__b100__s9.json: 87 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3__b100__s6.json: 91 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3_knownS__b100__s0.json: 83 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3_knownS__b100__s1.json: 84 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3_knownS__b100__s2.json: 86 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3_knownS__b100__s3.json: 86 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3_knownS__b100__s4.json: 85 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3_knownS__b100__s5.json: 77 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3_knownS__b100__s6.json: 83 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3_knownS__b100__s7.json: 86 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3_knownS__b100__s8.json: 77 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3_knownS__b100__s9.json: 83 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3_sparse__b100__s0.json: 85 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3_sparse__b100__s1.json: 89 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3_sparse__b100__s3.json: 90 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3_sparse__b100__s4.json: 91 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3_sparse__b100__s5.json: 91 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3_sparse__b100__s6.json: 88 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3_sparse__b100__s7.json: 91 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3_sparse__b100__s8.json: 90 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3_sparse__b100__s9.json: 88 simulations, protocol says 92
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s0.json: 47 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s1.json: 47 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s2.json: 47 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s3.json: 47 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s4.json: 47 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s5.json: 47 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s6.json: 47 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s7.json: 47 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s8.json: 47 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s9.json: 47 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3__b100__s0.json: 69 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3__b100__s2.json: 69 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3__b100__s3.json: 70 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3__b100__s4.json: 68 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3__b100__s5.json: 70 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3__b100__s6.json: 71 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3__b100__s8.json: 66 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3__b100__s9.json: 71 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_knownS__b100__s0.json: 66 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_knownS__b100__s1.json: 65 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_knownS__b100__s2.json: 58 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_knownS__b100__s3.json: 65 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_knownS__b100__s4.json: 67 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_knownS__b100__s5.json: 60 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_knownS__b100__s6.json: 59 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_knownS__b100__s7.json: 63 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_knownS__b100__s8.json: 66 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_knownS__b100__s9.json: 60 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_sparse__b100__s0.json: 68 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_sparse__b100__s1.json: 68 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_sparse__b100__s2.json: 70 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_sparse__b100__s3.json: 68 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_sparse__b100__s4.json: 65 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_sparse__b100__s5.json: 57 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_sparse__b100__s6.json: 70 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_sparse__b100__s7.json: 69 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_sparse__b100__s8.json: 56 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_sparse__b100__s9.json: 66 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3__b100__s0.json: 68 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3__b100__s1.json: 70 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3__b100__s2.json: 70 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3__b100__s3.json: 68 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3__b100__s4.json: 67 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3__b100__s5.json: 69 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3__b100__s6.json: 69 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3__b100__s7.json: 70 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3__b100__s8.json: 67 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3__b100__s9.json: 67 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_knownS__b100__s0.json: 70 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_knownS__b100__s1.json: 63 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_knownS__b100__s2.json: 65 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_knownS__b100__s3.json: 60 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_knownS__b100__s4.json: 64 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_knownS__b100__s5.json: 65 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_knownS__b100__s6.json: 67 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_knownS__b100__s7.json: 65 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_knownS__b100__s8.json: 64 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_knownS__b100__s9.json: 66 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_sparse__b100__s0.json: 66 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_sparse__b100__s1.json: 66 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_sparse__b100__s2.json: 68 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_sparse__b100__s3.json: 65 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_sparse__b100__s4.json: 70 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_sparse__b100__s5.json: 67 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_sparse__b100__s6.json: 62 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_sparse__b100__s7.json: 67 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_sparse__b100__s8.json: 64 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_sparse__b100__s9.json: 69 simulations, protocol says 72
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s0.json: 37 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s1.json: 37 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s2.json: 37 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s3.json: 37 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s4.json: 37 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s5.json: 37 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s6.json: 37 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s7.json: 37 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s8.json: 37 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s9.json: 37 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3__b100__s0.json: 58 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3__b100__s1.json: 55 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3__b100__s2.json: 59 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3__b100__s3.json: 54 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3__b100__s4.json: 57 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3__b100__s5.json: 61 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3__b100__s6.json: 57 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3__b100__s7.json: 56 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3__b100__s8.json: 56 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3__b100__s9.json: 55 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3_knownS__b100__s0.json: 56 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3_knownS__b100__s1.json: 52 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3_knownS__b100__s2.json: 58 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3_knownS__b100__s3.json: 58 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3_knownS__b100__s4.json: 56 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3_knownS__b100__s5.json: 55 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3_knownS__b100__s6.json: 56 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3_knownS__b100__s7.json: 59 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3_knownS__b100__s8.json: 53 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3_knownS__b100__s9.json: 52 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3_sparse__b100__s0.json: 50 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3_sparse__b100__s1.json: 54 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3_sparse__b100__s3.json: 57 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3_sparse__b100__s4.json: 60 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3_sparse__b100__s5.json: 51 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3_sparse__b100__s6.json: 54 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3_sparse__b100__s7.json: 56 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3_sparse__b100__s8.json: 53 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3_sparse__b100__s9.json: 57 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3__b100__s0.json: 54 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3__b100__s1.json: 37 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3__b100__s2.json: 46 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3__b100__s3.json: 56 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3__b100__s4.json: 54 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3__b100__s5.json: 52 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3__b100__s6.json: 55 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3__b100__s7.json: 40 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3__b100__s8.json: 53 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3__b100__s9.json: 58 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_knownS__b100__s0.json: 55 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_knownS__b100__s1.json: 52 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_knownS__b100__s2.json: 56 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_knownS__b100__s3.json: 49 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_knownS__b100__s4.json: 55 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_knownS__b100__s5.json: 56 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_knownS__b100__s6.json: 53 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_knownS__b100__s7.json: 57 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_knownS__b100__s8.json: 43 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_knownS__b100__s9.json: 55 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_sparse__b100__s0.json: 57 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_sparse__b100__s1.json: 51 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_sparse__b100__s2.json: 47 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_sparse__b100__s3.json: 54 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_sparse__b100__s4.json: 54 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_sparse__b100__s5.json: 51 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_sparse__b100__s6.json: 47 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_sparse__b100__s7.json: 56 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_sparse__b100__s8.json: 56 simulations, protocol says 62
- **C** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_sparse__b100__s9.json: 52 simulations, protocol says 62
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s0.json: 127 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s1.json: 127 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s2.json: 127 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s3.json: 127 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s4.json: 127 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s5.json: 127 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s6.json: 127 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s7.json: 127 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s8.json: 127 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s9.json: 127 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__ours_v3__b100__s1.json: 147 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__ours_v3__b100__s4.json: 151 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__ours_v3__b100__s5.json: 150 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__ours_v3__b100__s6.json: 151 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__ours_v3__b100__s9.json: 150 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__ours_v3_knownS__b100__s0.json: 150 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__ours_v3_knownS__b100__s1.json: 149 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__ours_v3_knownS__b100__s2.json: 147 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__ours_v3_knownS__b100__s4.json: 151 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__ours_v3_knownS__b100__s5.json: 150 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__ours_v3_knownS__b100__s6.json: 150 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__ours_v3_knownS__b100__s7.json: 146 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__ours_v3_knownS__b100__s8.json: 145 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__ours_v3_knownS__b100__s9.json: 150 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__ours_v3_sparse__b100__s0.json: 149 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__ours_v3_sparse__b100__s2.json: 151 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__ours_v3_sparse__b100__s3.json: 151 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__ours_v3_sparse__b100__s6.json: 151 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__ours_v3_sparse__b100__s8.json: 151 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__sim_design_composite_v3__b100__s1.json: 151 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__sim_design_composite_v3__b100__s2.json: 146 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__sim_design_composite_v3__b100__s3.json: 150 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__sim_design_composite_v3__b100__s9.json: 151 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__sim_design_composite_v3_knownS__b100__s0.json: 151 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__sim_design_composite_v3_knownS__b100__s2.json: 150 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__sim_design_composite_v3_knownS__b100__s5.json: 149 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__sim_design_composite_v3_knownS__b100__s6.json: 146 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__sim_design_composite_v3_knownS__b100__s7.json: 147 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__sim_design_composite_v3_knownS__b100__s9.json: 151 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__sim_design_composite_v3_sparse__b100__s1.json: 151 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__sim_design_composite_v3_sparse__b100__s2.json: 151 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__sim_design_composite_v3_sparse__b100__s4.json: 151 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.893_L50_ca87ff__sim_design_composite_v3_sparse__b100__s5.json: 151 simulations, protocol says 152
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s0.json: 67 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s1.json: 67 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s2.json: 67 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s3.json: 67 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s4.json: 67 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s5.json: 67 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s6.json: 67 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s7.json: 67 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s8.json: 67 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s9.json: 67 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__ours_v3__b100__s3.json: 91 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__ours_v3__b100__s5.json: 91 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__ours_v3_knownS__b100__s0.json: 85 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__ours_v3_knownS__b100__s1.json: 85 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__ours_v3_knownS__b100__s2.json: 88 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__ours_v3_knownS__b100__s3.json: 83 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__ours_v3_knownS__b100__s4.json: 87 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__ours_v3_knownS__b100__s5.json: 82 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__ours_v3_knownS__b100__s6.json: 80 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__ours_v3_knownS__b100__s7.json: 82 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__ours_v3_knownS__b100__s8.json: 83 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__ours_v3_knownS__b100__s9.json: 81 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__ours_v3_sparse__b100__s0.json: 90 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__ours_v3_sparse__b100__s1.json: 90 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__ours_v3_sparse__b100__s2.json: 90 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__ours_v3_sparse__b100__s3.json: 91 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__ours_v3_sparse__b100__s6.json: 91 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__ours_v3_sparse__b100__s7.json: 88 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__ours_v3_sparse__b100__s9.json: 89 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3__b100__s0.json: 90 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3__b100__s3.json: 91 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3__b100__s5.json: 91 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3__b100__s7.json: 88 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3__b100__s8.json: 91 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3_knownS__b100__s0.json: 84 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3_knownS__b100__s1.json: 89 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3_knownS__b100__s2.json: 82 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3_knownS__b100__s3.json: 91 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3_knownS__b100__s4.json: 76 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3_knownS__b100__s5.json: 86 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3_knownS__b100__s6.json: 84 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3_knownS__b100__s7.json: 83 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3_knownS__b100__s8.json: 85 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3_knownS__b100__s9.json: 88 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3_sparse__b100__s1.json: 83 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3_sparse__b100__s2.json: 86 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3_sparse__b100__s3.json: 91 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3_sparse__b100__s4.json: 86 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3_sparse__b100__s5.json: 78 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3_sparse__b100__s6.json: 91 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3_sparse__b100__s7.json: 89 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3_sparse__b100__s8.json: 90 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3_sparse__b100__s9.json: 84 simulations, protocol says 92
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s0.json: 47 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s1.json: 47 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s2.json: 47 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s3.json: 47 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s4.json: 47 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s5.json: 47 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s6.json: 47 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s7.json: 47 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s8.json: 47 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s9.json: 47 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3__b100__s1.json: 69 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3__b100__s2.json: 69 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3__b100__s3.json: 70 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3__b100__s4.json: 67 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3__b100__s5.json: 71 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3__b100__s6.json: 71 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3__b100__s7.json: 71 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3__b100__s8.json: 68 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3__b100__s9.json: 71 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3_knownS__b100__s0.json: 61 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3_knownS__b100__s1.json: 68 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3_knownS__b100__s2.json: 66 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3_knownS__b100__s3.json: 67 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3_knownS__b100__s4.json: 65 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3_knownS__b100__s5.json: 65 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3_knownS__b100__s6.json: 64 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3_knownS__b100__s7.json: 68 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3_knownS__b100__s8.json: 61 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3_knownS__b100__s9.json: 59 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3_sparse__b100__s1.json: 70 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3_sparse__b100__s2.json: 69 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3_sparse__b100__s3.json: 55 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3_sparse__b100__s4.json: 68 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3_sparse__b100__s5.json: 69 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3_sparse__b100__s6.json: 64 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3_sparse__b100__s7.json: 66 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3_sparse__b100__s8.json: 65 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3_sparse__b100__s9.json: 69 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3__b100__s0.json: 66 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3__b100__s1.json: 69 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3__b100__s2.json: 67 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3__b100__s3.json: 70 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3__b100__s4.json: 70 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3__b100__s5.json: 70 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3__b100__s6.json: 68 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3__b100__s7.json: 71 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3__b100__s8.json: 70 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3__b100__s9.json: 68 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_knownS__b100__s0.json: 64 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_knownS__b100__s1.json: 63 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_knownS__b100__s2.json: 62 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_knownS__b100__s3.json: 69 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_knownS__b100__s4.json: 48 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_knownS__b100__s5.json: 62 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_knownS__b100__s6.json: 66 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_knownS__b100__s7.json: 65 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_knownS__b100__s8.json: 64 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_knownS__b100__s9.json: 59 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_sparse__b100__s0.json: 59 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_sparse__b100__s1.json: 68 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_sparse__b100__s2.json: 67 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_sparse__b100__s3.json: 60 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_sparse__b100__s4.json: 71 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_sparse__b100__s5.json: 61 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_sparse__b100__s6.json: 63 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_sparse__b100__s7.json: 65 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_sparse__b100__s8.json: 67 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_sparse__b100__s9.json: 71 simulations, protocol says 72
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s0.json: 41 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s1.json: 41 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s2.json: 41 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s3.json: 41 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s4.json: 41 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s5.json: 41 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s6.json: 41 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s7.json: 41 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s8.json: 41 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s9.json: 41 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3__b100__s0.json: 61 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3__b100__s1.json: 62 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3__b100__s2.json: 61 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3__b100__s3.json: 61 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3__b100__s5.json: 60 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3__b100__s6.json: 59 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3__b100__s7.json: 65 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3__b100__s8.json: 63 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3__b100__s9.json: 61 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s0.json: 61 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s1.json: 63 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s2.json: 58 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s3.json: 52 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s4.json: 49 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s5.json: 60 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s6.json: 60 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s7.json: 58 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s8.json: 60 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s9.json: 58 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s0.json: 44 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s1.json: 61 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s2.json: 55 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s3.json: 56 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s4.json: 65 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s5.json: 56 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s6.json: 56 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s7.json: 54 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s8.json: 61 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s9.json: 52 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s0.json: 62 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s1.json: 60 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s2.json: 55 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s3.json: 61 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s4.json: 62 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s5.json: 57 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s6.json: 49 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s7.json: 60 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s8.json: 58 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s9.json: 59 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s0.json: 49 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s1.json: 50 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s2.json: 57 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s3.json: 62 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s4.json: 60 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s5.json: 53 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s6.json: 61 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s7.json: 63 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s8.json: 59 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s9.json: 61 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s0.json: 55 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s1.json: 55 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s2.json: 55 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s3.json: 56 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s4.json: 47 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s5.json: 63 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s6.json: 54 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s7.json: 54 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s8.json: 55 simulations, protocol says 66
- **C** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s9.json: 59 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s0.json: 127 simulations, protocol says 152
- **C** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s1.json: 127 simulations, protocol says 152
- **C** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s2.json: 127 simulations, protocol says 152
- **C** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s3.json: 127 simulations, protocol says 152
- **C** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s4.json: 127 simulations, protocol says 152
- **C** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s5.json: 127 simulations, protocol says 152
- **C** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s6.json: 127 simulations, protocol says 152
- **C** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s7.json: 127 simulations, protocol says 152
- **C** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s8.json: 127 simulations, protocol says 152
- **C** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s9.json: 127 simulations, protocol says 152
- **C** RE41_chebyshev_bump_lam4.15_L50_87df07__ours_v3_knownS__b100__s4.json: 150 simulations, protocol says 152
- **C** RE41_chebyshev_bump_lam4.15_L50_87df07__ours_v3_sparse__b100__s1.json: 149 simulations, protocol says 152
- **C** RE41_chebyshev_bump_lam4.15_L50_87df07__ours_v3_sparse__b100__s4.json: 151 simulations, protocol says 152
- **C** RE41_chebyshev_bump_lam4.15_L50_87df07__ours_v3_sparse__b100__s5.json: 150 simulations, protocol says 152
- **C** RE41_chebyshev_bump_lam4.15_L50_87df07__ours_v3_sparse__b100__s7.json: 151 simulations, protocol says 152
- **C** RE41_chebyshev_bump_lam4.15_L50_87df07__ours_v3_sparse__b100__s9.json: 151 simulations, protocol says 152
- **C** RE41_chebyshev_bump_lam4.15_L50_87df07__sim_design_composite_v3__b100__s2.json: 151 simulations, protocol says 152
- **C** RE41_chebyshev_bump_lam4.15_L50_87df07__sim_design_composite_v3_knownS__b100__s0.json: 149 simulations, protocol says 152
- **C** RE41_chebyshev_bump_lam4.15_L50_87df07__sim_design_composite_v3_knownS__b100__s3.json: 149 simulations, protocol says 152
- **C** RE41_chebyshev_bump_lam4.15_L50_87df07__sim_design_composite_v3_knownS__b100__s8.json: 151 simulations, protocol says 152
- **C** RE41_chebyshev_bump_lam4.15_L50_87df07__sim_design_composite_v3_knownS__b100__s9.json: 150 simulations, protocol says 152
- **C** RE41_chebyshev_bump_lam4.15_L50_87df07__sim_design_composite_v3_sparse__b100__s0.json: 151 simulations, protocol says 152
- **C** RE41_chebyshev_bump_lam4.15_L50_87df07__sim_design_composite_v3_sparse__b100__s4.json: 149 simulations, protocol says 152
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s0.json: 67 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s1.json: 67 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s2.json: 67 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s3.json: 67 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s4.json: 67 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s5.json: 67 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s6.json: 67 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s7.json: 67 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s8.json: 67 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s9.json: 67 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__ours_v3_knownS__b100__s0.json: 85 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__ours_v3_knownS__b100__s1.json: 88 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__ours_v3_knownS__b100__s2.json: 88 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__ours_v3_knownS__b100__s3.json: 87 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__ours_v3_knownS__b100__s4.json: 89 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__ours_v3_knownS__b100__s5.json: 89 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__ours_v3_knownS__b100__s6.json: 81 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__ours_v3_knownS__b100__s7.json: 86 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__ours_v3_knownS__b100__s8.json: 89 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__ours_v3_knownS__b100__s9.json: 86 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__ours_v3_sparse__b100__s1.json: 90 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__ours_v3_sparse__b100__s4.json: 91 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__ours_v3_sparse__b100__s6.json: 91 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__ours_v3_sparse__b100__s7.json: 89 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v3__b100__s2.json: 91 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v3__b100__s5.json: 91 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v3__b100__s9.json: 91 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v3_knownS__b100__s0.json: 90 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v3_knownS__b100__s1.json: 89 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v3_knownS__b100__s2.json: 90 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v3_knownS__b100__s3.json: 89 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v3_knownS__b100__s4.json: 83 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v3_knownS__b100__s5.json: 85 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v3_knownS__b100__s6.json: 88 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v3_knownS__b100__s7.json: 80 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v3_knownS__b100__s8.json: 87 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v3_knownS__b100__s9.json: 86 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v3_sparse__b100__s2.json: 89 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v3_sparse__b100__s4.json: 91 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v3_sparse__b100__s5.json: 87 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v3_sparse__b100__s6.json: 90 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v3_sparse__b100__s7.json: 90 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v3_sparse__b100__s8.json: 91 simulations, protocol says 92
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s0.json: 47 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s1.json: 47 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s2.json: 47 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s3.json: 47 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s4.json: 47 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s5.json: 47 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s6.json: 47 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s7.json: 47 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s8.json: 47 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s9.json: 47 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3__b100__s1.json: 69 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3__b100__s3.json: 70 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3__b100__s5.json: 68 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3__b100__s7.json: 68 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3__b100__s8.json: 69 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3__b100__s9.json: 70 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3_knownS__b100__s0.json: 68 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3_knownS__b100__s1.json: 68 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3_knownS__b100__s2.json: 69 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3_knownS__b100__s3.json: 64 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3_knownS__b100__s4.json: 67 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3_knownS__b100__s5.json: 67 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3_knownS__b100__s6.json: 65 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3_knownS__b100__s7.json: 64 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3_knownS__b100__s8.json: 67 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3_knownS__b100__s9.json: 68 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3_sparse__b100__s1.json: 69 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3_sparse__b100__s4.json: 71 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3_sparse__b100__s6.json: 68 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3_sparse__b100__s7.json: 69 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3_sparse__b100__s8.json: 68 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3__b100__s0.json: 71 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3__b100__s1.json: 68 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3__b100__s2.json: 63 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3__b100__s4.json: 66 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3__b100__s5.json: 60 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3__b100__s6.json: 68 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3__b100__s7.json: 66 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3__b100__s8.json: 70 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3__b100__s9.json: 71 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3_knownS__b100__s0.json: 65 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3_knownS__b100__s1.json: 65 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3_knownS__b100__s2.json: 66 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3_knownS__b100__s3.json: 67 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3_knownS__b100__s4.json: 68 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3_knownS__b100__s5.json: 65 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3_knownS__b100__s6.json: 69 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3_knownS__b100__s7.json: 68 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3_knownS__b100__s8.json: 69 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3_knownS__b100__s9.json: 67 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3_sparse__b100__s1.json: 68 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3_sparse__b100__s2.json: 68 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3_sparse__b100__s3.json: 64 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3_sparse__b100__s4.json: 68 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3_sparse__b100__s5.json: 70 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3_sparse__b100__s6.json: 64 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3_sparse__b100__s7.json: 68 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3_sparse__b100__s8.json: 69 simulations, protocol says 72
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s0.json: 41 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s1.json: 41 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s2.json: 41 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s3.json: 41 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s4.json: 41 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s5.json: 41 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s6.json: 41 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s7.json: 41 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s8.json: 41 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s9.json: 41 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3__b100__s0.json: 60 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3__b100__s1.json: 65 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3__b100__s2.json: 65 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3__b100__s3.json: 63 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3__b100__s4.json: 62 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3__b100__s5.json: 61 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3__b100__s6.json: 64 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3__b100__s7.json: 62 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3__b100__s8.json: 65 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3__b100__s9.json: 62 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_knownS__b100__s0.json: 58 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_knownS__b100__s1.json: 58 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_knownS__b100__s2.json: 58 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_knownS__b100__s3.json: 60 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_knownS__b100__s4.json: 54 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_knownS__b100__s5.json: 57 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_knownS__b100__s6.json: 57 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_knownS__b100__s7.json: 62 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_knownS__b100__s8.json: 60 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_knownS__b100__s9.json: 64 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_sparse__b100__s0.json: 62 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_sparse__b100__s1.json: 61 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_sparse__b100__s2.json: 58 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_sparse__b100__s3.json: 52 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_sparse__b100__s4.json: 60 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_sparse__b100__s5.json: 65 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_sparse__b100__s6.json: 56 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_sparse__b100__s7.json: 56 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_sparse__b100__s8.json: 57 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_sparse__b100__s9.json: 63 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3__b100__s0.json: 59 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3__b100__s1.json: 49 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3__b100__s2.json: 57 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3__b100__s3.json: 58 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3__b100__s4.json: 64 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3__b100__s5.json: 63 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3__b100__s6.json: 54 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3__b100__s7.json: 58 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3__b100__s8.json: 53 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3__b100__s9.json: 62 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_knownS__b100__s0.json: 58 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_knownS__b100__s1.json: 52 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_knownS__b100__s2.json: 63 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_knownS__b100__s3.json: 58 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_knownS__b100__s4.json: 54 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_knownS__b100__s5.json: 57 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_knownS__b100__s6.json: 55 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_knownS__b100__s7.json: 61 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_knownS__b100__s8.json: 61 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_knownS__b100__s9.json: 61 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_sparse__b100__s0.json: 61 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_sparse__b100__s1.json: 57 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_sparse__b100__s2.json: 63 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_sparse__b100__s3.json: 51 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_sparse__b100__s4.json: 55 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_sparse__b100__s5.json: 58 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_sparse__b100__s6.json: 62 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_sparse__b100__s7.json: 55 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_sparse__b100__s8.json: 61 simulations, protocol says 66
- **C** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_sparse__b100__s9.json: 59 simulations, protocol says 66
- **C** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s0.json: 127 simulations, protocol says 152
- **C** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s1.json: 127 simulations, protocol says 152
- **C** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s2.json: 127 simulations, protocol says 152
- **C** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s3.json: 127 simulations, protocol says 152
- **C** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s4.json: 127 simulations, protocol says 152
- **C** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s5.json: 127 simulations, protocol says 152
- **C** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s6.json: 127 simulations, protocol says 152
- **C** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s7.json: 127 simulations, protocol says 152
- **C** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s8.json: 127 simulations, protocol says 152
- **C** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s9.json: 127 simulations, protocol says 152
- **C** RE42_target_then_min_bump_lam1.13_L50_26617e__ours_v3_knownS__b100__s1.json: 151 simulations, protocol says 152
- **C** RE42_target_then_min_bump_lam1.13_L50_26617e__ours_v3_knownS__b100__s3.json: 144 simulations, protocol says 152
- **C** RE42_target_then_min_bump_lam1.13_L50_26617e__ours_v3_knownS__b100__s4.json: 145 simulations, protocol says 152
- **C** RE42_target_then_min_bump_lam1.13_L50_26617e__ours_v3_knownS__b100__s5.json: 146 simulations, protocol says 152
- **C** RE42_target_then_min_bump_lam1.13_L50_26617e__ours_v3_knownS__b100__s6.json: 148 simulations, protocol says 152
- **C** RE42_target_then_min_bump_lam1.13_L50_26617e__ours_v3_knownS__b100__s7.json: 149 simulations, protocol says 152
- **C** RE42_target_then_min_bump_lam1.13_L50_26617e__ours_v3_knownS__b100__s9.json: 150 simulations, protocol says 152
- **C** RE42_target_then_min_bump_lam1.13_L50_26617e__ours_v3_sparse__b100__s8.json: 151 simulations, protocol says 152
- **C** RE42_target_then_min_bump_lam1.13_L50_26617e__sim_design_composite_v3__b100__s3.json: 151 simulations, protocol says 152
- **C** RE42_target_then_min_bump_lam1.13_L50_26617e__sim_design_composite_v3__b100__s8.json: 151 simulations, protocol says 152
- **C** RE42_target_then_min_bump_lam1.13_L50_26617e__sim_design_composite_v3_knownS__b100__s0.json: 151 simulations, protocol says 152
- **C** RE42_target_then_min_bump_lam1.13_L50_26617e__sim_design_composite_v3_knownS__b100__s1.json: 151 simulations, protocol says 152
- **C** RE42_target_then_min_bump_lam1.13_L50_26617e__sim_design_composite_v3_knownS__b100__s3.json: 151 simulations, protocol says 152
- **C** RE42_target_then_min_bump_lam1.13_L50_26617e__sim_design_composite_v3_knownS__b100__s4.json: 151 simulations, protocol says 152
- **C** RE42_target_then_min_bump_lam1.13_L50_26617e__sim_design_composite_v3_knownS__b100__s5.json: 150 simulations, protocol says 152
- **C** RE42_target_then_min_bump_lam1.13_L50_26617e__sim_design_composite_v3_sparse__b100__s9.json: 151 simulations, protocol says 152
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s0.json: 67 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s1.json: 67 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s2.json: 67 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s3.json: 67 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s4.json: 67 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s5.json: 67 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s6.json: 67 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s7.json: 67 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s8.json: 67 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s9.json: 67 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__ours_v3__b100__s1.json: 91 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__ours_v3__b100__s2.json: 91 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__ours_v3_knownS__b100__s0.json: 86 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__ours_v3_knownS__b100__s1.json: 88 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__ours_v3_knownS__b100__s2.json: 91 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__ours_v3_knownS__b100__s3.json: 88 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__ours_v3_knownS__b100__s4.json: 89 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__ours_v3_knownS__b100__s5.json: 81 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__ours_v3_knownS__b100__s6.json: 91 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__ours_v3_knownS__b100__s7.json: 84 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__ours_v3_knownS__b100__s8.json: 82 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__ours_v3_knownS__b100__s9.json: 89 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__ours_v3_sparse__b100__s0.json: 90 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__ours_v3_sparse__b100__s1.json: 90 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__ours_v3_sparse__b100__s4.json: 90 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__ours_v3_sparse__b100__s6.json: 80 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__ours_v3_sparse__b100__s7.json: 91 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__ours_v3_sparse__b100__s8.json: 89 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__sim_design_composite_v3__b100__s2.json: 91 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__sim_design_composite_v3__b100__s4.json: 91 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__sim_design_composite_v3__b100__s5.json: 90 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__sim_design_composite_v3_knownS__b100__s0.json: 72 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__sim_design_composite_v3_knownS__b100__s1.json: 84 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__sim_design_composite_v3_knownS__b100__s2.json: 85 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__sim_design_composite_v3_knownS__b100__s3.json: 83 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__sim_design_composite_v3_knownS__b100__s4.json: 83 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__sim_design_composite_v3_knownS__b100__s5.json: 82 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__sim_design_composite_v3_knownS__b100__s6.json: 90 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__sim_design_composite_v3_knownS__b100__s7.json: 82 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__sim_design_composite_v3_knownS__b100__s8.json: 87 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__sim_design_composite_v3_knownS__b100__s9.json: 82 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__sim_design_composite_v3_sparse__b100__s1.json: 85 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__sim_design_composite_v3_sparse__b100__s2.json: 91 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__sim_design_composite_v3_sparse__b100__s3.json: 89 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__sim_design_composite_v3_sparse__b100__s4.json: 89 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.15_L20_cac1b6__sim_design_composite_v3_sparse__b100__s7.json: 90 simulations, protocol says 92
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s0.json: 47 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s1.json: 47 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s2.json: 47 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s3.json: 47 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s4.json: 47 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s5.json: 47 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s6.json: 47 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s7.json: 47 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s8.json: 47 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s9.json: 47 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3__b100__s0.json: 70 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3__b100__s4.json: 70 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3__b100__s6.json: 71 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3__b100__s7.json: 70 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3__b100__s9.json: 71 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_knownS__b100__s0.json: 62 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_knownS__b100__s1.json: 68 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_knownS__b100__s2.json: 70 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_knownS__b100__s3.json: 68 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_knownS__b100__s4.json: 62 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_knownS__b100__s5.json: 63 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_knownS__b100__s6.json: 67 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_knownS__b100__s7.json: 63 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_knownS__b100__s8.json: 70 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_knownS__b100__s9.json: 71 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_sparse__b100__s0.json: 68 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_sparse__b100__s1.json: 69 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_sparse__b100__s2.json: 71 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_sparse__b100__s3.json: 71 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_sparse__b100__s4.json: 70 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_sparse__b100__s5.json: 67 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_sparse__b100__s6.json: 53 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_sparse__b100__s7.json: 71 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_sparse__b100__s8.json: 70 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_sparse__b100__s9.json: 67 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3__b100__s2.json: 70 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3__b100__s4.json: 69 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3__b100__s5.json: 71 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3__b100__s6.json: 71 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3__b100__s7.json: 70 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3__b100__s8.json: 71 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3__b100__s9.json: 69 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_knownS__b100__s0.json: 59 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_knownS__b100__s1.json: 61 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_knownS__b100__s2.json: 67 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_knownS__b100__s3.json: 68 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_knownS__b100__s4.json: 63 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_knownS__b100__s5.json: 65 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_knownS__b100__s6.json: 68 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_knownS__b100__s7.json: 68 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_knownS__b100__s8.json: 66 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_knownS__b100__s9.json: 67 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_sparse__b100__s0.json: 61 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_sparse__b100__s1.json: 71 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_sparse__b100__s2.json: 69 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_sparse__b100__s3.json: 70 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_sparse__b100__s4.json: 67 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_sparse__b100__s5.json: 69 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_sparse__b100__s6.json: 71 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_sparse__b100__s7.json: 65 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_sparse__b100__s8.json: 61 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_sparse__b100__s9.json: 71 simulations, protocol says 72
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s0.json: 39 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s1.json: 39 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s2.json: 39 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s3.json: 39 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s4.json: 39 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s5.json: 39 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s6.json: 39 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s7.json: 39 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s8.json: 39 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s9.json: 39 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3__b100__s0.json: 52 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3__b100__s1.json: 58 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3__b100__s2.json: 62 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3__b100__s4.json: 59 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3__b100__s5.json: 61 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3__b100__s6.json: 61 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3__b100__s7.json: 59 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3__b100__s8.json: 60 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3__b100__s9.json: 60 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_knownS__b100__s0.json: 58 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_knownS__b100__s1.json: 62 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_knownS__b100__s2.json: 63 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_knownS__b100__s3.json: 58 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_knownS__b100__s4.json: 56 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_knownS__b100__s5.json: 55 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_knownS__b100__s6.json: 40 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_knownS__b100__s7.json: 48 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_knownS__b100__s8.json: 59 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_knownS__b100__s9.json: 60 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_sparse__b100__s0.json: 59 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_sparse__b100__s1.json: 63 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_sparse__b100__s2.json: 52 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_sparse__b100__s3.json: 58 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_sparse__b100__s4.json: 59 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_sparse__b100__s5.json: 59 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_sparse__b100__s6.json: 54 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_sparse__b100__s7.json: 63 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_sparse__b100__s8.json: 61 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_sparse__b100__s9.json: 62 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3__b100__s0.json: 56 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3__b100__s1.json: 58 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3__b100__s2.json: 47 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3__b100__s3.json: 53 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3__b100__s4.json: 49 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3__b100__s5.json: 59 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3__b100__s6.json: 52 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3__b100__s7.json: 59 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3__b100__s9.json: 55 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_knownS__b100__s0.json: 54 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_knownS__b100__s1.json: 54 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_knownS__b100__s2.json: 58 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_knownS__b100__s3.json: 57 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_knownS__b100__s4.json: 51 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_knownS__b100__s5.json: 56 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_knownS__b100__s6.json: 55 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_knownS__b100__s7.json: 59 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_knownS__b100__s8.json: 46 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_knownS__b100__s9.json: 57 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_sparse__b100__s0.json: 61 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_sparse__b100__s1.json: 51 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_sparse__b100__s2.json: 58 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_sparse__b100__s3.json: 54 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_sparse__b100__s4.json: 62 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_sparse__b100__s5.json: 61 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_sparse__b100__s6.json: 60 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_sparse__b100__s7.json: 61 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_sparse__b100__s8.json: 48 simulations, protocol says 64
- **C** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_sparse__b100__s9.json: 57 simulations, protocol says 64
- **C** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s0.json: 127 simulations, protocol says 152
- **C** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s1.json: 127 simulations, protocol says 152
- **C** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s2.json: 127 simulations, protocol says 152
- **C** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s3.json: 127 simulations, protocol says 152
- **C** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s4.json: 127 simulations, protocol says 152
- **C** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s5.json: 127 simulations, protocol says 152
- **C** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s6.json: 127 simulations, protocol says 152
- **C** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s7.json: 127 simulations, protocol says 152
- **C** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s8.json: 127 simulations, protocol says 152
- **C** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s9.json: 127 simulations, protocol says 152
- **C** RE61_chebyshev_bump_lam1.79_L50_0d1d21__ours_v3_knownS__b100__s4.json: 148 simulations, protocol says 152
- **C** RE61_chebyshev_bump_lam1.79_L50_0d1d21__ours_v3_knownS__b100__s6.json: 151 simulations, protocol says 152
- **C** RE61_chebyshev_bump_lam1.79_L50_0d1d21__ours_v3_sparse__b100__s4.json: 151 simulations, protocol says 152
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s0.json: 47 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s1.json: 47 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s2.json: 47 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s3.json: 47 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s4.json: 47 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s5.json: 47 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s6.json: 47 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s7.json: 47 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s8.json: 47 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s9.json: 47 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__ours_v3__b100__s3.json: 71 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__ours_v3__b100__s4.json: 71 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__ours_v3__b100__s8.json: 70 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__ours_v3_knownS__b100__s1.json: 67 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__ours_v3_knownS__b100__s2.json: 69 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__ours_v3_knownS__b100__s3.json: 71 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__ours_v3_knownS__b100__s4.json: 70 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__ours_v3_knownS__b100__s5.json: 68 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__ours_v3_knownS__b100__s6.json: 67 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__ours_v3_knownS__b100__s7.json: 70 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__ours_v3_knownS__b100__s8.json: 71 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__ours_v3_knownS__b100__s9.json: 71 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__ours_v3_sparse__b100__s0.json: 71 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__ours_v3_sparse__b100__s1.json: 71 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__ours_v3_sparse__b100__s5.json: 70 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3__b100__s0.json: 63 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3__b100__s2.json: 70 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3__b100__s3.json: 64 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3__b100__s5.json: 70 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3__b100__s6.json: 69 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3__b100__s8.json: 70 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3__b100__s9.json: 71 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3_knownS__b100__s0.json: 64 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3_knownS__b100__s1.json: 66 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3_knownS__b100__s2.json: 66 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3_knownS__b100__s3.json: 68 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3_knownS__b100__s4.json: 65 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3_knownS__b100__s5.json: 65 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3_knownS__b100__s6.json: 61 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3_knownS__b100__s8.json: 65 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3_knownS__b100__s9.json: 66 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3_sparse__b100__s1.json: 70 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3_sparse__b100__s2.json: 70 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3_sparse__b100__s3.json: 69 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3_sparse__b100__s4.json: 70 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3_sparse__b100__s6.json: 71 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3_sparse__b100__s9.json: 71 simulations, protocol says 72
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s0.json: 33 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s1.json: 33 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s2.json: 33 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s3.json: 33 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s4.json: 33 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s5.json: 33 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s6.json: 33 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s7.json: 33 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s8.json: 33 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s9.json: 33 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3__b100__s0.json: 56 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3__b100__s2.json: 57 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3__b100__s3.json: 57 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3__b100__s4.json: 54 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3__b100__s5.json: 57 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3__b100__s6.json: 54 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3__b100__s7.json: 54 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3__b100__s8.json: 57 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3__b100__s9.json: 53 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3_knownS__b100__s0.json: 56 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3_knownS__b100__s2.json: 57 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3_knownS__b100__s3.json: 57 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3_knownS__b100__s4.json: 54 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3_knownS__b100__s5.json: 57 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3_knownS__b100__s6.json: 54 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3_knownS__b100__s7.json: 54 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3_knownS__b100__s8.json: 57 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3_knownS__b100__s9.json: 53 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3_sparse__b100__s0.json: 54 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3_sparse__b100__s1.json: 57 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3_sparse__b100__s2.json: 53 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3_sparse__b100__s3.json: 53 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3_sparse__b100__s4.json: 55 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3_sparse__b100__s5.json: 53 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3_sparse__b100__s6.json: 57 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3_sparse__b100__s7.json: 55 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3_sparse__b100__s9.json: 54 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3__b100__s0.json: 53 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3__b100__s1.json: 53 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3__b100__s2.json: 48 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3__b100__s3.json: 47 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3__b100__s4.json: 54 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3__b100__s5.json: 52 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3__b100__s6.json: 53 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3__b100__s7.json: 49 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3__b100__s8.json: 56 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3__b100__s9.json: 48 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_knownS__b100__s0.json: 53 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_knownS__b100__s1.json: 53 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_knownS__b100__s2.json: 48 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_knownS__b100__s3.json: 47 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_knownS__b100__s4.json: 54 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_knownS__b100__s5.json: 52 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_knownS__b100__s6.json: 53 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_knownS__b100__s7.json: 49 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_knownS__b100__s8.json: 56 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_knownS__b100__s9.json: 48 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_sparse__b100__s0.json: 53 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_sparse__b100__s1.json: 52 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_sparse__b100__s2.json: 43 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_sparse__b100__s3.json: 46 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_sparse__b100__s4.json: 38 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_sparse__b100__s5.json: 42 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_sparse__b100__s6.json: 44 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_sparse__b100__s7.json: 45 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_sparse__b100__s8.json: 46 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_sparse__b100__s9.json: 45 simulations, protocol says 58
- **C** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s0.json: 67 simulations, protocol says 92
- **C** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s1.json: 67 simulations, protocol says 92
- **C** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s2.json: 67 simulations, protocol says 92
- **C** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s3.json: 67 simulations, protocol says 92
- **C** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s4.json: 67 simulations, protocol says 92
- **C** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s5.json: 67 simulations, protocol says 92
- **C** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s6.json: 67 simulations, protocol says 92
- **C** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s7.json: 67 simulations, protocol says 92
- **C** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s8.json: 67 simulations, protocol says 92
- **C** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **C** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s9.json: 67 simulations, protocol says 92
- **C** RE61_chebyshev_bump_lam4.09_L20_176a1c__ours_v3_knownS__b100__s1.json: 91 simulations, protocol says 92
- **C** RE61_chebyshev_bump_lam4.09_L20_176a1c__ours_v3_knownS__b100__s4.json: 91 simulations, protocol says 92
- **C** RE61_chebyshev_bump_lam4.09_L20_176a1c__ours_v3_knownS__b100__s7.json: 86 simulations, protocol says 92
- **C** RE61_chebyshev_bump_lam4.09_L20_176a1c__sim_design_composite_v3__b100__s3.json: 91 simulations, protocol says 92
- **C** RE61_chebyshev_bump_lam4.09_L20_176a1c__sim_design_composite_v3__b100__s6.json: 91 simulations, protocol says 92
- **C** RE61_chebyshev_bump_lam4.09_L20_176a1c__sim_design_composite_v3__b100__s7.json: 91 simulations, protocol says 92
- **C** RE61_chebyshev_bump_lam4.09_L20_176a1c__sim_design_composite_v3_knownS__b100__s3.json: 90 simulations, protocol says 92
- **C** RE61_chebyshev_bump_lam4.09_L20_176a1c__sim_design_composite_v3_knownS__b100__s4.json: 91 simulations, protocol says 92
- **C** RE61_chebyshev_bump_lam4.09_L20_176a1c__sim_design_composite_v3_knownS__b100__s6.json: 87 simulations, protocol says 92
- **C** RE61_chebyshev_bump_lam4.09_L20_176a1c__sim_design_composite_v3_knownS__b100__s7.json: 91 simulations, protocol says 92
- **C** RE61_chebyshev_bump_lam4.09_L20_176a1c__sim_design_composite_v3_knownS__b100__s9.json: 83 simulations, protocol says 92
- **C** per-run information access, counts and budgets: 1401 violation(s) in 2990 runs {'types': 230, 'sims': 1171}
- **E** RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100: ours_v3 and ours_v3_knownS have identical comparison sequences in 10/10 seeds and identical recommendations at every checkpoint in 10/10 — the two settings do not differ in effect
- **E** RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100: sim_design_composite_v3 and sim_design_composite_v3_knownS have identical comparison sequences in 10/10 seeds and identical recommendations at every checkpoint in 10/10 — the two settings do not differ in effect

## A. Ground truth (U, regret, optimum, reference levels) — FAIL

- **FAIL** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: logged optimum is beaten: u_opt(log) = -0.0945364342 < -0.0909322292 found by design in RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_knownS__b100__s1.json (+ polish) (gap 0.0036 = 0.132 s); every regret of this task is too small by that amount
- **FAIL** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: a design logged by ours_v2_beta1 seed 3 has U = -0.0919524031 above the cached optimum -0.0945364342
- **FAIL** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: a design logged by ours_v2_beta1 seed 8 has U = -0.0927387384 above the cached optimum -0.0945364342
- **FAIL** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: a design logged by ours_v3 seed 5 has U = -0.0933467973 above the cached optimum -0.0945364342
- **FAIL** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: a design logged by ours_v3_knownS seed 0 has U = -0.0938910271 above the cached optimum -0.0945364342
- **FAIL** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: a design logged by ours_v3_knownS seed 1 has U = -0.0942062033 above the cached optimum -0.0945364342
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v2_beta1__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_knownS__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_knownS__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_knownS__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_knownS__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_knownS__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_knownS__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_knownS__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_knownS__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_knownS__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_knownS__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_sparse__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_sparse__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_sparse__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_sparse__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_sparse__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_sparse__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_sparse__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_sparse__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_sparse__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__pbo_v3_sparse__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0036 (0.132 s)
- **FAIL** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: 1 run(s) with regret below −0.0001 s
  - RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v2_beta1__b100__s3.json (-0.00258)
- **FAIL** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: reference levels written in the logs (`refs`: BOPE floor 0.28218, best corner 0.10581) DIFFER from the audit's (0.29125, 0.10642)
- **WARN** RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100: boundary optimum — 17/20 coordinates of x* on a bound; best cube corner has regret 3.2 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100: 5 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0873, centre 0.1921, BOPE floor 0.2699)
  - bope (0.2699, n = 10): centre, best of 92 random, best corner; bope_then_pick (0.2425, n = 10): centre, best of 167 random, best corner; pbo_v2_beta1 (0.0998, n = 10): best corner; pbo_v3_sparse (0.1144, n = 10): best corner; sim_design_composite_v3_sparse (0.1293, n = 10): best of 292 random, best corner
- **WARN** RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100: boundary optimum — 7/10 coordinates of x* on a bound; best cube corner has regret 4.5 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100: 2 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1205, centre 0.1571, BOPE floor 0.2690)
  - bope (0.2691, n = 10): centre, best of 72 random, best corner; bope_then_pick (0.2110, n = 10): centre, best of 147 random, best corner
- **WARN** RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100: trivial design nearly optimal — the cube centre has regret 0.44 s (< 1 s): a method can score well on this task without learning anything
- **WARN** RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100: 12 method(s) do not beat a trivial reference level in mean final regret (best corner 0.2702, centre 0.0120, BOPE floor 0.2702)
  - bope (0.2702, n = 10): centre, best of 60 random, best corner; bope_then_pick (0.0838, n = 10): centre, best of 135 random; ours_v3 (0.0229, n = 10): centre, best of 231 random; ours_v3_knownS (0.0147, n = 10): centre, best of 229 random; ours_v3_sparse (0.0859, n = 10): centre, best of 228 random; pbo_v2_beta1 (0.0124, n = 10): centre, best of 200 random; pbo_v3 (0.0164, n = 10): centre, best of 200 random; pbo_v3_knownS (0.0145, n = 10): centre, best of 200 random; pbo_v3_sparse (0.0126, n = 10): centre, best of 200 random; sim_design_composite_v3 (0.0087, n = 10): best of 251 random; sim_design_composite_v3_knownS (0.0082, n = 10): best of 249 random; sim_design_composite_v3_sparse (0.0115, n = 10): best of 250 random
- **WARN** RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100: boundary optimum — 47/50 coordinates of x* on a bound; best cube corner has regret 4.3 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100: 6 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1187, centre 0.2566, BOPE floor 0.2912)
  - bope (0.2692, n = 10): centre, best of 152 random, best corner; bope_then_pick (0.2653, n = 10): centre, best of 227 random, best corner; pbo_v2_beta1 (0.1565, n = 10): best corner; pbo_v3 (0.1349, n = 10): best corner; pbo_v3_knownS (0.1252, n = 10): best corner; pbo_v3_sparse (0.1934, n = 10): best of 200 random, best corner
- **WARN** RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100: boundary optimum — 15/20 coordinates of x* on a bound; best cube corner has regret 4.3 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100: 2 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1173, centre 0.2410, BOPE floor 0.2972)
  - bope (0.2700, n = 10): centre, best of 92 random, best corner; bope_then_pick (0.2584, n = 10): centre, best of 167 random, best corner
- **WARN** RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100: boundary optimum — 7/10 coordinates of x* on a bound; best cube corner has regret 4.3 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100: 2 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1185, centre 0.2367, BOPE floor 0.2991)
  - bope (0.2974, n = 10): centre, best of 72 random, best corner; bope_then_pick (0.1996, n = 10): best of 147 random, best corner
- **WARN** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: boundary optimum — 0/7 coordinates of x* on a bound; best cube corner has regret 3.9 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: 2 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1064, centre 0.2033, BOPE floor 0.2912)
  - bope (0.2936, n = 10): centre, best of 66 random, best corner; bope_then_pick (0.1608, n = 10): best of 141 random, best corner
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100: 4 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0702, centre 0.0885, BOPE floor 0.0939)
  - bope (0.1621, n = 10): centre, best of 152 random, best corner; bope_then_pick (0.0947, n = 10): centre, best of 227 random, best corner; ours_v3_sparse (0.0761, n = 10): best of 311 random, best corner; pbo_v3_sparse (0.0550, n = 10): best of 200 random
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100: boundary optimum — 6/10 coordinates of x* on a bound; best cube corner has regret 8.5 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100: 2 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0798, centre 0.0860, BOPE floor 0.0938)
  - bope (0.1154, n = 10): centre, best of 72 random, best corner; bope_then_pick (0.0756, n = 10): best of 147 random
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100: boundary optimum — 47/50 coordinates of x* on a bound; best cube corner has regret 10.0 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100: near-deterministic human — sd(U)/s = 9.2, range(U)/s = 58, random pairs answered against the true order 4.4 % of the time; latent variance 85 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100: 2 method(s) do not beat a trivial reference level in mean final regret (best corner 0.3281, centre 0.4795, BOPE floor 0.3281)
  - bope (0.4759, n = 10): best of 152 random, best corner; bope_then_pick (0.4360, n = 10): best of 227 random, best corner
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100: near-deterministic human — sd(U)/s = 12.1, range(U)/s = 89, random pairs answered against the true order 3.4 % of the time; latent variance 146 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100: 3 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1671, centre 0.0546, BOPE floor 0.0941)
  - bope (0.0940, n = 10): centre, best of 58 random; bope_then_pick (0.0747, n = 10): centre, best of 133 random; ours_v3_sparse (0.0175, n = 10): best of 192 random
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100: boundary optimum — 17/20 coordinates of x* on a bound; best cube corner has regret 10.0 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100: near-deterministic human — sd(U)/s = 9.7, range(U)/s = 62, random pairs answered against the true order 4.1 % of the time; latent variance 93 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100: 2 method(s) do not beat a trivial reference level in mean final regret (best corner 0.3271, centre 0.4729, BOPE floor 0.3271)
  - bope (0.4426, n = 10): best of 92 random, best corner; bope_then_pick (0.3336, n = 10): best of 167 random, best corner
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100: boundary optimum — 7/10 coordinates of x* on a bound; best cube corner has regret 10.0 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100: near-deterministic human — sd(U)/s = 10.4, range(U)/s = 69, random pairs answered against the true order 3.8 % of the time; latent variance 109 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100: 2 method(s) do not beat a trivial reference level in mean final regret (best corner 0.3272, centre 0.4599, BOPE floor 0.3272)
  - bope (0.3574, n = 10): best of 72 random, best corner; bope_then_pick (0.2881, n = 10): best of 147 random
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100: near-deterministic human — sd(U)/s = 11.8, range(U)/s = 76, random pairs answered against the true order 3.4 % of the time; latent variance 139 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100: 2 method(s) do not beat a trivial reference level in mean final regret (best corner 0.3270, centre 0.4397, BOPE floor 0.3270)
  - bope (0.3307, n = 10): best of 62 random, best corner; bope_then_pick (0.1679, n = 10): best of 137 random
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100: near-deterministic human — sd(U)/s = 15.4, range(U)/s = 93, random pairs answered against the true order 2.7 % of the time; latent variance 238 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100: 2 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1591, centre 0.1269, BOPE floor 0.2131)
  - bope (0.2614, n = 10): centre, best of 92 random, best corner; bope_then_pick (0.1359, n = 10): centre, best of 167 random
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100: boundary optimum — 41/50 coordinates of x* on a bound; best cube corner has regret 13.0 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100: near-deterministic human — sd(U)/s = 11.7, range(U)/s = 70, random pairs answered against the true order 3.5 % of the time; latent variance 138 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100: 2 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1633, centre 0.1653, BOPE floor 0.1253)
  - bope (0.1877, n = 10): centre, best of 152 random, best corner; bope_then_pick (0.1397, n = 10): best of 227 random
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100: boundary optimum — 15/20 coordinates of x* on a bound; best cube corner has regret 13.1 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100: near-deterministic human — sd(U)/s = 12.3, range(U)/s = 76, random pairs answered against the true order 3.3 % of the time; latent variance 151 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100: 2 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1647, centre 0.1644, BOPE floor 0.1256)
  - bope (0.2392, n = 10): centre, best of 92 random, best corner; bope_then_pick (0.1777, n = 10): centre, best of 167 random, best corner
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100: boundary optimum — 7/10 coordinates of x* on a bound; best cube corner has regret 13.1 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100: near-deterministic human — sd(U)/s = 12.6, range(U)/s = 82, random pairs answered against the true order 3.2 % of the time; latent variance 158 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100: 2 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1649, centre 0.1632, BOPE floor 0.1252)
  - bope (0.2520, n = 10): centre, best of 72 random, best corner; bope_then_pick (0.1511, n = 10): best of 147 random
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100: near-deterministic human — sd(U)/s = 15.5, range(U)/s = 96, random pairs answered against the true order 2.6 % of the time; latent variance 241 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100: 2 method(s) do not beat a trivial reference level in mean final regret (best corner 0.1916, centre 0.1517, BOPE floor 0.1253)
  - bope (0.1174, n = 10): best of 66 random; bope_then_pick (0.0796, n = 10): best of 141 random
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100: boundary optimum — 39/50 coordinates of x* on a bound; best cube corner has regret 11.9 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100: near-deterministic human — sd(U)/s = 11.1, range(U)/s = 72, random pairs answered against the true order 3.7 % of the time; latent variance 123 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100: 3 method(s) do not beat a trivial reference level in mean final regret (best corner 1.3750, centre 1.7588, BOPE floor 1.1638)
  - bope (4.2593, n = 10): centre, best of 152 random, best corner; bope_then_pick (3.3698, n = 10): centre, best of 227 random, best corner; ours_v3_sparse (1.3663, n = 10): best of 325 random, BOPE floor
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100: boundary optimum — 14/20 coordinates of x* on a bound; best cube corner has regret 11.9 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100: near-deterministic human — sd(U)/s = 11.9, range(U)/s = 85, random pairs answered against the true order 3.3 % of the time; latent variance 142 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100: 2 method(s) do not beat a trivial reference level in mean final regret (best corner 1.3759, centre 1.7478, BOPE floor 1.1629)
  - bope (4.4033, n = 10): centre, best of 92 random, best corner; bope_then_pick (3.5133, n = 10): centre, best of 167 random, best corner
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100: boundary optimum — 6/10 coordinates of x* on a bound; best cube corner has regret 11.9 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100: near-deterministic human — sd(U)/s = 14.4, range(U)/s = 99, random pairs answered against the true order 2.8 % of the time; latent variance 207 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100: 2 method(s) do not beat a trivial reference level in mean final regret (best corner 1.3821, centre 1.7348, BOPE floor 1.1599)
  - bope (3.0205, n = 10): centre, best of 72 random, best corner; bope_then_pick (3.1132, n = 10): centre, best of 147 random, best corner
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100: boundary optimum — 3/6 coordinates of x* on a bound; best cube corner has regret 15.9 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100: near-deterministic human — sd(U)/s = 16.8, range(U)/s = 114, random pairs answered against the true order 2.4 % of the time; latent variance 283 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100: 2 method(s) do not beat a trivial reference level in mean final regret (best corner 1.8462, centre 1.6705, BOPE floor 1.1605)
  - bope (3.3953, n = 10): centre, best of 64 random, best corner; bope_then_pick (2.6161, n = 10): centre, best of 139 random, best corner
- **NA** the lift matrix is not in the logs (field to add: `lift_matrix`)
- **NA** RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot 651fdb824130 (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot 651fdb824130 (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot 651fdb824130 (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot 651fdb824130 (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot 651fdb824130 (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot 651fdb824130 (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot 651fdb824130 (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot 651fdb824130 (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot 651fdb824130 (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot 651fdb824130 (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot 651fdb824130 (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot 651fdb824130 (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot 651fdb824130 (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot 651fdb824130 (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot 651fdb824130 (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot 651fdb824130 (the audit's replica of the generator differs from it by 0.0e+00)
- **NA** RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100: LIFTED ground truth is verified against pmpbo's matrix only — the matrix is not in the logs and its random stream is not fixed by the written definition; it was read from the code snapshot 651fdb824130 (the audit's replica of the generator differs from it by 0.0e+00)
- **INFO** recomputed: U at 29900 recommendations (max |diff| 1.8e-15), 29900 regrets (max 3.6e-03), 169913 simulation outputs (max 7.9e-15), 0 oracle values (max 0.0e+00)
- PASS × 274 (e.g. RE33: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00))

**Reference levels per task (regret in U units and in noise scales s; all from the audit's own optimum)**

| task | s | sd(U)/s | BT error, random pairs | x* coords on bound | BOPE floor | best corner | centre |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | 0.02696 | 2.1 | 16.6 % | 17/20 | 0.2699 (10.0 s) (set-valued argmax; group-constant representative) | 0.0873 (3.2 s) (upper bound) | 0.1921 (7 s) |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | 0.02696 | 2.4 | 15.1 % | 7/10 | 0.2690 (10.0 s) (set-valued argmax; group-constant representative) | 0.1205 (4.5 s) | 0.1571 (6 s) |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | 0.02696 | 3.2 | 12.5 % | 0/4 | 0.2702 (10.0 s) | 0.2702 (10.0 s) | 0.0120 (0 s) |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | 0.02740 | 4.2 | 9.1 % | 47/50 | 0.2912 (10.6 s) (set-valued argmax; group-constant representative) | 0.1187 (4.3 s) (upper bound) | 0.2566 (9 s) |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | 0.02740 | 5.1 | 7.6 % | 15/20 | 0.2972 (10.8 s) (set-valued argmax; group-constant representative) | 0.1173 (4.3 s) (upper bound) | 0.2410 (9 s) |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | 0.02740 | 6.0 | 6.3 % | 7/10 | 0.2991 (10.9 s) (set-valued argmax; group-constant representative) | 0.1185 (4.3 s) | 0.2367 (9 s) |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | 0.02740 | 7.2 | 5.3 % | 0/7 | 0.2912 (10.6 s) | 0.1064 (3.9 s) | 0.2033 (7 s) |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | 0.00940 | 6.7 | 6.1 % | 16/50 | 0.0939 (10.0 s) (set-valued argmax; group-constant representative) | 0.0702 (7.5 s) (upper bound) | 0.0885 (9 s) |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | 0.00940 | 7.2 | 5.4 % | 6/10 | 0.0938 (10.0 s) (set-valued argmax; group-constant representative) | 0.0798 (8.5 s) | 0.0860 (9 s) |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | 0.03279 | 9.2 | 4.4 % | 47/50 | 0.3281 (10.0 s) (set-valued argmax; group-constant representative) | 0.3281 (10.0 s) (upper bound) | 0.4795 (15 s) |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | 0.00940 | 12.1 | 3.4 % | 0/3 | 0.0941 (10.0 s) | 0.1671 (17.8 s) | 0.0546 (6 s) |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | 0.03279 | 9.7 | 4.1 % | 17/20 | 0.3271 (10.0 s) (set-valued argmax; group-constant representative) | 0.3271 (10.0 s) (upper bound) | 0.4729 (14 s) |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | 0.03279 | 10.4 | 3.8 % | 7/10 | 0.3272 (10.0 s) (set-valued argmax; group-constant representative) | 0.3272 (10.0 s) | 0.4599 (14 s) |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | 0.03279 | 11.8 | 3.4 % | 2/5 | 0.3270 (10.0 s) | 0.3270 (10.0 s) | 0.4397 (13 s) |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | 0.00940 | 15.4 | 2.7 % | 5/20 | 0.2131 (22.7 s) (set-valued argmax; group-constant representative) | 0.1591 (16.9 s) (upper bound) | 0.1269 (14 s) |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | 0.01254 | 11.7 | 3.5 % | 41/50 | 0.1253 (10.0 s) (set-valued argmax; group-constant representative) | 0.1633 (13.0 s) (upper bound) | 0.1653 (13 s) |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | 0.01254 | 12.3 | 3.3 % | 15/20 | 0.1256 (10.0 s) (set-valued argmax; group-constant representative) | 0.1647 (13.1 s) (upper bound) | 0.1644 (13 s) |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | 0.01254 | 12.6 | 3.2 % | 7/10 | 0.1252 (10.0 s) (set-valued argmax; group-constant representative) | 0.1649 (13.1 s) | 0.1632 (13 s) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | 0.01254 | 15.5 | 2.6 % | 2/7 | 0.1253 (10.0 s) | 0.1916 (15.3 s) | 0.1517 (12 s) |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | 0.11597 | 11.1 | 3.7 % | 39/50 | 1.1638 (10.0 s) (set-valued argmax; group-constant representative) | 1.3750 (11.9 s) (upper bound) | 1.7588 (15 s) |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | 0.11597 | 11.9 | 3.3 % | 14/20 | 1.1629 (10.0 s) (set-valued argmax; group-constant representative) | 1.3759 (11.9 s) (upper bound) | 1.7478 (15 s) |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | 0.11597 | 14.4 | 2.8 % | 6/10 | 1.1599 (10.0 s) (set-valued argmax; group-constant representative) | 1.3821 (11.9 s) | 1.7348 (15 s) |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | 0.11597 | 16.8 | 2.4 % | 3/6 | 1.1605 (10.0 s) | 1.8462 (15.9 s) | 1.6705 (14 s) |

**Methods against the reference levels (design count N = N_S + 2 N_D; 'seeds below' = seeds whose final regret is below the level)**

| task | method | seeds | mean final regret | N | E[best of N random] | seeds below best corner | seeds below BOPE floor | levels NOT beaten in mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | bope | 10 | 0.2699 | 92 | 0.1362 | 0/10 | 0/10 | centre, best of 92 random, best corner |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | bope_then_pick | 10 | 0.2425 | 167 | 0.1289 | 0/10 | 6/10 | centre, best of 167 random, best corner |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0688 | 229 | 0.1253 | 5/10 | 10/10 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | ours_v3 | 10 | 0.0563 | 274 | 0.1234 | 9/10 | 10/10 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | ours_v3_knownS | 10 | 0.0147 | 270 | 0.1235 | 10/10 | 10/10 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | ours_v3_sparse | 10 | 0.0754 | 268 | 0.1236 | 4/10 | 10/10 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0998 | 200 | 0.1268 | 3/10 | 10/10 | best corner |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | pbo_v3 | 10 | 0.0764 | 200 | 0.1268 | 8/10 | 10/10 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0656 | 200 | 0.1268 | 9/10 | 10/10 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | pbo_v3_sparse | 10 | 0.1144 | 200 | 0.1268 | 3/10 | 10/10 | best corner |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | sim_design_composite_v3 | 10 | 0.0561 | 292 | 0.1227 | 9/10 | 10/10 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0.0072 | 286 | 0.1229 | 10/10 | 10/10 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0.1293 | 292 | 0.1227 | 3/10 | 10/10 | best of 292 random, best corner |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | bope | 10 | 0.2691 | 72 | 0.1041 | 0/10 | 0/10 | centre, best of 72 random, best corner |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | bope_then_pick | 10 | 0.2110 | 147 | 0.0932 | 1/10 | 6/10 | centre, best of 147 random, best corner |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0237 | 220 | 0.0876 | 10/10 | 10/10 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | ours_v3 | 10 | 0.0278 | 252 | 0.0859 | 10/10 | 10/10 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | ours_v3_knownS | 10 | 0.0111 | 246 | 0.0862 | 10/10 | 10/10 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | ours_v3_sparse | 10 | 0.0673 | 244 | 0.0863 | 9/10 | 10/10 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0326 | 200 | 0.0889 | 10/10 | 10/10 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | pbo_v3 | 10 | 0.0348 | 200 | 0.0889 | 10/10 | 10/10 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0237 | 200 | 0.0889 | 10/10 | 10/10 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | pbo_v3_sparse | 10 | 0.0533 | 200 | 0.0889 | 10/10 | 10/10 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | sim_design_composite_v3 | 10 | 0.0256 | 270 | 0.0850 | 10/10 | 10/10 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0.0091 | 267 | 0.0851 | 10/10 | 10/10 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0.0550 | 268 | 0.0851 | 9/10 | 10/10 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | bope | 10 | 0.2702 | 60 | 0.0158 | 0/10 | 0/10 | centre, best of 60 random, best corner |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | bope_then_pick | 10 | 0.0838 | 135 | 0.0105 | 9/10 | 9/10 | centre, best of 135 random |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0062 | 218 | 0.0082 | 10/10 | 10/10 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v3 | 10 | 0.0229 | 231 | 0.0080 | 10/10 | 10/10 | centre, best of 231 random |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v3_knownS | 10 | 0.0147 | 229 | 0.0080 | 10/10 | 10/10 | centre, best of 229 random |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v3_sparse | 10 | 0.0859 | 228 | 0.0080 | 10/10 | 10/10 | centre, best of 228 random |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0124 | 200 | 0.0086 | 10/10 | 10/10 | centre, best of 200 random |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_v3 | 10 | 0.0164 | 200 | 0.0086 | 10/10 | 10/10 | centre, best of 200 random |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0145 | 200 | 0.0086 | 10/10 | 10/10 | centre, best of 200 random |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_v3_sparse | 10 | 0.0126 | 200 | 0.0086 | 10/10 | 10/10 | centre, best of 200 random |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | sim_design_composite_v3 | 10 | 0.0087 | 251 | 0.0076 | 10/10 | 10/10 | best of 251 random |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0.0082 | 249 | 0.0077 | 10/10 | 10/10 | best of 249 random |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0.0115 | 250 | 0.0076 | 10/10 | 10/10 | best of 250 random |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | bope | 10 | 0.2692 | 152 | 0.1768 | 1/10 | 3/10 | centre, best of 152 random, best corner |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | bope_then_pick | 10 | 0.2653 | 227 | 0.1712 | 1/10 | 5/10 | centre, best of 227 random, best corner |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0636 | 266 | 0.1691 | 10/10 | 10/10 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | ours_v3 | 10 | 0.0877 | 332 | 0.1663 | 9/10 | 10/10 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | ours_v3_knownS | 10 | 0.0113 | 330 | 0.1663 | 10/10 | 10/10 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | ours_v3_sparse | 10 | 0.1177 | 330 | 0.1663 | 7/10 | 9/10 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.1565 | 200 | 0.1729 | 0/10 | 10/10 | best corner |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | pbo_v3 | 10 | 0.1349 | 200 | 0.1729 | 4/10 | 10/10 | best corner |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | pbo_v3_knownS | 10 | 0.1252 | 200 | 0.1729 | 5/10 | 10/10 | best corner |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | pbo_v3_sparse | 10 | 0.1934 | 200 | 0.1729 | 0/10 | 10/10 | best of 200 random, best corner |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | sim_design_composite_v3 | 10 | 0.0829 | 351 | 0.1656 | 9/10 | 10/10 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0.0108 | 350 | 0.1656 | 10/10 | 10/10 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0.0951 | 352 | 0.1655 | 7/10 | 10/10 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | bope | 10 | 0.2700 | 92 | 0.1407 | 1/10 | 4/10 | centre, best of 92 random, best corner |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | bope_then_pick | 10 | 0.2584 | 167 | 0.1286 | 1/10 | 5/10 | centre, best of 167 random, best corner |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0452 | 222 | 0.1235 | 10/10 | 10/10 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | ours_v3 | 10 | 0.0451 | 271 | 0.1202 | 10/10 | 10/10 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | ours_v3_knownS | 10 | 0.0084 | 261 | 0.1208 | 10/10 | 10/10 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | ours_v3_sparse | 10 | 0.0617 | 268 | 0.1204 | 9/10 | 10/10 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0508 | 200 | 0.1253 | 10/10 | 10/10 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | pbo_v3 | 10 | 0.0414 | 200 | 0.1253 | 10/10 | 10/10 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0368 | 200 | 0.1253 | 10/10 | 10/10 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | pbo_v3_sparse | 10 | 0.0732 | 200 | 0.1253 | 8/10 | 10/10 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | sim_design_composite_v3 | 10 | 0.0461 | 291 | 0.1190 | 10/10 | 10/10 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0.0125 | 285 | 0.1194 | 10/10 | 10/10 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0.0414 | 287 | 0.1192 | 10/10 | 10/10 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | bope | 10 | 0.2974 | 72 | 0.1158 | 0/10 | 4/10 | centre, best of 72 random, best corner |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | bope_then_pick | 10 | 0.1996 | 147 | 0.0987 | 3/10 | 10/10 | best of 147 random, best corner |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0423 | 217 | 0.0910 | 10/10 | 10/10 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | ours_v3 | 10 | 0.0204 | 248 | 0.0886 | 10/10 | 10/10 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | ours_v3_knownS | 10 | 0.0078 | 242 | 0.0891 | 10/10 | 10/10 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | ours_v3_sparse | 10 | 0.0430 | 243 | 0.0890 | 10/10 | 10/10 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0172 | 200 | 0.0926 | 10/10 | 10/10 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | pbo_v3 | 10 | 0.0230 | 200 | 0.0926 | 10/10 | 10/10 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0170 | 200 | 0.0926 | 10/10 | 10/10 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | pbo_v3_sparse | 10 | 0.0404 | 200 | 0.0926 | 10/10 | 10/10 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | sim_design_composite_v3 | 10 | 0.0295 | 269 | 0.0872 | 10/10 | 10/10 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0.0111 | 262 | 0.0877 | 10/10 | 10/10 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0.0276 | 265 | 0.0875 | 10/10 | 10/10 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | bope | 10 | 0.2936 | 66 | 0.0626 | 0/10 | 2/10 | centre, best of 66 random, best corner |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | bope_then_pick | 10 | 0.1608 | 141 | 0.0482 | 4/10 | 8/10 | best of 141 random, best corner |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0207 | 222 | 0.0418 | 10/10 | 10/10 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v3 | 10 | 0.0248 | 240 | 0.0409 | 10/10 | 10/10 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v3_knownS | 10 | 0.0136 | 235 | 0.0411 | 10/10 | 10/10 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v3_sparse | 10 | 0.0398 | 232 | 0.0413 | 10/10 | 10/10 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0227 | 200 | 0.0432 | 10/10 | 10/10 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_v3 | 10 | 0.0273 | 200 | 0.0432 | 10/10 | 10/10 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0151 | 200 | 0.0432 | 10/10 | 10/10 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_v3_sparse | 10 | 0.0304 | 200 | 0.0432 | 10/10 | 10/10 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | sim_design_composite_v3 | 10 | 0.0291 | 258 | 0.0400 | 10/10 | 10/10 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0.0219 | 258 | 0.0400 | 10/10 | 10/10 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0.0379 | 255 | 0.0401 | 9/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | bope | 10 | 0.1621 | 152 | 0.0539 | 0/10 | 2/10 | centre, best of 152 random, best corner |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | bope_then_pick | 10 | 0.0947 | 227 | 0.0521 | 3/10 | 5/10 | centre, best of 227 random, best corner |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0254 | 279 | 0.0513 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | ours_v3 | 10 | 0.0194 | 318 | 0.0508 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | ours_v3_knownS | 10 | 0.0042 | 304 | 0.0509 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | ours_v3_sparse | 10 | 0.0761 | 311 | 0.0508 | 6/10 | 7/10 | best of 311 random, best corner |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0433 | 200 | 0.0527 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | pbo_v3 | 10 | 0.0390 | 200 | 0.0527 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0319 | 200 | 0.0527 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | pbo_v3_sparse | 10 | 0.0550 | 200 | 0.0527 | 8/10 | 10/10 | best of 200 random |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | sim_design_composite_v3 | 10 | 0.0315 | 352 | 0.0504 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0.0059 | 352 | 0.0504 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0.0334 | 352 | 0.0504 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | bope | 10 | 0.1154 | 72 | 0.0462 | 2/10 | 5/10 | centre, best of 72 random, best corner |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | bope_then_pick | 10 | 0.0756 | 147 | 0.0405 | 6/10 | 7/10 | best of 147 random |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0095 | 217 | 0.0378 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | ours_v3 | 10 | 0.0088 | 225 | 0.0375 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | ours_v3_knownS | 10 | 0.0036 | 220 | 0.0377 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | ours_v3_sparse | 10 | 0.0164 | 221 | 0.0376 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0076 | 200 | 0.0383 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | pbo_v3 | 10 | 0.0061 | 200 | 0.0383 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0080 | 200 | 0.0383 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | pbo_v3_sparse | 10 | 0.0116 | 200 | 0.0383 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | sim_design_composite_v3 | 10 | 0.0078 | 269 | 0.0364 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0.0035 | 266 | 0.0364 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0.0113 | 271 | 0.0363 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | bope | 10 | 0.4759 | 152 | 0.3108 | 0/10 | 0/10 | best of 152 random, best corner |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | bope_then_pick | 10 | 0.4360 | 227 | 0.3027 | 4/10 | 4/10 | best of 227 random, best corner |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | ours_v2_beta1 | 10 | 0.1631 | 280 | 0.2987 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | ours_v3 | 10 | 0.1466 | 333 | 0.2955 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | ours_v3_knownS | 10 | 0.0201 | 325 | 0.2960 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | ours_v3_sparse | 10 | 0.2004 | 326 | 0.2959 | 9/10 | 9/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.2762 | 200 | 0.3052 | 9/10 | 9/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | pbo_v3 | 10 | 0.2349 | 200 | 0.3052 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | pbo_v3_knownS | 10 | 0.2087 | 200 | 0.3052 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | pbo_v3_sparse | 10 | 0.2601 | 200 | 0.3052 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | sim_design_composite_v3 | 10 | 0.1459 | 352 | 0.2946 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0.0163 | 348 | 0.2948 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0.1260 | 352 | 0.2946 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | bope | 10 | 0.0940 | 58 | 0.0110 | 10/10 | 5/10 | centre, best of 58 random |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | bope_then_pick | 10 | 0.0747 | 133 | 0.0064 | 9/10 | 9/10 | centre, best of 133 random |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0006 | 220 | 0.0046 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v3 | 10 | 0.0017 | 200 | 0.0049 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v3_knownS | 10 | 0.0017 | 200 | 0.0049 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v3_sparse | 10 | 0.0175 | 192 | 0.0050 | 10/10 | 10/10 | best of 192 random |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0007 | 200 | 0.0049 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v3 | 10 | 0.0006 | 200 | 0.0049 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0011 | 200 | 0.0049 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v3_sparse | 10 | 0.0038 | 200 | 0.0049 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v3 | 10 | 0.0009 | 251 | 0.0042 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0.0009 | 251 | 0.0042 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0.0012 | 245 | 0.0043 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | bope | 10 | 0.4426 | 92 | 0.2845 | 0/10 | 0/10 | best of 92 random, best corner |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | bope_then_pick | 10 | 0.3336 | 167 | 0.2666 | 4/10 | 4/10 | best of 167 random, best corner |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 0.1249 | 224 | 0.2587 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | ours_v3 | 10 | 0.0579 | 271 | 0.2539 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | ours_v3_knownS | 10 | 0.0051 | 262 | 0.2547 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | ours_v3_sparse | 10 | 0.1623 | 263 | 0.2546 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.1150 | 200 | 0.2617 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | pbo_v3 | 10 | 0.0817 | 200 | 0.2617 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0904 | 200 | 0.2617 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | pbo_v3_sparse | 10 | 0.1281 | 200 | 0.2617 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | sim_design_composite_v3 | 10 | 0.0788 | 292 | 0.2520 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0.0149 | 283 | 0.2528 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0.0712 | 290 | 0.2522 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | bope | 10 | 0.3574 | 72 | 0.2375 | 2/10 | 2/10 | best of 72 random, best corner |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | bope_then_pick | 10 | 0.2881 | 147 | 0.2095 | 8/10 | 8/10 | best of 147 random |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0594 | 218 | 0.1962 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | ours_v3 | 10 | 0.0440 | 245 | 0.1925 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | ours_v3_knownS | 10 | 0.0122 | 238 | 0.1934 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | ours_v3_sparse | 10 | 0.0769 | 238 | 0.1934 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0360 | 200 | 0.1990 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | pbo_v3 | 10 | 0.0242 | 200 | 0.1990 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0263 | 200 | 0.1990 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | pbo_v3_sparse | 10 | 0.0773 | 200 | 0.1990 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | sim_design_composite_v3 | 10 | 0.0486 | 268 | 0.1897 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0.0082 | 265 | 0.1900 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0.0339 | 266 | 0.1899 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | bope | 10 | 0.3307 | 62 | 0.1616 | 0/10 | 0/10 | best of 62 random, best corner |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | bope_then_pick | 10 | 0.1679 | 137 | 0.1270 | 9/10 | 9/10 | best of 137 random |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0091 | 231 | 0.1092 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v3 | 10 | 0.0043 | 229 | 0.1094 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v3_knownS | 10 | 0.0035 | 226 | 0.1099 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v3_sparse | 10 | 0.0855 | 224 | 0.1101 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0033 | 200 | 0.1138 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v3 | 10 | 0.0039 | 200 | 0.1138 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0043 | 200 | 0.1138 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v3_sparse | 10 | 0.0050 | 200 | 0.1138 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v3 | 10 | 0.0064 | 250 | 0.1067 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0.0069 | 253 | 0.1064 | 10/10 | 10/10 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0.0395 | 252 | 0.1065 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | bope | 10 | 0.2614 | 92 | 0.0570 | 3/10 | 5/10 | centre, best of 92 random, best corner |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | bope_then_pick | 10 | 0.1359 | 167 | 0.0514 | 6/10 | 8/10 | centre, best of 167 random |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0153 | 225 | 0.0490 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | ours_v3 | 10 | 0.0188 | 247 | 0.0483 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | ours_v3_knownS | 10 | 0.0038 | 238 | 0.0486 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | ours_v3_sparse | 10 | 0.0195 | 247 | 0.0483 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0175 | 200 | 0.0499 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | pbo_v3 | 10 | 0.0142 | 200 | 0.0499 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0134 | 200 | 0.0499 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | pbo_v3_sparse | 10 | 0.0231 | 200 | 0.0499 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | sim_design_composite_v3 | 10 | 0.0174 | 292 | 0.0471 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0.0060 | 290 | 0.0471 | 10/10 | 10/10 | – |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0.0079 | 292 | 0.0471 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | bope | 10 | 0.1877 | 152 | 0.0956 | 7/10 | 3/10 | centre, best of 152 random, best corner |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | bope_then_pick | 10 | 0.1397 | 227 | 0.0926 | 8/10 | 6/10 | best of 227 random |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0818 | 286 | 0.0910 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | ours_v3 | 10 | 0.0566 | 322 | 0.0902 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | ours_v3_knownS | 10 | 0.0037 | 319 | 0.0903 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | ours_v3_sparse | 10 | 0.0706 | 316 | 0.0903 | 10/10 | 8/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0778 | 200 | 0.0935 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | pbo_v3 | 10 | 0.0789 | 200 | 0.0935 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0681 | 200 | 0.0935 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | pbo_v3_sparse | 10 | 0.0915 | 200 | 0.0935 | 10/10 | 9/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | sim_design_composite_v3 | 10 | 0.0701 | 352 | 0.0897 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0.0048 | 351 | 0.0897 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0.0269 | 352 | 0.0897 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | bope | 10 | 0.2392 | 92 | 0.0953 | 4/10 | 3/10 | centre, best of 92 random, best corner |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | bope_then_pick | 10 | 0.1777 | 167 | 0.0889 | 5/10 | 4/10 | centre, best of 167 random, best corner |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0561 | 229 | 0.0860 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v3 | 10 | 0.0317 | 258 | 0.0849 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v3_knownS | 10 | 0.0020 | 252 | 0.0851 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v3_sparse | 10 | 0.0449 | 252 | 0.0851 | 9/10 | 9/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0512 | 200 | 0.0872 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | pbo_v3 | 10 | 0.0413 | 200 | 0.0872 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0291 | 200 | 0.0872 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | pbo_v3_sparse | 10 | 0.0608 | 200 | 0.0872 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v3 | 10 | 0.0420 | 292 | 0.0839 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0.0112 | 287 | 0.0840 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0.0157 | 291 | 0.0839 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | bope | 10 | 0.2520 | 72 | 0.0957 | 2/10 | 2/10 | centre, best of 72 random, best corner |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | bope_then_pick | 10 | 0.1511 | 147 | 0.0852 | 6/10 | 6/10 | best of 147 random |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0195 | 225 | 0.0799 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v3 | 10 | 0.0087 | 233 | 0.0795 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v3_knownS | 10 | 0.0025 | 230 | 0.0796 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v3_sparse | 10 | 0.0350 | 232 | 0.0795 | 10/10 | 9/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0184 | 200 | 0.0813 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | pbo_v3 | 10 | 0.0150 | 200 | 0.0813 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0200 | 200 | 0.0813 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | pbo_v3_sparse | 10 | 0.0319 | 200 | 0.0813 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v3 | 10 | 0.0144 | 268 | 0.0779 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0.0028 | 267 | 0.0779 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0.0048 | 268 | 0.0779 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | bope | 10 | 0.1174 | 66 | 0.0682 | 10/10 | 9/10 | best of 66 random |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | bope_then_pick | 10 | 0.0796 | 141 | 0.0557 | 10/10 | 9/10 | best of 141 random |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0156 | 218 | 0.0499 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v3 | 10 | 0.0067 | 226 | 0.0495 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v3_knownS | 10 | 0.0064 | 222 | 0.0497 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v3_sparse | 10 | 0.0371 | 219 | 0.0499 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0108 | 200 | 0.0510 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v3 | 10 | 0.0066 | 200 | 0.0510 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0063 | 200 | 0.0510 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v3_sparse | 10 | 0.0155 | 200 | 0.0510 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v3 | 10 | 0.0099 | 258 | 0.0479 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0.0037 | 258 | 0.0479 | 10/10 | 10/10 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0.0095 | 258 | 0.0479 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | bope | 10 | 4.2593 | 152 | 1.0822 | 0/10 | 0/10 | centre, best of 152 random, best corner |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | bope_then_pick | 10 | 3.3698 | 227 | 1.0520 | 1/10 | 0/10 | centre, best of 227 random, best corner |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | ours_v2_beta1 | 10 | 0.6909 | 264 | 1.0417 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | ours_v3 | 10 | 0.5689 | 331 | 1.0272 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | ours_v3_knownS | 10 | 0.1597 | 320 | 1.0293 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | ours_v3_sparse | 10 | 1.3663 | 325 | 1.0283 | 7/10 | 7/10 | best of 325 random, BOPE floor |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.8648 | 200 | 1.0611 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | pbo_v3 | 10 | 0.8165 | 200 | 1.0611 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | pbo_v3_knownS | 10 | 0.7985 | 200 | 1.0611 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | pbo_v3_sparse | 10 | 0.9788 | 200 | 1.0611 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | sim_design_composite_v3 | 10 | 0.6329 | 352 | 1.0234 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0.1571 | 351 | 1.0236 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0.5488 | 352 | 1.0234 | 9/10 | 9/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | bope | 10 | 4.4033 | 92 | 1.0409 | 1/10 | 1/10 | centre, best of 92 random, best corner |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | bope_then_pick | 10 | 3.5133 | 167 | 0.9743 | 2/10 | 0/10 | centre, best of 167 random, best corner |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 0.3643 | 222 | 0.9470 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | ours_v3 | 10 | 0.2689 | 266 | 0.9309 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | ours_v3_knownS | 10 | 0.1156 | 256 | 0.9343 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | ours_v3_sparse | 10 | 0.6782 | 259 | 0.9332 | 9/10 | 9/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.3680 | 200 | 0.9567 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | pbo_v3 | 10 | 0.3333 | 200 | 0.9567 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | pbo_v3_knownS | 10 | 0.2961 | 200 | 0.9567 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | pbo_v3_sparse | 10 | 0.5513 | 200 | 0.9567 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | sim_design_composite_v3 | 10 | 0.2550 | 292 | 0.9230 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0.1303 | 283 | 0.9256 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0.2759 | 290 | 0.9236 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | bope | 10 | 3.0205 | 72 | 0.8587 | 2/10 | 2/10 | centre, best of 72 random, best corner |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | bope_then_pick | 10 | 3.1132 | 147 | 0.7478 | 3/10 | 2/10 | centre, best of 147 random, best corner |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 0.1753 | 217 | 0.6957 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | ours_v3 | 10 | 0.6729 | 244 | 0.6809 | 9/10 | 9/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | ours_v3_knownS | 10 | 0.0398 | 239 | 0.6835 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | ours_v3_sparse | 10 | 0.2483 | 235 | 0.6856 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.1951 | 200 | 0.7062 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | pbo_v3 | 10 | 0.1403 | 200 | 0.7062 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | pbo_v3_knownS | 10 | 0.1389 | 200 | 0.7062 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | pbo_v3_sparse | 10 | 0.2328 | 200 | 0.7062 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | sim_design_composite_v3 | 10 | 0.1820 | 271 | 0.6681 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0.0593 | 265 | 0.6708 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0.1015 | 268 | 0.6694 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | bope | 10 | 3.3953 | 64 | 0.7592 | 3/10 | 3/10 | centre, best of 64 random, best corner |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | bope_then_pick | 10 | 2.6161 | 139 | 0.6323 | 3/10 | 3/10 | centre, best of 139 random, best corner |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0.0373 | 228 | 0.5644 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v3 | 10 | 0.0418 | 230 | 0.5632 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v3_knownS | 10 | 0.0200 | 226 | 0.5655 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v3_sparse | 10 | 0.5328 | 225 | 0.5661 | 9/10 | 9/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0599 | 200 | 0.5816 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v3 | 10 | 0.0329 | 200 | 0.5816 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0338 | 200 | 0.5816 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v3_sparse | 10 | 0.0688 | 200 | 0.5816 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v3 | 10 | 0.0472 | 255 | 0.5500 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0.0165 | 255 | 0.5500 | 10/10 | 10/10 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0.1607 | 257 | 0.5490 | 10/10 | 10/10 | – |

## B. Simulated human (calibration, orientation, dependence, query quality) — WARN

- **WARN** RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100: bope_then_pick [D] 85 % of pairs repeat an earlier pair of the same run
- **WARN** RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100: bope_then_pick [D] 81 % of pairs repeat an earlier pair of the same run
- **WARN** RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100: ours_v3_sparse [D] 0.2 % near-duplicate pairs (max-norm distance < 0.001); PairwiseGP merges points closer than 1e-4
- **WARN** RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100: ours_v3_sparse [D] 21 % of pairs repeat an earlier pair of the same run
- **WARN** RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100: bope_then_pick [D] 81 % of pairs repeat an earlier pair of the same run
- **WARN** RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100: bope_then_pick [D] 74 % of pairs repeat an earlier pair of the same run
- **WARN** RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100: bope_then_pick [D] 84 % of pairs repeat an earlier pair of the same run
- **WARN** RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100: bope_then_pick [D] 84 % of pairs repeat an earlier pair of the same run
- **WARN** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: bope_then_pick [D] 85 % of pairs repeat an earlier pair of the same run
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100: bope_then_pick [D] 72 % of pairs repeat an earlier pair of the same run
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100: bope_then_pick [D] 85 % of pairs repeat an earlier pair of the same run
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100: bope_then_pick [D] 83 % of pairs repeat an earlier pair of the same run
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100: bope_then_pick [D] 90 % of pairs repeat an earlier pair of the same run
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100: sim_design_composite_v3_sparse [D] 22 % of pairs repeat an earlier pair of the same run
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100: bope_then_pick [D] 87 % of pairs repeat an earlier pair of the same run
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100: ours_v3_knownS [D] 29 % of pairs repeat an earlier pair of the same run
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100: ours_v3_sparse [D] 31 % of pairs repeat an earlier pair of the same run
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100: sim_design_composite_v3_knownS [D] 28 % of pairs repeat an earlier pair of the same run
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100: bope_then_pick [D] 87 % of pairs repeat an earlier pair of the same run
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100: ours_v3_knownS [D] 26 % of pairs repeat an earlier pair of the same run
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100: ours_v3_sparse [D] 29 % of pairs repeat an earlier pair of the same run
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100: sim_design_composite_v3_knownS [D] 26 % of pairs repeat an earlier pair of the same run
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100: bope_then_pick [D] 85 % of pairs repeat an earlier pair of the same run
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100: ours_v3_sparse [D] 35 % of pairs repeat an earlier pair of the same run
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100: sim_design_composite_v3 [D] 23 % of pairs repeat an earlier pair of the same run
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100: sim_design_composite_v3_knownS [D] 25 % of pairs repeat an earlier pair of the same run
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100: bope_then_pick [D] 77 % of pairs repeat an earlier pair of the same run
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100: bope_then_pick [D] 85 % of pairs repeat an earlier pair of the same run
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100: ours_v3_knownS [D] 21 % of pairs repeat an earlier pair of the same run
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100: bope_then_pick [D] 86 % of pairs repeat an earlier pair of the same run
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100: ours_v3_knownS [D] 20 % of pairs repeat an earlier pair of the same run
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100: bope_then_pick [D] 88 % of pairs repeat an earlier pair of the same run
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100: ours_v3_sparse [D] 25 % of pairs repeat an earlier pair of the same run
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100: bope_then_pick [D] 86 % of pairs repeat an earlier pair of the same run
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100: ours_v3_sparse [D] 22 % of pairs repeat an earlier pair of the same run
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100: bope_then_pick [D] 76 % of pairs repeat an earlier pair of the same run
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100: bope_then_pick [D] 85 % of pairs repeat an earlier pair of the same run
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100: ours_v3_knownS [D] 25 % of pairs repeat an earlier pair of the same run
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100: ours_v3_sparse [D] 24 % of pairs repeat an earlier pair of the same run
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100: sim_design_composite_v3_knownS [D] 20 % of pairs repeat an earlier pair of the same run
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100: bope_then_pick [D] 87 % of pairs repeat an earlier pair of the same run
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100: bope_then_pick [D] 89 % of pairs repeat an earlier pair of the same run
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100: ours_v3_knownS [D] 23 % of pairs repeat an earlier pair of the same run
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100: ours_v3_sparse [D] 23 % of pairs repeat an earlier pair of the same run
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100: sim_design_composite_v3 [D] 25 % of pairs repeat an earlier pair of the same run
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100: sim_design_composite_v3_knownS [D] 23 % of pairs repeat an earlier pair of the same run
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100: sim_design_composite_v3_sparse [D] 28 % of pairs repeat an earlier pair of the same run
- **WARN** RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100: for 6 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 85 % (median |gap| 16.0 s); bope_then_pick [O] 77 % (median |gap| 14.4 s); ours_v2_beta1 [O] 74 % (median |gap| 5.0 s); ours_v3 [O] 74 % (median |gap| 4.9 s); ours_v3_knownS [O] 72 % (median |gap| 4.9 s); ours_v3_sparse [O] 68 % (median |gap| 4.2 s)
- **WARN** RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100: for 6 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 84 % (median |gap| 16.8 s); bope_then_pick [O] 75 % (median |gap| 15.5 s); ours_v2_beta1 [O] 75 % (median |gap| 6.7 s); ours_v3 [O] 75 % (median |gap| 5.1 s); ours_v3_knownS [O] 75 % (median |gap| 5.1 s); ours_v3_sparse [O] 72 % (median |gap| 4.4 s)
- **WARN** RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100: for 6 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 90 % (median |gap| 17.5 s); bope_then_pick [O] 86 % (median |gap| 17.0 s); ours_v2_beta1 [O] 67 % (median |gap| 8.3 s); ours_v3 [O] 83 % (median |gap| 6.6 s); ours_v3_knownS [O] 80 % (median |gap| 6.1 s); ours_v3_sparse [O] 74 % (median |gap| 5.3 s)
- **WARN** RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100: for 6 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 91 % (median |gap| 17.2 s); bope_then_pick [O] 87 % (median |gap| 16.7 s); ours_v2_beta1 [O] 89 % (median |gap| 6.3 s); ours_v3 [O] 78 % (median |gap| 6.6 s); ours_v3_knownS [O] 79 % (median |gap| 6.5 s); ours_v3_sparse [O] 75 % (median |gap| 6.3 s)
- **WARN** RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100: for 6 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 92 % (median |gap| 18.2 s); bope_then_pick [O] 87 % (median |gap| 17.7 s); ours_v2_beta1 [O] 84 % (median |gap| 8.0 s); ours_v3 [O] 82 % (median |gap| 7.3 s); ours_v3_knownS [O] 79 % (median |gap| 6.6 s); ours_v3_sparse [O] 81 % (median |gap| 6.7 s)
- **WARN** RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100: for 6 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 90 % (median |gap| 18.4 s); bope_then_pick [O] 87 % (median |gap| 18.1 s); ours_v2_beta1 [O] 91 % (median |gap| 9.2 s); ours_v3 [O] 86 % (median |gap| 7.9 s); ours_v3_knownS [O] 85 % (median |gap| 7.8 s); ours_v3_sparse [O] 81 % (median |gap| 7.2 s)
- **WARN** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: for 6 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 92 % (median |gap| 18.7 s); bope_then_pick [O] 89 % (median |gap| 18.4 s); ours_v2_beta1 [O] 92 % (median |gap| 11.8 s); ours_v3 [O] 85 % (median |gap| 8.3 s); ours_v3_knownS [O] 84 % (median |gap| 8.3 s); ours_v3_sparse [O] 82 % (median |gap| 8.0 s)
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100: for 7 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 77 % (median |gap| 10.2 s); bope_then_pick [O] 68 % (median |gap| 9.5 s); ours_v2_beta1 [O] 72 % (median |gap| 4.6 s); ours_v3 [O] 71 % (median |gap| 4.1 s); ours_v3_knownS [O] 50 % (median |gap| 3.0 s); ours_v3_sparse [O] 57 % (median |gap| 3.6 s); sim_design_composite_v3_sparse [D] 57 % (median |gap| 4.0 s)
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100: for 6 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 77 % (median |gap| 10.1 s); bope_then_pick [O] 69 % (median |gap| 7.8 s); ours_v2_beta1 [O] 91 % (median |gap| 7.4 s); ours_v3 [O] 55 % (median |gap| 3.8 s); ours_v3_knownS [O] 58 % (median |gap| 4.3 s); ours_v3_sparse [O] 55 % (median |gap| 3.5 s)
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100: for 7 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 84 % (median |gap| 15.9 s); bope_then_pick [O] 73 % (median |gap| 13.1 s); ours_v2_beta1 [O] 90 % (median |gap| 5.4 s); ours_v3 [O] 67 % (median |gap| 3.8 s); ours_v3_knownS [O] 59 % (median |gap| 3.6 s); ours_v3_sparse [O] 62 % (median |gap| 3.7 s); sim_design_composite_v3_sparse [D] 61 % (median |gap| 4.5 s)
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100: for 6 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 78 % (median |gap| 12.0 s); bope_then_pick [O] 72 % (median |gap| 9.3 s); ours_v2_beta1 [O] 52 % (median |gap| 4.6 s); ours_v3 [O] 62 % (median |gap| 4.1 s); ours_v3_knownS [O] 62 % (median |gap| 4.1 s); ours_v3_sparse [O] 61 % (median |gap| 4.1 s)
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100: for 5 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 78 % (median |gap| 17.2 s); bope_then_pick [O] 63 % (median |gap| 13.9 s); ours_v2_beta1 [O] 86 % (median |gap| 6.1 s); ours_v3 [O] 60 % (median |gap| 4.1 s); ours_v3_knownS [O] 54 % (median |gap| 3.7 s)
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100: for 6 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 83 % (median |gap| 16.4 s); bope_then_pick [O] 70 % (median |gap| 13.3 s); ours_v2_beta1 [O] 82 % (median |gap| 7.0 s); ours_v3 [O] 60 % (median |gap| 3.6 s); ours_v3_knownS [O] 63 % (median |gap| 3.8 s); ours_v3_sparse [O] 59 % (median |gap| 3.4 s)
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100: for 6 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 82 % (median |gap| 16.3 s); bope_then_pick [O] 70 % (median |gap| 14.1 s); ours_v2_beta1 [O] 92 % (median |gap| 7.1 s); ours_v3 [O] 66 % (median |gap| 4.1 s); ours_v3_knownS [O] 64 % (median |gap| 4.0 s); ours_v3_sparse [O] 63 % (median |gap| 3.9 s)
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100: for 8 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 77 % (median |gap| 10.6 s); bope_then_pick [O] 66 % (median |gap| 7.1 s); ours_v2_beta1 [O] 79 % (median |gap| 5.5 s); ours_v3 [O] 55 % (median |gap| 3.7 s); ours_v3_knownS [O] 54 % (median |gap| 3.3 s); ours_v3_sparse [D] 53 % (median |gap| 3.6 s); ours_v3_sparse [O] 53 % (median |gap| 3.4 s); sim_design_composite_v3_sparse [D] 55 % (median |gap| 3.8 s)
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100: for 6 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 83 % (median |gap| 14.1 s); bope_then_pick [O] 72 % (median |gap| 12.1 s); ours_v3 [O] 70 % (median |gap| 4.7 s); ours_v3_knownS [O] 64 % (median |gap| 4.1 s); ours_v3_sparse [O] 66 % (median |gap| 4.6 s); sim_design_composite_v3_sparse [D] 63 % (median |gap| 5.4 s)
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100: for 6 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 86 % (median |gap| 16.5 s); bope_then_pick [O] 76 % (median |gap| 13.8 s); ours_v3 [O] 60 % (median |gap| 4.2 s); ours_v3_knownS [O] 63 % (median |gap| 4.1 s); ours_v3_sparse [O] 63 % (median |gap| 4.1 s); sim_design_composite_v3_sparse [D] 60 % (median |gap| 4.5 s)
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100: for 7 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 85 % (median |gap| 15.1 s); bope_then_pick [O] 75 % (median |gap| 12.5 s); ours_v2_beta1 [O] 52 % (median |gap| 3.1 s); ours_v3 [O] 64 % (median |gap| 4.4 s); ours_v3_knownS [O] 64 % (median |gap| 4.3 s); ours_v3_sparse [O] 65 % (median |gap| 4.3 s); sim_design_composite_v3_sparse [D] 50 % (median |gap| 3.1 s)
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100: for 7 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 85 % (median |gap| 14.2 s); bope_then_pick [O] 78 % (median |gap| 13.0 s); ours_v2_beta1 [O] 64 % (median |gap| 5.0 s); ours_v3 [O] 61 % (median |gap| 3.7 s); ours_v3_knownS [O] 60 % (median |gap| 3.5 s); ours_v3_sparse [O] 61 % (median |gap| 3.8 s); sim_design_composite_v3_sparse [D] 51 % (median |gap| 3.2 s)
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100: for 8 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 79 % (median |gap| 25.6 s); bope_then_pick [O] 71 % (median |gap| 23.7 s); ours_v2_beta1 [O] 84 % (median |gap| 6.3 s); ours_v3 [O] 65 % (median |gap| 4.8 s); ours_v3_knownS [O] 55 % (median |gap| 3.7 s); ours_v3_sparse [D] 61 % (median |gap| 4.8 s); ours_v3_sparse [O] 61 % (median |gap| 4.3 s); sim_design_composite_v3_sparse [D] 61 % (median |gap| 5.0 s)
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100: for 8 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 77 % (median |gap| 26.5 s); bope_then_pick [O] 64 % (median |gap| 16.9 s); ours_v2_beta1 [O] 93 % (median |gap| 7.5 s); ours_v3 [O] 60 % (median |gap| 4.4 s); ours_v3_knownS [O] 58 % (median |gap| 3.7 s); ours_v3_sparse [D] 58 % (median |gap| 4.6 s); ours_v3_sparse [O] 58 % (median |gap| 4.1 s); sim_design_composite_v3_sparse [D] 53 % (median |gap| 3.5 s)
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100: for 7 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 74 % (median |gap| 29.1 s); bope_then_pick [O] 64 % (median |gap| 18.3 s); ours_v2_beta1 [O] 90 % (median |gap| 12.0 s); ours_v3 [D] 50 % (median |gap| 3.0 s); ours_v3 [O] 74 % (median |gap| 5.9 s); ours_v3_knownS [O] 71 % (median |gap| 5.1 s); ours_v3_sparse [O] 60 % (median |gap| 4.5 s)
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100: for 8 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 77 % (median |gap| 24.2 s); bope_then_pick [O] 68 % (median |gap| 18.8 s); ours_v2_beta1 [O] 92 % (median |gap| 17.5 s); ours_v3 [O] 73 % (median |gap| 6.6 s); ours_v3_knownS [O] 74 % (median |gap| 6.5 s); ours_v3_sparse [O] 66 % (median |gap| 4.4 s); sim_design_composite_v3 [D] 55 % (median |gap| 4.5 s); sim_design_composite_v3_sparse [D] 55 % (median |gap| 4.3 s)
- PASS × 416 (e.g. RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100: bope [O] n = 1000: labels consistent with Bernoulli(sigmoid(gap/s)) (z = -1.15, agreement 0.970 vs expected 0.967, scale multiplier 1.25))
- **PASS** all O-comparisons pooled (n = 46875, 1000 independent human draws (seed × comparison index) shared across runs): cluster-robust z = -0.38, p = 0.701 (naive z assuming independent runs: -1.46)
- **PASS** all D-comparisons pooled (n = 252125, 1000 independent human draws (seed × comparison index) shared across runs): cluster-robust z = +0.66, p = 0.51 (naive z assuming independent runs: +7.98)

**Simulated human: calibration, orientation, dependence (per task, method, query type)**

| task | method | type | n | observed P(first) | expected | z | agreement with true order (obs / exp) | fitted 1/s multiplier | dependence on a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | bope | O | 1000 | 0.469 | 0.475 | -1.15 (MC) | 0.970 / 0.967 | 1.25 (p=0.13) | weight of a: -0.12 (should be 0; LR p = 0.2; logL(g) − logL(g + a) = +131.8) |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | bope_then_pick | D | 500 | 0.524 | 0.492 | +1.51 (z) | 0.638 / 0.620 | 1.15 (p=0.32) | weight of a: 1.12 (should be 1; LR p = 0.39; logL(U) − logL(g∘h only) = +48.9) |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | bope_then_pick | O | 500 | 0.502 | 0.506 | -0.47 (MC) | 0.952 / 0.948 | 1.22 (p=0.21) | weight of a: -0.12 (should be 0; LR p = 0.21; logL(g) − logL(g + a) = +113.4) |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | ours_v2_beta1 | D | 910 | 0.509 | 0.489 | +1.43 (z) | 0.733 / 0.728 | 1.08 (p=0.36) | weight of a: 0.93 (should be 1; LR p = 0.17; logL(U) − logL(g∘h only) = +186.8) |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | ours_v2_beta1 | O | 90 | 0.544 | 0.526 | +0.84 (MC) | 0.933 / 0.941 | 1.00 (p=0.99) | weight of a: 0.03 (should be 0; LR p = 0.83; logL(g) − logL(g + a) = +39.0) |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | ours_v3 | D | 911 | 0.526 | 0.520 | +0.46 (z) | 0.748 / 0.744 | 1.13 (p=0.13) | weight of a: 1.01 (should be 1; LR p = 0.76; logL(U) − logL(g∘h only) = +536.8) |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | ours_v3 | O | 89 | 0.551 | 0.574 | -1.03 (MC) | 0.933 / 0.936 | 1.00 (p=0.99) | weight of a: -0.09 (should be 0; LR p = 0.52; logL(g) − logL(g + a) = +96.9) |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | ours_v3_knownS | D | 910 | 0.515 | 0.526 | -0.73 (z) | 0.707 / 0.700 | 0.87 (p=0.1) | weight of a: 1.01 (should be 1; LR p = 0.83; logL(U) − logL(g∘h only) = +200.2) |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | ours_v3_knownS | O | 90 | 0.567 | 0.590 | -1.06 (MC) | 0.933 / 0.936 | 0.88 (p=0.6) | weight of a: 0.14 (should be 0; LR p = 0.22; logL(g) − logL(g + a) = +81.6) |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | ours_v3_sparse | D | 891 | 0.520 | 0.510 | +0.72 (z) | 0.715 / 0.733 | 0.98 (p=0.84) | weight of a: 0.96 (should be 1; LR p = 0.29; logL(U) − logL(g∘h only) = +389.6) |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | ours_v3_sparse | O | 109 | 0.615 | 0.644 | -1.40 (MC) | 0.954 / 0.933 | 1.28 (p=0.3) | weight of a: -0.03 (should be 0; LR p = 0.8; logL(g) − logL(g + a) = +150.8) |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.506 | 0.526 | -1.55 (z) | 0.714 / 0.734 | 0.90 (p=0.16) | weight of a: 0.89 (should be 1; LR p = 0.042; logL(U) − logL(g∘h only) = +186.7) |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | pbo_v3 | D | 1000 | 0.524 | 0.529 | -0.39 (z) | 0.743 / 0.751 | 0.98 (p=0.76) | weight of a: 0.94 (should be 1; LR p = 0.27; logL(U) − logL(g∘h only) = +225.7) |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 0.520 | 0.514 | +0.48 (z) | 0.744 / 0.744 | 0.99 (p=0.89) | weight of a: 1.02 (should be 1; LR p = 0.7; logL(U) − logL(g∘h only) = +219.3) |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 0.512 | 0.506 | +0.45 (z) | 0.738 / 0.729 | 0.96 (p=0.54) | weight of a: 1.04 (should be 1; LR p = 0.56; logL(U) − logL(g∘h only) = +170.1) |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 0.511 | 0.504 | +0.57 (z) | 0.748 / 0.758 | 1.00 (p=0.99) | weight of a: 1.01 (should be 1; LR p = 0.78; logL(U) − logL(g∘h only) = +348.2) |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 0.520 | 0.503 | +1.25 (z) | 0.724 / 0.708 | 1.10 (p=0.26) | weight of a: 1.04 (should be 1; LR p = 0.55; logL(U) − logL(g∘h only) = +179.1) |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 0.495 | 0.503 | -0.69 (z) | 0.763 / 0.786 | 0.93 (p=0.33) | weight of a: 0.99 (should be 1; LR p = 0.82; logL(U) − logL(g∘h only) = +524.4) |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | bope | O | 1000 | 0.514 | 0.517 | -0.64 (z) | 0.967 / 0.963 | 1.14 (p=0.32) | weight of a: -0.07 (should be 0; LR p = 0.36; logL(g) − logL(g + a) = +221.1) |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | bope_then_pick | D | 500 | 0.528 | 0.503 | +1.21 (z) | 0.630 / 0.633 | 1.18 (p=0.25) | weight of a: 0.90 (should be 1; LR p = 0.3; logL(U) − logL(g∘h only) = +75.1) |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | bope_then_pick | O | 500 | 0.522 | 0.529 | -0.80 (MC) | 0.952 / 0.947 | 1.14 (p=0.38) | weight of a: -0.04 (should be 0; LR p = 0.65; logL(g) − logL(g + a) = +140.1) |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | ours_v2_beta1 | D | 947 | 0.492 | 0.507 | -1.14 (z) | 0.743 / 0.749 | 0.96 (p=0.57) | weight of a: 0.96 (should be 1; LR p = 0.44; logL(U) − logL(g∘h only) = +254.1) |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | ours_v2_beta1 | O | 53 | 0.642 | 0.624 | +0.62 (MC) | 0.943 / 0.939 | 1.49 (p=0.44) | weight of a: 0.13 (should be 0; LR p = 0.64; logL(g) − logL(g + a) = +12.1) |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | ours_v3 | D | 904 | 0.518 | 0.521 | -0.27 (z) | 0.754 / 0.754 | 0.93 (p=0.36) | weight of a: 1.06 (should be 1; LR p = 0.064; logL(U) − logL(g∘h only) = +489.6) |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | ours_v3 | O | 96 | 0.750 | 0.735 | +0.73 (MC) | 0.969 / 0.945 | 1.75 (p=0.1) | weight of a: -0.16 (should be 0; LR p = 0.24; logL(g) − logL(g + a) = +131.1) |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | ours_v3_knownS | D | 903 | 0.514 | 0.511 | +0.23 (z) | 0.698 / 0.693 | 0.96 (p=0.68) | weight of a: 1.06 (should be 1; LR p = 0.21; logL(U) − logL(g∘h only) = +264.0) |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | ours_v3_knownS | O | 97 | 0.670 | 0.666 | +0.21 (MC) | 0.969 / 0.946 | 1.45 (p=0.23) | weight of a: -0.10 (should be 0; LR p = 0.43; logL(g) − logL(g + a) = +133.5) |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | ours_v3_sparse | D | 890 | 0.519 | 0.508 | +0.83 (z) | 0.736 / 0.739 | 1.03 (p=0.75) | weight of a: 1.03 (should be 1; LR p = 0.51; logL(U) − logL(g∘h only) = +361.1) |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | ours_v3_sparse | O | 110 | 0.673 | 0.668 | +0.20 (MC) | 0.955 / 0.934 | 1.69 (p=0.073) | weight of a: -0.01 (should be 0; LR p = 0.93; logL(g) − logL(g + a) = +152.6) |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.510 | 0.510 | +0.01 (z) | 0.753 / 0.744 | 1.11 (p=0.15) | weight of a: 1.10 (should be 1; LR p = 0.048; logL(U) − logL(g∘h only) = +284.3) |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | pbo_v3 | D | 1000 | 0.528 | 0.512 | +1.28 (z) | 0.752 / 0.757 | 0.96 (p=0.59) | weight of a: 0.98 (should be 1; LR p = 0.56; logL(U) − logL(g∘h only) = +363.6) |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 0.505 | 0.508 | -0.22 (z) | 0.756 / 0.750 | 1.11 (p=0.16) | weight of a: 1.00 (should be 1; LR p = 0.98; logL(U) − logL(g∘h only) = +276.5) |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 0.518 | 0.511 | +0.57 (z) | 0.754 / 0.740 | 1.15 (p=0.059) | weight of a: 0.96 (should be 1; LR p = 0.5; logL(U) − logL(g∘h only) = +254.8) |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 0.496 | 0.497 | -0.08 (z) | 0.763 / 0.763 | 0.91 (p=0.22) | weight of a: 0.94 (should be 1; LR p = 0.14; logL(U) − logL(g∘h only) = +362.8) |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 0.492 | 0.498 | -0.45 (z) | 0.706 / 0.712 | 0.94 (p=0.5) | weight of a: 1.00 (should be 1; LR p = 0.99; logL(U) − logL(g∘h only) = +206.2) |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 0.483 | 0.479 | +0.30 (z) | 0.752 / 0.765 | 0.95 (p=0.48) | weight of a: 0.98 (should be 1; LR p = 0.53; logL(U) − logL(g∘h only) = +526.3) |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | bope | O | 1000 | 0.512 | 0.511 | +0.25 (MC) | 0.985 / 0.984 | 1.09 (p=0.59) | weight of a: -0.00 (should be 0; LR p = 0.94; logL(g) − logL(g + a) = +519.2) |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | bope_then_pick | D | 500 | 0.512 | 0.476 | +1.90 (z) | 0.698 / 0.701 | 1.13 (p=0.34) | weight of a: 1.00 (should be 1; LR p = 0.96; logL(U) − logL(g∘h only) = +291.6) |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | bope_then_pick | O | 500 | 0.494 | 0.496 | -0.34 (MC) | 0.986 / 0.980 | 1.14 (p=0.44) | weight of a: -0.04 (should be 0; LR p = 0.57; logL(g) − logL(g + a) = +312.0) |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v2_beta1 | D | 982 | 0.499 | 0.499 | +0.03 (z) | 0.697 / 0.697 | 0.99 (p=0.9) | weight of a: 0.98 (should be 1; LR p = 0.41; logL(U) − logL(g∘h only) = +526.5) |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v2_beta1 | O | 18 | 0.444 | 0.397 | +0.81 (MC) | 0.944 / 0.907 | 5.18 (p=0.17) | weight of a: 0.28 (should be 0; LR p = 0.46; logL(g) − logL(g + a) = +12.0) |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v3 | D | 889 | 0.502 | 0.489 | +0.91 (z) | 0.677 / 0.686 | 1.04 (p=0.74) | weight of a: 0.96 (should be 1; LR p = 0.22; logL(U) − logL(g∘h only) = +567.6) |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v3 | O | 111 | 0.559 | 0.573 | -0.84 (MC) | 0.973 / 0.957 | 1.52 (p=0.22) | weight of a: -0.03 (should be 0; LR p = 0.74; logL(g) − logL(g + a) = +301.3) |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v3_knownS | D | 876 | 0.513 | 0.500 | +0.86 (z) | 0.699 / 0.695 | 1.12 (p=0.25) | weight of a: 1.07 (should be 1; LR p = 0.018; logL(U) − logL(g∘h only) = +645.6) |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v3_knownS | O | 124 | 0.565 | 0.563 | +0.07 (MC) | 0.984 / 0.954 | 2.73 (p=0.014) | weight of a: -0.08 (should be 0; LR p = 0.42; logL(g) − logL(g + a) = +309.5) |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v3_sparse | D | 863 | 0.510 | 0.511 | -0.10 (z) | 0.724 / 0.722 | 1.00 (p=0.97) | weight of a: 0.97 (should be 1; LR p = 0.3; logL(U) − logL(g∘h only) = +491.3) |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v3_sparse | O | 137 | 0.577 | 0.590 | -0.79 (MC) | 0.956 / 0.946 | 1.28 (p=0.31) | weight of a: -0.02 (should be 0; LR p = 0.83; logL(g) − logL(g + a) = +341.0) |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.515 | 0.510 | +0.37 (z) | 0.738 / 0.732 | 1.01 (p=0.94) | weight of a: 1.02 (should be 1; LR p = 0.43; logL(U) − logL(g∘h only) = +734.3) |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_v3 | D | 1000 | 0.488 | 0.483 | +0.38 (z) | 0.693 / 0.725 | 0.98 (p=0.84) | weight of a: 0.98 (should be 1; LR p = 0.33; logL(U) − logL(g∘h only) = +727.2) |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 0.495 | 0.489 | +0.47 (z) | 0.698 / 0.708 | 0.96 (p=0.62) | weight of a: 1.01 (should be 1; LR p = 0.66; logL(U) − logL(g∘h only) = +639.8) |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 0.506 | 0.495 | +0.80 (z) | 0.708 / 0.721 | 0.99 (p=0.91) | weight of a: 0.97 (should be 1; LR p = 0.31; logL(U) − logL(g∘h only) = +545.6) |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 0.490 | 0.498 | -0.57 (z) | 0.690 / 0.694 | 1.00 (p=0.97) | weight of a: 1.00 (should be 1; LR p = 0.95; logL(U) − logL(g∘h only) = +650.4) |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 0.492 | 0.486 | +0.44 (z) | 0.693 / 0.683 | 1.06 (p=0.56) | weight of a: 0.98 (should be 1; LR p = 0.37; logL(U) − logL(g∘h only) = +622.0) |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 0.498 | 0.495 | +0.25 (z) | 0.685 / 0.697 | 0.93 (p=0.44) | weight of a: 0.99 (should be 1; LR p = 0.79; logL(U) − logL(g∘h only) = +532.7) |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | bope | O | 1000 | 0.475 | 0.476 | -0.36 (MC) | 0.988 / 0.984 | 1.19 (p=0.28) | weight of a: 0.06 (should be 0; LR p = 0.29; logL(g) − logL(g + a) = +154.7) |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | bope_then_pick | D | 500 | 0.514 | 0.501 | +0.60 (z) | 0.558 / 0.573 | 0.99 (p=0.94) | weight of a: 0.96 (should be 1; LR p = 0.84; logL(U) − logL(g∘h only) = +12.3) |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | bope_then_pick | O | 500 | 0.472 | 0.474 | -0.31 (MC) | 0.984 / 0.976 | 1.52 (p=0.039) | weight of a: 0.04 (should be 0; LR p = 0.57; logL(g) − logL(g + a) = +97.7) |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | ours_v2_beta1 | D | 813 | 0.531 | 0.514 | +1.23 (z) | 0.749 / 0.732 | 1.18 (p=0.082) | weight of a: 1.12 (should be 1; LR p = 0.13; logL(U) − logL(g∘h only) = +138.7) |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | ours_v2_beta1 | O | 187 | 0.578 | 0.564 | +1.30 (MC) | 0.973 / 0.974 | 1.22 (p=0.45) | weight of a: 0.04 (should be 0; LR p = 0.6; logL(g) − logL(g + a) = +72.2) |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | ours_v3 | D | 907 | 0.530 | 0.521 | +0.70 (z) | 0.763 / 0.765 | 0.88 (p=0.13) | weight of a: 1.02 (should be 1; LR p = 0.58; logL(U) − logL(g∘h only) = +463.0) |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | ours_v3 | O | 93 | 0.613 | 0.644 | -1.52 (MC) | 0.978 / 0.943 | 4.07 (p=0.012) | weight of a: -0.09 (should be 0; LR p = 0.3; logL(g) − logL(g + a) = +85.3) |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | ours_v3_knownS | D | 906 | 0.523 | 0.510 | +0.91 (z) | 0.692 / 0.706 | 0.90 (p=0.28) | weight of a: 0.88 (should be 1; LR p = 0.046; logL(U) − logL(g∘h only) = +193.7) |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | ours_v3_knownS | O | 94 | 0.574 | 0.619 | -2.17 (MC) | 0.968 / 0.940 | 1.84 (p=0.17) | weight of a: -0.14 (should be 0; LR p = 0.13; logL(g) − logL(g + a) = +102.3) |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | ours_v3_sparse | D | 891 | 0.519 | 0.515 | +0.30 (z) | 0.824 / 0.809 | 1.03 (p=0.73) | weight of a: 1.07 (should be 1; LR p = 0.11; logL(U) − logL(g∘h only) = +295.5) |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | ours_v3_sparse | O | 109 | 0.596 | 0.605 | -0.40 (MC) | 0.945 / 0.933 | 1.72 (p=0.14) | weight of a: -0.16 (should be 0; LR p = 0.075; logL(g) − logL(g + a) = +100.1) |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.537 | 0.541 | -0.33 (z) | 0.760 / 0.761 | 0.93 (p=0.36) | weight of a: 0.94 (should be 1; LR p = 0.41; logL(U) − logL(g∘h only) = +216.1) |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | pbo_v3 | D | 1000 | 0.533 | 0.531 | +0.14 (z) | 0.753 / 0.780 | 0.88 (p=0.097) | weight of a: 0.96 (should be 1; LR p = 0.53; logL(U) − logL(g∘h only) = +264.2) |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 0.521 | 0.516 | +0.45 (z) | 0.747 / 0.769 | 0.90 (p=0.18) | weight of a: 0.97 (should be 1; LR p = 0.74; logL(U) − logL(g∘h only) = +188.3) |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 0.501 | 0.500 | +0.08 (z) | 0.751 / 0.751 | 0.99 (p=0.86) | weight of a: 1.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +246.8) |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 0.532 | 0.523 | +0.74 (z) | 0.770 / 0.775 | 1.02 (p=0.85) | weight of a: 1.05 (should be 1; LR p = 0.26; logL(U) − logL(g∘h only) = +348.9) |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 0.480 | 0.489 | -0.72 (z) | 0.733 / 0.743 | 0.94 (p=0.46) | weight of a: 0.97 (should be 1; LR p = 0.63; logL(U) − logL(g∘h only) = +600.8) |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 0.501 | 0.493 | +0.74 (z) | 0.824 / 0.830 | 1.05 (p=0.6) | weight of a: 0.99 (should be 1; LR p = 0.9; logL(U) − logL(g∘h only) = +426.9) |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | bope | O | 1000 | 0.486 | 0.487 | -0.41 (MC) | 0.992 / 0.988 | 1.34 (p=0.091) | weight of a: -0.07 (should be 0; LR p = 0.27; logL(g) − logL(g + a) = +153.9) |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | bope_then_pick | D | 500 | 0.512 | 0.506 | +0.29 (z) | 0.656 / 0.622 | 1.11 (p=0.53) | weight of a: 1.06 (should be 1; LR p = 0.72; logL(U) − logL(g∘h only) = +84.8) |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | bope_then_pick | O | 500 | 0.478 | 0.478 | +0.02 (MC) | 0.986 / 0.979 | 1.29 (p=0.17) | weight of a: -0.07 (should be 0; LR p = 0.35; logL(g) − logL(g + a) = +128.7) |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | ours_v2_beta1 | D | 884 | 0.509 | 0.505 | +0.29 (z) | 0.771 / 0.760 | 0.99 (p=0.92) | weight of a: 0.91 (should be 1; LR p = 0.13; logL(U) − logL(g∘h only) = +216.5) |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | ours_v2_beta1 | O | 116 | 0.569 | 0.568 | +0.05 (MC) | 0.983 / 0.966 | 2.09 (p=0.089) | weight of a: -0.02 (should be 0; LR p = 0.8; logL(g) − logL(g + a) = +55.5) |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | ours_v3 | D | 895 | 0.520 | 0.516 | +0.28 (z) | 0.790 / 0.782 | 1.08 (p=0.37) | weight of a: 1.00 (should be 1; LR p = 0.96; logL(U) − logL(g∘h only) = +493.9) |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | ours_v3 | O | 105 | 0.638 | 0.640 | -0.11 (MC) | 0.962 / 0.958 | 1.24 (p=0.54) | weight of a: 0.03 (should be 0; LR p = 0.71; logL(g) − logL(g + a) = +79.1) |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | ours_v3_knownS | D | 888 | 0.502 | 0.495 | +0.51 (z) | 0.678 / 0.678 | 1.06 (p=0.56) | weight of a: 1.11 (should be 1; LR p = 0.06; logL(U) − logL(g∘h only) = +266.0) |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | ours_v3_knownS | O | 112 | 0.634 | 0.635 | -0.05 (MC) | 0.946 / 0.949 | 1.09 (p=0.78) | weight of a: 0.07 (should be 0; LR p = 0.41; logL(g) − logL(g + a) = +64.3) |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | ours_v3_sparse | D | 887 | 0.510 | 0.502 | +0.57 (z) | 0.711 / 0.738 | 1.02 (p=0.82) | weight of a: 0.98 (should be 1; LR p = 0.62; logL(U) − logL(g∘h only) = +310.8) |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | ours_v3_sparse | O | 113 | 0.602 | 0.618 | -1.00 (MC) | 0.956 / 0.958 | 1.06 (p=0.85) | weight of a: 0.03 (should be 0; LR p = 0.71; logL(g) − logL(g + a) = +90.4) |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.562 | 0.553 | +0.73 (z) | 0.764 / 0.777 | 0.98 (p=0.84) | weight of a: 1.04 (should be 1; LR p = 0.54; logL(U) − logL(g∘h only) = +298.7) |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | pbo_v3 | D | 1000 | 0.532 | 0.530 | +0.13 (z) | 0.760 / 0.782 | 0.92 (p=0.3) | weight of a: 0.91 (should be 1; LR p = 0.087; logL(U) − logL(g∘h only) = +263.7) |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 0.520 | 0.514 | +0.47 (z) | 0.782 / 0.784 | 0.94 (p=0.43) | weight of a: 1.05 (should be 1; LR p = 0.33; logL(U) − logL(g∘h only) = +261.1) |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 0.511 | 0.506 | +0.41 (z) | 0.807 / 0.775 | 1.16 (p=0.058) | weight of a: 1.04 (should be 1; LR p = 0.58; logL(U) − logL(g∘h only) = +275.7) |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 0.525 | 0.518 | +0.62 (z) | 0.771 / 0.777 | 1.07 (p=0.39) | weight of a: 0.93 (should be 1; LR p = 0.07; logL(U) − logL(g∘h only) = +385.9) |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 0.507 | 0.504 | +0.26 (z) | 0.723 / 0.718 | 1.09 (p=0.38) | weight of a: 1.00 (should be 1; LR p = 0.98; logL(U) − logL(g∘h only) = +271.3) |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 0.473 | 0.492 | -1.64 (z) | 0.789 / 0.792 | 0.99 (p=0.92) | weight of a: 0.99 (should be 1; LR p = 0.86; logL(U) − logL(g∘h only) = +334.5) |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | bope | O | 1000 | 0.509 | 0.510 | -0.34 (MC) | 0.978 / 0.980 | 0.92 (p=0.54) | weight of a: 0.00 (should be 0; LR p = 0.96; logL(g) − logL(g + a) = +298.6) |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | bope_then_pick | D | 500 | 0.540 | 0.523 | +0.88 (z) | 0.724 / 0.716 | 1.02 (p=0.83) | weight of a: 1.00 (should be 1; LR p = 0.97; logL(U) − logL(g∘h only) = +74.5) |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | bope_then_pick | O | 500 | 0.484 | 0.492 | -1.26 (MC) | 0.972 / 0.976 | 0.96 (p=0.79) | weight of a: 0.01 (should be 0; LR p = 0.85; logL(g) − logL(g + a) = +187.5) |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | ours_v2_beta1 | D | 932 | 0.536 | 0.531 | +0.45 (z) | 0.748 / 0.745 | 1.03 (p=0.78) | weight of a: 0.96 (should be 1; LR p = 0.4; logL(U) − logL(g∘h only) = +229.3) |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | ours_v2_beta1 | O | 68 | 0.500 | 0.478 | +1.37 (MC) | 0.985 / 0.975 | 3.29 (p=0.2) | weight of a: 0.10 (should be 0; LR p = 0.51; logL(g) − logL(g + a) = +29.5) |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | ours_v3 | D | 890 | 0.551 | 0.536 | +1.15 (z) | 0.796 / 0.767 | 1.14 (p=0.15) | weight of a: 1.01 (should be 1; LR p = 0.83; logL(U) − logL(g∘h only) = +391.5) |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | ours_v3 | O | 110 | 0.664 | 0.660 | +0.25 (MC) | 0.945 / 0.964 | 1.00 (p=0.99) | weight of a: -0.02 (should be 0; LR p = 0.81; logL(g) − logL(g + a) = +79.0) |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | ours_v3_knownS | D | 888 | 0.518 | 0.503 | +1.03 (z) | 0.685 / 0.691 | 1.10 (p=0.38) | weight of a: 1.00 (should be 1; LR p = 0.95; logL(U) − logL(g∘h only) = +244.0) |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | ours_v3_knownS | O | 112 | 0.661 | 0.661 | +0.00 (MC) | 0.955 / 0.959 | 1.30 (p=0.48) | weight of a: 0.02 (should be 0; LR p = 0.73; logL(g) − logL(g + a) = +78.2) |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | ours_v3_sparse | D | 880 | 0.520 | 0.516 | +0.34 (z) | 0.757 / 0.735 | 1.20 (p=0.068) | weight of a: 1.06 (should be 1; LR p = 0.34; logL(U) − logL(g∘h only) = +242.4) |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | ours_v3_sparse | O | 120 | 0.692 | 0.686 | +0.34 (MC) | 0.950 / 0.951 | 0.88 (p=0.62) | weight of a: 0.03 (should be 0; LR p = 0.64; logL(g) − logL(g + a) = +80.1) |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.520 | 0.519 | +0.07 (z) | 0.777 / 0.764 | 1.07 (p=0.43) | weight of a: 0.99 (should be 1; LR p = 0.86; logL(U) − logL(g∘h only) = +327.1) |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | pbo_v3 | D | 1000 | 0.493 | 0.495 | -0.17 (z) | 0.764 / 0.761 | 1.13 (p=0.14) | weight of a: 1.05 (should be 1; LR p = 0.38; logL(U) − logL(g∘h only) = +321.7) |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 0.509 | 0.508 | +0.05 (z) | 0.738 / 0.760 | 0.91 (p=0.25) | weight of a: 0.90 (should be 1; LR p = 0.043; logL(U) − logL(g∘h only) = +226.0) |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 0.509 | 0.506 | +0.22 (z) | 0.767 / 0.752 | 1.12 (p=0.19) | weight of a: 1.01 (should be 1; LR p = 0.92; logL(U) − logL(g∘h only) = +270.7) |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 0.497 | 0.501 | -0.34 (z) | 0.763 / 0.778 | 0.92 (p=0.28) | weight of a: 0.94 (should be 1; LR p = 0.29; logL(U) − logL(g∘h only) = +338.0) |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 0.520 | 0.510 | +0.79 (z) | 0.750 / 0.745 | 0.95 (p=0.57) | weight of a: 1.04 (should be 1; LR p = 0.47; logL(U) − logL(g∘h only) = +290.8) |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 0.506 | 0.511 | -0.38 (z) | 0.766 / 0.767 | 1.04 (p=0.64) | weight of a: 1.04 (should be 1; LR p = 0.42; logL(U) − logL(g∘h only) = +299.0) |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | bope | O | 1000 | 0.499 | 0.498 | +0.44 (MC) | 0.988 / 0.988 | 0.99 (p=0.93) | weight of a: 0.02 (should be 0; LR p = 0.73; logL(g) − logL(g + a) = +168.8) |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | bope_then_pick | D | 500 | 0.494 | 0.480 | +0.71 (z) | 0.646 / 0.665 | 0.95 (p=0.72) | weight of a: 0.98 (should be 1; LR p = 0.7; logL(U) − logL(g∘h only) = +186.3) |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | bope_then_pick | O | 500 | 0.478 | 0.474 | +0.69 (MC) | 0.980 / 0.983 | 0.99 (p=0.95) | weight of a: 0.05 (should be 0; LR p = 0.45; logL(g) − logL(g + a) = +138.2) |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v2_beta1 | D | 962 | 0.535 | 0.527 | +0.65 (z) | 0.711 / 0.726 | 0.98 (p=0.85) | weight of a: 1.06 (should be 1; LR p = 0.28; logL(U) − logL(g∘h only) = +268.5) |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v2_beta1 | O | 38 | 0.763 | 0.749 | +0.88 (MC) | 0.974 / 0.988 | 0.86 (p=0.84) | weight of a: -0.44 (should be 0; LR p = 0.12; logL(g) − logL(g + a) = +15.8) |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v3 | D | 888 | 0.546 | 0.536 | +0.73 (z) | 0.723 / 0.742 | 1.01 (p=0.91) | weight of a: 1.02 (should be 1; LR p = 0.63; logL(U) − logL(g∘h only) = +354.4) |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v3 | O | 112 | 0.607 | 0.626 | -1.15 (MC) | 0.946 / 0.954 | 1.02 (p=0.95) | weight of a: 0.02 (should be 0; LR p = 0.7; logL(g) − logL(g + a) = +72.8) |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v3_knownS | D | 887 | 0.519 | 0.504 | +1.01 (z) | 0.707 / 0.692 | 1.11 (p=0.32) | weight of a: 0.97 (should be 1; LR p = 0.56; logL(U) − logL(g∘h only) = +259.2) |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v3_knownS | O | 113 | 0.611 | 0.603 | +0.42 (MC) | 0.938 / 0.951 | 0.84 (p=0.58) | weight of a: 0.05 (should be 0; LR p = 0.44; logL(g) − logL(g + a) = +73.7) |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v3_sparse | D | 879 | 0.512 | 0.500 | +0.81 (z) | 0.662 / 0.663 | 1.20 (p=0.12) | weight of a: 1.02 (should be 1; LR p = 0.79; logL(U) − logL(g∘h only) = +215.5) |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v3_sparse | O | 121 | 0.620 | 0.624 | -0.28 (MC) | 0.942 / 0.954 | 0.87 (p=0.63) | weight of a: 0.04 (should be 0; LR p = 0.51; logL(g) − logL(g + a) = +77.6) |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.525 | 0.518 | +0.51 (z) | 0.730 / 0.722 | 1.25 (p=0.019) | weight of a: 0.99 (should be 1; LR p = 0.79; logL(U) − logL(g∘h only) = +268.7) |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_v3 | D | 1000 | 0.503 | 0.510 | -0.51 (z) | 0.725 / 0.729 | 1.02 (p=0.84) | weight of a: 0.97 (should be 1; LR p = 0.5; logL(U) − logL(g∘h only) = +327.8) |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 0.533 | 0.526 | +0.53 (z) | 0.709 / 0.716 | 0.96 (p=0.66) | weight of a: 0.94 (should be 1; LR p = 0.19; logL(U) − logL(g∘h only) = +244.7) |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 0.526 | 0.522 | +0.33 (z) | 0.742 / 0.740 | 0.96 (p=0.66) | weight of a: 1.02 (should be 1; LR p = 0.76; logL(U) − logL(g∘h only) = +317.6) |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 0.520 | 0.505 | +1.18 (z) | 0.751 / 0.742 | 1.11 (p=0.31) | weight of a: 1.07 (should be 1; LR p = 0.11; logL(U) − logL(g∘h only) = +387.1) |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 0.505 | 0.503 | +0.18 (z) | 0.703 / 0.713 | 0.89 (p=0.22) | weight of a: 0.98 (should be 1; LR p = 0.66; logL(U) − logL(g∘h only) = +281.4) |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 0.523 | 0.508 | +1.32 (z) | 0.780 / 0.777 | 1.00 (p=0.99) | weight of a: 0.97 (should be 1; LR p = 0.55; logL(U) − logL(g∘h only) = +260.3) |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | bope | O | 1000 | 0.503 | 0.502 | +0.22 (z) | 0.941 / 0.938 | 1.08 (p=0.51) | weight of a: 0.02 (should be 0; LR p = 0.22; logL(g) − logL(g + a) = +1019.7) |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | bope_then_pick | D | 500 | 0.510 | 0.454 | +3.55 (z) | 0.814 / 0.808 | 0.99 (p=0.95) | weight of a: 0.94 (should be 1; LR p = 0.58; logL(U) − logL(g∘h only) = +213.5) |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | bope_then_pick | O | 500 | 0.508 | 0.514 | -0.60 (z) | 0.926 / 0.913 | 1.16 (p=0.32) | weight of a: 0.02 (should be 0; LR p = 0.39; logL(g) − logL(g + a) = +546.0) |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | ours_v2_beta1 | D | 883 | 0.538 | 0.533 | +0.39 (z) | 0.752 / 0.772 | 1.04 (p=0.69) | weight of a: 0.97 (should be 1; LR p = 0.69; logL(U) − logL(g∘h only) = +307.0) |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | ours_v2_beta1 | O | 117 | 0.675 | 0.681 | -0.29 (MC) | 0.915 / 0.940 | 0.91 (p=0.65) | weight of a: -0.08 (should be 0; LR p = 0.099; logL(g) − logL(g + a) = +255.2) |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | ours_v3 | D | 832 | 0.483 | 0.489 | -0.46 (z) | 0.806 / 0.811 | 1.01 (p=0.87) | weight of a: 1.00 (should be 1; LR p = 0.92; logL(U) − logL(g∘h only) = +627.6) |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | ours_v3 | O | 168 | 0.440 | 0.456 | -0.86 (MC) | 0.952 / 0.918 | 1.80 (p=0.022) | weight of a: -0.01 (should be 0; LR p = 0.81; logL(g) − logL(g + a) = +420.0) |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | ours_v3_knownS | D | 760 | 0.503 | 0.491 | +0.77 (z) | 0.732 / 0.737 | 1.01 (p=0.95) | weight of a: 1.01 (should be 1; LR p = 0.9; logL(U) − logL(g∘h only) = +226.3) |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | ours_v3_knownS | O | 240 | 0.504 | 0.515 | -0.55 (MC) | 0.863 / 0.860 | 1.05 (p=0.77) | weight of a: -0.01 (should be 0; LR p = 0.6; logL(g) − logL(g + a) = +483.6) |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | ours_v3_sparse | D | 797 | 0.498 | 0.473 | +2.19 (z) | 0.832 / 0.837 | 1.02 (p=0.8) | weight of a: 1.01 (should be 1; LR p = 0.82; logL(U) − logL(g∘h only) = +485.4) |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | ours_v3_sparse | O | 203 | 0.493 | 0.514 | -1.09 (MC) | 0.926 / 0.892 | 1.36 (p=0.092) | weight of a: -0.00 (should be 0; LR p = 0.87; logL(g) − logL(g + a) = +510.9) |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.531 | 0.537 | -0.52 (z) | 0.773 / 0.766 | 1.12 (p=0.21) | weight of a: 1.11 (should be 1; LR p = 0.18; logL(U) − logL(g∘h only) = +340.0) |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | pbo_v3 | D | 1000 | 0.540 | 0.527 | +1.06 (z) | 0.761 / 0.774 | 0.92 (p=0.34) | weight of a: 0.97 (should be 1; LR p = 0.72; logL(U) − logL(g∘h only) = +344.0) |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 0.493 | 0.500 | -0.55 (z) | 0.740 / 0.757 | 1.02 (p=0.84) | weight of a: 1.02 (should be 1; LR p = 0.8; logL(U) − logL(g∘h only) = +276.8) |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 0.522 | 0.518 | +0.34 (z) | 0.760 / 0.777 | 0.94 (p=0.47) | weight of a: 1.04 (should be 1; LR p = 0.63; logL(U) − logL(g∘h only) = +328.2) |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 0.502 | 0.505 | -0.29 (z) | 0.785 / 0.792 | 0.98 (p=0.84) | weight of a: 1.13 (should be 1; LR p = 0.068; logL(U) − logL(g∘h only) = +443.8) |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 0.508 | 0.493 | +1.23 (z) | 0.789 / 0.776 | 1.06 (p=0.5) | weight of a: 1.04 (should be 1; LR p = 0.45; logL(U) − logL(g∘h only) = +391.5) |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 0.509 | 0.493 | +1.82 (z) | 0.889 / 0.887 | 1.01 (p=0.87) | weight of a: 1.07 (should be 1; LR p = 0.18; logL(U) − logL(g∘h only) = +502.6) |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | bope | O | 1000 | 0.502 | 0.505 | -0.40 (z) | 0.935 / 0.937 | 0.99 (p=0.91) | weight of a: -0.05 (should be 0; LR p = 0.0088; logL(g) − logL(g + a) = +1002.7) |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | bope_then_pick | D | 500 | 0.510 | 0.506 | +0.22 (z) | 0.748 / 0.746 | 0.98 (p=0.86) | weight of a: 0.95 (should be 1; LR p = 0.57; logL(U) − logL(g∘h only) = +109.5) |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | bope_then_pick | O | 500 | 0.518 | 0.515 | +0.29 (z) | 0.916 / 0.920 | 1.00 (p=0.98) | weight of a: -0.05 (should be 0; LR p = 0.015; logL(g) − logL(g + a) = +640.3) |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | ours_v2_beta1 | D | 954 | 0.522 | 0.531 | -0.74 (z) | 0.742 / 0.769 | 0.84 (p=0.038) | weight of a: 0.99 (should be 1; LR p = 0.87; logL(U) − logL(g∘h only) = +394.6) |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | ours_v2_beta1 | O | 46 | 0.630 | 0.639 | -0.47 (MC) | 0.978 / 0.981 | 0.95 (p=0.91) | weight of a: 0.05 (should be 0; LR p = 0.8; logL(g) − logL(g + a) = +51.7) |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | ours_v3 | D | 769 | 0.510 | 0.519 | -0.75 (z) | 0.806 / 0.805 | 1.00 (p=0.98) | weight of a: 1.14 (should be 1; LR p = 0.038; logL(U) − logL(g∘h only) = +460.0) |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | ours_v3 | O | 231 | 0.502 | 0.528 | -1.41 (MC) | 0.870 / 0.891 | 0.97 (p=0.84) | weight of a: 0.03 (should be 0; LR p = 0.18; logL(g) − logL(g + a) = +529.0) |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | ours_v3_knownS | D | 754 | 0.508 | 0.506 | +0.15 (z) | 0.706 / 0.711 | 1.05 (p=0.66) | weight of a: 1.07 (should be 1; LR p = 0.42; logL(U) − logL(g∘h only) = +219.9) |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | ours_v3_knownS | O | 246 | 0.447 | 0.472 | -1.49 (MC) | 0.898 / 0.900 | 1.01 (p=0.96) | weight of a: 0.00 (should be 0; LR p = 0.93; logL(g) − logL(g + a) = +588.9) |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | ours_v3_sparse | D | 747 | 0.497 | 0.491 | +0.46 (z) | 0.794 / 0.798 | 1.03 (p=0.72) | weight of a: 1.02 (should be 1; LR p = 0.83; logL(U) − logL(g∘h only) = +251.8) |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | ours_v3_sparse | O | 253 | 0.526 | 0.536 | -0.59 (MC) | 0.870 / 0.890 | 0.79 (p=0.094) | weight of a: 0.02 (should be 0; LR p = 0.44; logL(g) − logL(g + a) = +705.2) |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.527 | 0.525 | +0.20 (z) | 0.750 / 0.757 | 1.02 (p=0.81) | weight of a: 1.03 (should be 1; LR p = 0.58; logL(U) − logL(g∘h only) = +410.5) |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | pbo_v3 | D | 1000 | 0.522 | 0.512 | +0.86 (z) | 0.778 / 0.782 | 0.94 (p=0.48) | weight of a: 1.09 (should be 1; LR p = 0.2; logL(U) − logL(g∘h only) = +423.2) |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 0.527 | 0.522 | +0.39 (z) | 0.776 / 0.779 | 0.95 (p=0.55) | weight of a: 0.98 (should be 1; LR p = 0.78; logL(U) − logL(g∘h only) = +404.1) |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 0.505 | 0.504 | +0.11 (z) | 0.782 / 0.771 | 1.07 (p=0.38) | weight of a: 0.99 (should be 1; LR p = 0.9; logL(U) − logL(g∘h only) = +365.2) |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 0.533 | 0.522 | +0.93 (z) | 0.797 / 0.789 | 1.03 (p=0.68) | weight of a: 1.02 (should be 1; LR p = 0.71; logL(U) − logL(g∘h only) = +398.0) |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 0.517 | 0.504 | +1.07 (z) | 0.748 / 0.740 | 1.10 (p=0.33) | weight of a: 0.97 (should be 1; LR p = 0.59; logL(U) − logL(g∘h only) = +334.3) |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 0.481 | 0.481 | +0.02 (z) | 0.810 / 0.818 | 0.93 (p=0.38) | weight of a: 1.05 (should be 1; LR p = 0.44; logL(U) − logL(g∘h only) = +369.7) |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | bope | O | 1000 | 0.518 | 0.511 | +1.37 (z) | 0.954 / 0.962 | 0.96 (p=0.75) | weight of a: -0.00 (should be 0; LR p = 1; logL(g) − logL(g + a) = +988.5) |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | bope_then_pick | D | 500 | 0.496 | 0.479 | +0.92 (z) | 0.704 / 0.708 | 1.06 (p=0.57) | weight of a: 1.01 (should be 1; LR p = 0.85; logL(U) − logL(g∘h only) = +132.8) |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | bope_then_pick | O | 500 | 0.518 | 0.510 | +0.89 (MC) | 0.928 / 0.941 | 1.05 (p=0.72) | weight of a: -0.01 (should be 0; LR p = 0.59; logL(g) − logL(g + a) = +786.3) |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | ours_v2_beta1 | D | 887 | 0.512 | 0.519 | -0.60 (z) | 0.789 / 0.781 | 1.04 (p=0.64) | weight of a: 1.02 (should be 1; LR p = 0.82; logL(U) − logL(g∘h only) = +317.8) |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | ours_v2_beta1 | O | 113 | 0.664 | 0.675 | -0.90 (MC) | 0.973 / 0.977 | 0.96 (p=0.85) | weight of a: 0.14 (should be 0; LR p = 0.053; logL(g) − logL(g + a) = +150.9) |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | ours_v3 | D | 907 | 0.535 | 0.525 | +0.87 (z) | 0.821 / 0.818 | 1.03 (p=0.77) | weight of a: 0.99 (should be 1; LR p = 0.86; logL(U) − logL(g∘h only) = +854.5) |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | ours_v3 | O | 93 | 0.624 | 0.634 | -0.42 (MC) | 0.860 / 0.930 | 0.76 (p=0.18) | weight of a: -0.07 (should be 0; LR p = 0.13; logL(g) − logL(g + a) = +252.0) |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | ours_v3_knownS | D | 893 | 0.512 | 0.510 | +0.14 (z) | 0.666 / 0.713 | 0.77 (p=0.01) | weight of a: 0.91 (should be 1; LR p = 0.24; logL(U) − logL(g∘h only) = +317.1) |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | ours_v3_knownS | O | 107 | 0.598 | 0.599 | -0.03 (MC) | 0.869 / 0.897 | 0.88 (p=0.56) | weight of a: -0.06 (should be 0; LR p = 0.19; logL(g) − logL(g + a) = +215.5) |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | ours_v3_sparse | D | 884 | 0.559 | 0.550 | +0.83 (z) | 0.855 / 0.843 | 1.18 (p=0.076) | weight of a: 1.19 (should be 1; LR p = 0.0091; logL(U) − logL(g∘h only) = +353.5) |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | ours_v3_sparse | O | 116 | 0.560 | 0.581 | -0.88 (MC) | 0.905 / 0.903 | 0.82 (p=0.34) | weight of a: -0.00 (should be 0; LR p = 0.96; logL(g) − logL(g + a) = +172.6) |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.541 | 0.547 | -0.54 (z) | 0.805 / 0.792 | 1.00 (p=0.97) | weight of a: 1.08 (should be 1; LR p = 0.3; logL(U) − logL(g∘h only) = +389.2) |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | pbo_v3 | D | 1000 | 0.523 | 0.525 | -0.17 (z) | 0.790 / 0.792 | 0.92 (p=0.34) | weight of a: 1.04 (should be 1; LR p = 0.63; logL(U) − logL(g∘h only) = +389.1) |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 0.507 | 0.522 | -1.31 (z) | 0.786 / 0.789 | 0.98 (p=0.84) | weight of a: 0.93 (should be 1; LR p = 0.35; logL(U) − logL(g∘h only) = +268.8) |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 0.526 | 0.509 | +1.49 (z) | 0.773 / 0.783 | 1.02 (p=0.82) | weight of a: 0.95 (should be 1; LR p = 0.53; logL(U) − logL(g∘h only) = +329.0) |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 0.516 | 0.512 | +0.35 (z) | 0.813 / 0.813 | 0.97 (p=0.73) | weight of a: 0.98 (should be 1; LR p = 0.67; logL(U) − logL(g∘h only) = +555.8) |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 0.493 | 0.500 | -0.56 (z) | 0.785 / 0.770 | 0.97 (p=0.7) | weight of a: 1.05 (should be 1; LR p = 0.39; logL(U) − logL(g∘h only) = +406.6) |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 0.497 | 0.490 | +0.88 (z) | 0.898 / 0.895 | 1.05 (p=0.56) | weight of a: 1.01 (should be 1; LR p = 0.88; logL(U) − logL(g∘h only) = +647.7) |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | bope | O | 1000 | 0.520 | 0.515 | +0.81 (z) | 0.938 / 0.937 | 0.99 (p=0.94) | weight of a: 0.00 (should be 0; LR p = 0.89; logL(g) − logL(g + a) = +499.0) |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | bope_then_pick | D | 500 | 0.484 | 0.479 | +0.29 (z) | 0.764 / 0.778 | 0.90 (p=0.24) | weight of a: 0.90 (should be 1; LR p = 0.19; logL(U) − logL(g∘h only) = +186.4) |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | bope_then_pick | O | 500 | 0.516 | 0.524 | -0.80 (z) | 0.918 / 0.924 | 0.96 (p=0.79) | weight of a: 0.02 (should be 0; LR p = 0.52; logL(g) − logL(g + a) = +368.2) |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1 | D | 977 | 0.527 | 0.517 | +0.74 (z) | 0.714 / 0.690 | 1.22 (p=0.095) | weight of a: 1.00 (should be 1; LR p = 0.93; logL(U) − logL(g∘h only) = +387.2) |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1 | O | 23 | 0.609 | 0.664 | -0.95 (MC) | 0.957 / 0.888 | 1.32 (p=0.63) | weight of a: -0.07 (should be 0; LR p = 0.29; logL(g) − logL(g + a) = +96.8) |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v3 | D | 724 | 0.512 | 0.491 | +1.47 (z) | 0.735 / 0.735 | 0.98 (p=0.84) | weight of a: 1.01 (should be 1; LR p = 0.82; logL(U) − logL(g∘h only) = +405.0) |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v3 | O | 276 | 0.511 | 0.491 | +1.36 (MC) | 0.935 / 0.916 | 1.27 (p=0.12) | weight of a: -0.00 (should be 0; LR p = 0.8; logL(g) − logL(g + a) = +1035.5) |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v3_knownS | D | 724 | 0.512 | 0.491 | +1.47 (z) | 0.735 / 0.735 | 0.98 (p=0.84) | weight of a: 1.01 (should be 1; LR p = 0.82; logL(U) − logL(g∘h only) = +405.0) |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v3_knownS | O | 276 | 0.511 | 0.491 | +1.36 (MC) | 0.935 / 0.916 | 1.27 (p=0.12) | weight of a: -0.00 (should be 0; LR p = 0.8; logL(g) − logL(g + a) = +1035.5) |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v3_sparse | D | 688 | 0.517 | 0.511 | +0.43 (z) | 0.728 / 0.725 | 0.97 (p=0.82) | weight of a: 1.03 (should be 1; LR p = 0.49; logL(U) − logL(g∘h only) = +314.7) |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v3_sparse | O | 312 | 0.532 | 0.530 | +0.17 (MC) | 0.904 / 0.909 | 0.95 (p=0.73) | weight of a: -0.01 (should be 0; LR p = 0.55; logL(g) − logL(g + a) = +1091.1) |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.530 | 0.521 | +0.67 (z) | 0.700 / 0.700 | 1.10 (p=0.39) | weight of a: 0.96 (should be 1; LR p = 0.28; logL(U) − logL(g∘h only) = +433.3) |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v3 | D | 1000 | 0.510 | 0.499 | +0.85 (z) | 0.699 / 0.704 | 1.10 (p=0.4) | weight of a: 1.04 (should be 1; LR p = 0.41; logL(U) − logL(g∘h only) = +417.2) |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 0.504 | 0.506 | -0.15 (z) | 0.713 / 0.698 | 1.05 (p=0.67) | weight of a: 0.95 (should be 1; LR p = 0.25; logL(U) − logL(g∘h only) = +377.8) |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 0.523 | 0.513 | +0.74 (z) | 0.717 / 0.710 | 1.21 (p=0.1) | weight of a: 1.08 (should be 1; LR p = 0.13; logL(U) − logL(g∘h only) = +393.8) |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 0.526 | 0.512 | +1.06 (z) | 0.711 / 0.706 | 1.02 (p=0.89) | weight of a: 0.99 (should be 1; LR p = 0.73; logL(U) − logL(g∘h only) = +475.8) |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 0.526 | 0.512 | +1.06 (z) | 0.711 / 0.706 | 1.02 (p=0.89) | weight of a: 0.99 (should be 1; LR p = 0.73; logL(U) − logL(g∘h only) = +475.8) |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 0.517 | 0.503 | +1.12 (z) | 0.755 / 0.747 | 1.22 (p=0.1) | weight of a: 1.01 (should be 1; LR p = 0.86; logL(U) − logL(g∘h only) = +385.8) |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | bope | O | 1000 | 0.477 | 0.474 | +0.56 (z) | 0.953 / 0.952 | 1.08 (p=0.53) | weight of a: -0.04 (should be 0; LR p = 0.024; logL(g) − logL(g + a) = +1005.2) |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | bope_then_pick | D | 500 | 0.526 | 0.506 | +1.24 (z) | 0.796 / 0.794 | 0.95 (p=0.66) | weight of a: 1.02 (should be 1; LR p = 0.86; logL(U) − logL(g∘h only) = +177.6) |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | bope_then_pick | O | 500 | 0.464 | 0.462 | +0.15 (z) | 0.926 / 0.922 | 1.08 (p=0.56) | weight of a: -0.03 (should be 0; LR p = 0.06; logL(g) − logL(g + a) = +850.2) |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | ours_v2_beta1 | D | 900 | 0.512 | 0.515 | -0.24 (z) | 0.793 / 0.802 | 0.93 (p=0.41) | weight of a: 1.02 (should be 1; LR p = 0.74; logL(U) − logL(g∘h only) = +403.2) |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | ours_v2_beta1 | O | 100 | 0.680 | 0.699 | -1.13 (MC) | 0.960 / 0.965 | 0.83 (p=0.45) | weight of a: 0.01 (should be 0; LR p = 0.8; logL(g) − logL(g + a) = +222.5) |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | ours_v3 | D | 896 | 0.560 | 0.552 | +0.76 (z) | 0.842 / 0.840 | 0.96 (p=0.61) | weight of a: 1.01 (should be 1; LR p = 0.81; logL(U) − logL(g∘h only) = +805.7) |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | ours_v3 | O | 104 | 0.615 | 0.618 | -0.10 (MC) | 0.923 / 0.911 | 1.44 (p=0.16) | weight of a: 0.04 (should be 0; LR p = 0.19; logL(g) − logL(g + a) = +276.2) |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | ours_v3_knownS | D | 889 | 0.507 | 0.503 | +0.29 (z) | 0.726 / 0.704 | 1.13 (p=0.24) | weight of a: 0.96 (should be 1; LR p = 0.53; logL(U) − logL(g∘h only) = +277.4) |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | ours_v3_knownS | O | 111 | 0.559 | 0.591 | -1.29 (MC) | 0.856 / 0.900 | 0.86 (p=0.44) | weight of a: -0.04 (should be 0; LR p = 0.13; logL(g) − logL(g + a) = +341.0) |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | ours_v3_sparse | D | 871 | 0.525 | 0.521 | +0.38 (z) | 0.859 / 0.837 | 1.09 (p=0.38) | weight of a: 1.06 (should be 1; LR p = 0.36; logL(U) − logL(g∘h only) = +302.4) |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | ours_v3_sparse | O | 129 | 0.574 | 0.583 | -0.38 (MC) | 0.891 / 0.880 | 1.00 (p=0.99) | weight of a: -0.03 (should be 0; LR p = 0.2; logL(g) − logL(g + a) = +348.7) |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.527 | 0.528 | -0.08 (z) | 0.797 / 0.783 | 1.19 (p=0.044) | weight of a: 1.19 (should be 1; LR p = 0.012; logL(U) − logL(g∘h only) = +436.7) |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | pbo_v3 | D | 1000 | 0.517 | 0.520 | -0.23 (z) | 0.814 / 0.819 | 0.95 (p=0.49) | weight of a: 0.92 (should be 1; LR p = 0.23; logL(U) − logL(g∘h only) = +415.5) |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 0.526 | 0.508 | +1.67 (z) | 0.803 / 0.825 | 0.88 (p=0.086) | weight of a: 1.04 (should be 1; LR p = 0.52; logL(U) − logL(g∘h only) = +395.8) |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 0.515 | 0.504 | +0.92 (z) | 0.779 / 0.786 | 1.01 (p=0.91) | weight of a: 1.03 (should be 1; LR p = 0.73; logL(U) − logL(g∘h only) = +387.9) |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 0.519 | 0.512 | +0.67 (z) | 0.838 / 0.820 | 1.13 (p=0.14) | weight of a: 1.06 (should be 1; LR p = 0.34; logL(U) − logL(g∘h only) = +579.7) |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 0.513 | 0.509 | +0.35 (z) | 0.749 / 0.737 | 1.03 (p=0.78) | weight of a: 0.98 (should be 1; LR p = 0.73; logL(U) − logL(g∘h only) = +397.9) |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 0.511 | 0.512 | -0.08 (z) | 0.838 / 0.845 | 0.92 (p=0.31) | weight of a: 0.93 (should be 1; LR p = 0.13; logL(U) − logL(g∘h only) = +524.7) |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | bope | O | 1000 | 0.505 | 0.504 | +0.15 (z) | 0.967 / 0.961 | 1.13 (p=0.36) | weight of a: 0.00 (should be 0; LR p = 1; logL(g) − logL(g + a) = +620.1) |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | bope_then_pick | D | 500 | 0.510 | 0.499 | +0.55 (z) | 0.694 / 0.690 | 1.07 (p=0.56) | weight of a: 1.05 (should be 1; LR p = 0.62; logL(U) − logL(g∘h only) = +127.4) |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | bope_then_pick | O | 500 | 0.500 | 0.500 | -0.03 (MC) | 0.946 / 0.935 | 1.11 (p=0.42) | weight of a: 0.00 (should be 0; LR p = 0.97; logL(g) − logL(g + a) = +528.8) |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | ours_v2_beta1 | D | 924 | 0.523 | 0.529 | -0.53 (z) | 0.775 / 0.776 | 1.08 (p=0.39) | weight of a: 1.16 (should be 1; LR p = 0.01; logL(U) − logL(g∘h only) = +430.2) |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | ours_v2_beta1 | O | 76 | 0.724 | 0.719 | +0.24 (MC) | 0.961 / 0.961 | 0.95 (p=0.88) | weight of a: 0.10 (should be 0; LR p = 0.2; logL(g) − logL(g + a) = +56.8) |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | ours_v3 | D | 876 | 0.534 | 0.524 | +0.89 (z) | 0.785 / 0.813 | 0.96 (p=0.61) | weight of a: 1.06 (should be 1; LR p = 0.31; logL(U) − logL(g∘h only) = +658.2) |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | ours_v3 | O | 124 | 0.605 | 0.628 | -1.03 (MC) | 0.911 / 0.910 | 1.01 (p=0.95) | weight of a: 0.02 (should be 0; LR p = 0.52; logL(g) − logL(g + a) = +335.9) |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | ours_v3_knownS | D | 877 | 0.526 | 0.512 | +1.00 (z) | 0.753 / 0.740 | 1.07 (p=0.54) | weight of a: 1.05 (should be 1; LR p = 0.52; logL(U) − logL(g∘h only) = +308.1) |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | ours_v3_knownS | O | 123 | 0.610 | 0.619 | -0.42 (MC) | 0.927 / 0.915 | 0.90 (p=0.58) | weight of a: -0.01 (should be 0; LR p = 0.78; logL(g) − logL(g + a) = +339.9) |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | ours_v3_sparse | D | 863 | 0.501 | 0.500 | +0.04 (z) | 0.819 / 0.806 | 1.14 (p=0.23) | weight of a: 1.05 (should be 1; LR p = 0.53; logL(U) − logL(g∘h only) = +307.5) |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | ours_v3_sparse | O | 137 | 0.591 | 0.601 | -0.45 (MC) | 0.869 / 0.903 | 0.75 (p=0.084) | weight of a: -0.02 (should be 0; LR p = 0.37; logL(g) − logL(g + a) = +438.9) |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.532 | 0.519 | +1.11 (z) | 0.773 / 0.775 | 1.00 (p=1) | weight of a: 1.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +452.5) |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | pbo_v3 | D | 1000 | 0.544 | 0.539 | +0.47 (z) | 0.793 / 0.787 | 1.05 (p=0.57) | weight of a: 0.97 (should be 1; LR p = 0.63; logL(U) − logL(g∘h only) = +472.8) |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 0.546 | 0.525 | +1.80 (z) | 0.797 / 0.793 | 1.07 (p=0.41) | weight of a: 1.05 (should be 1; LR p = 0.37; logL(U) − logL(g∘h only) = +447.5) |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 0.489 | 0.484 | +0.40 (z) | 0.764 / 0.770 | 0.99 (p=0.88) | weight of a: 1.07 (should be 1; LR p = 0.29; logL(U) − logL(g∘h only) = +434.3) |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 0.499 | 0.509 | -0.91 (z) | 0.825 / 0.823 | 1.04 (p=0.62) | weight of a: 1.20 (should be 1; LR p = 0.0018; logL(U) − logL(g∘h only) = +623.8) |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 0.522 | 0.518 | +0.35 (z) | 0.727 / 0.730 | 1.12 (p=0.28) | weight of a: 1.08 (should be 1; LR p = 0.22; logL(U) − logL(g∘h only) = +405.2) |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 0.507 | 0.506 | +0.09 (z) | 0.766 / 0.776 | 1.01 (p=0.88) | weight of a: 1.08 (should be 1; LR p = 0.16; logL(U) − logL(g∘h only) = +444.8) |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | bope | O | 1000 | 0.498 | 0.494 | +0.69 (z) | 0.961 / 0.960 | 0.95 (p=0.67) | weight of a: -0.01 (should be 0; LR p = 0.65; logL(g) − logL(g + a) = +531.3) |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | bope_then_pick | D | 500 | 0.532 | 0.497 | +2.11 (z) | 0.822 / 0.797 | 1.16 (p=0.15) | weight of a: 1.08 (should be 1; LR p = 0.29; logL(U) − logL(g∘h only) = +260.0) |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | bope_then_pick | O | 500 | 0.518 | 0.517 | +0.15 (MC) | 0.932 / 0.936 | 0.90 (p=0.4) | weight of a: -0.01 (should be 0; LR p = 0.75; logL(g) − logL(g + a) = +482.6) |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1 | D | 974 | 0.523 | 0.514 | +0.68 (z) | 0.720 / 0.720 | 1.12 (p=0.29) | weight of a: 1.09 (should be 1; LR p = 0.13; logL(U) − logL(g∘h only) = +493.4) |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1 | O | 26 | 0.692 | 0.657 | +1.23 (MC) | 0.962 / 0.973 | 1.35 (p=0.66) | weight of a: 0.12 (should be 0; LR p = 0.53; logL(g) − logL(g + a) = +32.7) |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v3 | D | 860 | 0.521 | 0.513 | +0.64 (z) | 0.762 / 0.749 | 1.09 (p=0.46) | weight of a: 0.97 (should be 1; LR p = 0.64; logL(U) − logL(g∘h only) = +445.4) |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v3 | O | 140 | 0.636 | 0.646 | -0.54 (MC) | 0.921 / 0.926 | 0.92 (p=0.66) | weight of a: -0.00 (should be 0; LR p = 0.84; logL(g) − logL(g + a) = +518.5) |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v3_knownS | D | 854 | 0.512 | 0.503 | +0.63 (z) | 0.746 / 0.725 | 1.07 (p=0.54) | weight of a: 1.01 (should be 1; LR p = 0.85; logL(U) − logL(g∘h only) = +252.6) |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v3_knownS | O | 146 | 0.623 | 0.623 | +0.00 (MC) | 0.911 / 0.922 | 0.87 (p=0.43) | weight of a: 0.00 (should be 0; LR p = 0.98; logL(g) − logL(g + a) = +565.8) |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v3_sparse | D | 842 | 0.518 | 0.517 | +0.07 (z) | 0.796 / 0.791 | 0.99 (p=0.95) | weight of a: 1.05 (should be 1; LR p = 0.57; logL(U) − logL(g∘h only) = +208.4) |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v3_sparse | O | 158 | 0.665 | 0.657 | +0.38 (MC) | 0.924 / 0.911 | 1.09 (p=0.65) | weight of a: -0.02 (should be 0; LR p = 0.45; logL(g) − logL(g + a) = +550.1) |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.546 | 0.545 | +0.10 (z) | 0.725 / 0.734 | 0.96 (p=0.7) | weight of a: 0.95 (should be 1; LR p = 0.28; logL(U) − logL(g∘h only) = +539.0) |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v3 | D | 1000 | 0.514 | 0.506 | +0.61 (z) | 0.742 / 0.735 | 1.09 (p=0.39) | weight of a: 1.04 (should be 1; LR p = 0.46; logL(U) − logL(g∘h only) = +660.5) |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 0.538 | 0.526 | +1.02 (z) | 0.750 / 0.755 | 0.96 (p=0.67) | weight of a: 1.08 (should be 1; LR p = 0.098; logL(U) − logL(g∘h only) = +699.5) |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 0.508 | 0.511 | -0.26 (z) | 0.749 / 0.745 | 1.12 (p=0.21) | weight of a: 1.02 (should be 1; LR p = 0.71; logL(U) − logL(g∘h only) = +521.8) |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 0.506 | 0.511 | -0.47 (z) | 0.801 / 0.801 | 1.03 (p=0.79) | weight of a: 0.94 (should be 1; LR p = 0.12; logL(U) − logL(g∘h only) = +579.3) |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 0.514 | 0.496 | +1.52 (z) | 0.779 / 0.781 | 0.98 (p=0.84) | weight of a: 0.97 (should be 1; LR p = 0.63; logL(U) − logL(g∘h only) = +473.6) |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 0.522 | 0.508 | +1.13 (z) | 0.752 / 0.750 | 1.06 (p=0.53) | weight of a: 1.05 (should be 1; LR p = 0.34; logL(U) − logL(g∘h only) = +480.7) |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | bope | O | 1000 | 0.487 | 0.490 | -0.48 (z) | 0.940 / 0.942 | 0.90 (p=0.33) | weight of a: 0.01 (should be 0; LR p = 0.52; logL(g) − logL(g + a) = +4003.9) |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | bope_then_pick | D | 500 | 0.494 | 0.476 | +1.11 (z) | 0.796 / 0.807 | 0.90 (p=0.33) | weight of a: 0.87 (should be 1; LR p = 0.22; logL(U) − logL(g∘h only) = +148.7) |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | bope_then_pick | O | 500 | 0.458 | 0.470 | -1.15 (z) | 0.914 / 0.916 | 0.90 (p=0.42) | weight of a: 0.00 (should be 0; LR p = 0.77; logL(g) − logL(g + a) = +2225.7) |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | ours_v2_beta1 | D | 909 | 0.529 | 0.511 | +1.51 (z) | 0.806 / 0.802 | 1.02 (p=0.87) | weight of a: 1.03 (should be 1; LR p = 0.67; logL(U) − logL(g∘h only) = +401.1) |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | ours_v2_beta1 | O | 91 | 0.659 | 0.633 | +1.32 (MC) | 0.967 / 0.949 | 1.06 (p=0.84) | weight of a: 0.02 (should be 0; LR p = 0.44; logL(g) − logL(g + a) = +248.4) |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | ours_v3 | D | 776 | 0.517 | 0.506 | +1.00 (z) | 0.841 / 0.855 | 0.84 (p=0.075) | weight of a: 0.98 (should be 1; LR p = 0.74; logL(U) − logL(g∘h only) = +731.0) |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | ours_v3 | O | 224 | 0.531 | 0.505 | +1.43 (MC) | 0.902 / 0.888 | 1.03 (p=0.84) | weight of a: -0.02 (should be 0; LR p = 0.022; logL(g) − logL(g + a) = +1949.9) |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | ours_v3_knownS | D | 732 | 0.505 | 0.484 | +1.51 (z) | 0.762 / 0.761 | 0.95 (p=0.65) | weight of a: 1.08 (should be 1; LR p = 0.25; logL(U) − logL(g∘h only) = +376.0) |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | ours_v3_knownS | O | 268 | 0.556 | 0.545 | +0.61 (MC) | 0.862 / 0.867 | 0.85 (p=0.28) | weight of a: -0.01 (should be 0; LR p = 0.24; logL(g) − logL(g + a) = +1641.5) |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | ours_v3_sparse | D | 773 | 0.480 | 0.488 | -0.77 (z) | 0.849 / 0.864 | 0.95 (p=0.58) | weight of a: 1.05 (should be 1; LR p = 0.58; logL(U) − logL(g∘h only) = +505.2) |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | ours_v3_sparse | O | 227 | 0.520 | 0.518 | +0.09 (MC) | 0.903 / 0.884 | 1.12 (p=0.48) | weight of a: -0.03 (should be 0; LR p = 0.0058; logL(g) − logL(g + a) = +1739.9) |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.537 | 0.536 | +0.09 (z) | 0.803 / 0.800 | 1.01 (p=0.92) | weight of a: 0.99 (should be 1; LR p = 0.91; logL(U) − logL(g∘h only) = +440.9) |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | pbo_v3 | D | 1000 | 0.527 | 0.525 | +0.16 (z) | 0.799 / 0.816 | 0.87 (p=0.09) | weight of a: 0.94 (should be 1; LR p = 0.44; logL(U) − logL(g∘h only) = +440.8) |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 0.524 | 0.510 | +1.26 (z) | 0.802 / 0.816 | 0.97 (p=0.74) | weight of a: 1.05 (should be 1; LR p = 0.51; logL(U) − logL(g∘h only) = +403.9) |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 0.520 | 0.517 | +0.22 (z) | 0.800 / 0.796 | 1.16 (p=0.071) | weight of a: 1.07 (should be 1; LR p = 0.4; logL(U) − logL(g∘h only) = +396.0) |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 0.533 | 0.522 | +0.97 (z) | 0.798 / 0.818 | 0.87 (p=0.1) | weight of a: 0.97 (should be 1; LR p = 0.65; logL(U) − logL(g∘h only) = +481.1) |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 0.486 | 0.489 | -0.22 (z) | 0.778 / 0.785 | 1.03 (p=0.75) | weight of a: 1.09 (should be 1; LR p = 0.16; logL(U) − logL(g∘h only) = +506.6) |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 0.490 | 0.484 | +0.71 (z) | 0.884 / 0.877 | 1.09 (p=0.32) | weight of a: 0.94 (should be 1; LR p = 0.26; logL(U) − logL(g∘h only) = +622.0) |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | bope | O | 1000 | 0.492 | 0.486 | +1.02 (z) | 0.959 / 0.958 | 1.15 (p=0.34) | weight of a: 0.00 (should be 0; LR p = 0.83; logL(g) − logL(g + a) = +806.1) |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | bope_then_pick | D | 500 | 0.546 | 0.505 | +2.06 (z) | 0.632 / 0.684 | 0.74 (p=0.02) | weight of a: 0.74 (should be 1; LR p = 0.02; logL(U) − logL(g∘h only) = +49.8) |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | bope_then_pick | O | 500 | 0.518 | 0.515 | +0.29 (MC) | 0.928 / 0.930 | 1.12 (p=0.47) | weight of a: 0.01 (should be 0; LR p = 0.45; logL(g) − logL(g + a) = +607.1) |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | ours_v2_beta1 | D | 917 | 0.534 | 0.533 | +0.08 (z) | 0.806 / 0.803 | 0.95 (p=0.57) | weight of a: 1.04 (should be 1; LR p = 0.63; logL(U) − logL(g∘h only) = +357.5) |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | ours_v2_beta1 | O | 83 | 0.458 | 0.479 | -0.49 (MC) | 0.807 / 0.779 | 1.01 (p=0.98) | weight of a: -0.02 (should be 0; LR p = 0.25; logL(g) − logL(g + a) = +609.9) |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | ours_v3 | D | 852 | 0.500 | 0.487 | +1.12 (z) | 0.818 / 0.803 | 1.16 (p=0.15) | weight of a: 1.12 (should be 1; LR p = 0.084; logL(U) − logL(g∘h only) = +634.9) |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | ours_v3 | O | 148 | 0.507 | 0.483 | +1.20 (MC) | 0.939 / 0.913 | 1.19 (p=0.45) | weight of a: 0.02 (should be 0; LR p = 0.38; logL(g) − logL(g + a) = +434.4) |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | ours_v3_knownS | D | 834 | 0.516 | 0.505 | +0.76 (z) | 0.757 / 0.755 | 1.12 (p=0.27) | weight of a: 1.03 (should be 1; LR p = 0.71; logL(U) − logL(g∘h only) = +448.1) |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | ours_v3_knownS | O | 166 | 0.464 | 0.444 | +0.98 (MC) | 0.910 / 0.897 | 1.22 (p=0.35) | weight of a: 0.00 (should be 0; LR p = 0.86; logL(g) − logL(g + a) = +445.4) |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | ours_v3_sparse | D | 822 | 0.526 | 0.521 | +0.43 (z) | 0.856 / 0.848 | 1.07 (p=0.46) | weight of a: 0.93 (should be 1; LR p = 0.18; logL(U) − logL(g∘h only) = +379.6) |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | ours_v3_sparse | O | 178 | 0.461 | 0.472 | -0.64 (MC) | 0.916 / 0.916 | 0.92 (p=0.65) | weight of a: -0.00 (should be 0; LR p = 0.86; logL(g) − logL(g + a) = +532.4) |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.555 | 0.549 | +0.52 (z) | 0.823 / 0.791 | 1.12 (p=0.19) | weight of a: 0.96 (should be 1; LR p = 0.63; logL(U) − logL(g∘h only) = +370.0) |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | pbo_v3 | D | 1000 | 0.555 | 0.543 | +1.03 (z) | 0.779 / 0.791 | 0.92 (p=0.34) | weight of a: 0.93 (should be 1; LR p = 0.44; logL(U) − logL(g∘h only) = +329.6) |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 0.494 | 0.497 | -0.29 (z) | 0.776 / 0.768 | 1.04 (p=0.64) | weight of a: 1.02 (should be 1; LR p = 0.82; logL(U) − logL(g∘h only) = +299.0) |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 0.493 | 0.490 | +0.26 (z) | 0.805 / 0.796 | 1.07 (p=0.47) | weight of a: 1.06 (should be 1; LR p = 0.46; logL(U) − logL(g∘h only) = +354.8) |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 0.507 | 0.504 | +0.25 (z) | 0.783 / 0.793 | 1.01 (p=0.9) | weight of a: 1.15 (should be 1; LR p = 0.046; logL(U) − logL(g∘h only) = +398.1) |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 0.495 | 0.487 | +0.70 (z) | 0.764 / 0.770 | 1.05 (p=0.62) | weight of a: 1.02 (should be 1; LR p = 0.69; logL(U) − logL(g∘h only) = +552.4) |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 0.495 | 0.485 | +1.25 (z) | 0.882 / 0.899 | 0.99 (p=0.95) | weight of a: 1.01 (should be 1; LR p = 0.77; logL(U) − logL(g∘h only) = +581.1) |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | bope | O | 1000 | 0.492 | 0.492 | +0.03 (z) | 0.969 / 0.963 | 1.09 (p=0.55) | weight of a: -0.02 (should be 0; LR p = 0.31; logL(g) − logL(g + a) = +754.8) |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | bope_then_pick | D | 500 | 0.514 | 0.508 | +0.30 (z) | 0.716 / 0.711 | 0.99 (p=0.94) | weight of a: 0.99 (should be 1; LR p = 0.88; logL(U) − logL(g∘h only) = +95.9) |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | bope_then_pick | O | 500 | 0.508 | 0.503 | +0.52 (MC) | 0.948 / 0.940 | 1.03 (p=0.84) | weight of a: -0.01 (should be 0; LR p = 0.43; logL(g) − logL(g + a) = +632.5) |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v2_beta1 | D | 930 | 0.513 | 0.518 | -0.45 (z) | 0.804 / 0.813 | 0.97 (p=0.69) | weight of a: 0.96 (should be 1; LR p = 0.49; logL(U) − logL(g∘h only) = +408.5) |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v2_beta1 | O | 70 | 0.529 | 0.506 | +0.63 (MC) | 0.943 / 0.879 | 1.12 (p=0.65) | weight of a: -0.02 (should be 0; LR p = 0.54; logL(g) − logL(g + a) = +225.2) |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v3 | D | 829 | 0.546 | 0.523 | +2.03 (z) | 0.840 / 0.840 | 1.00 (p=0.98) | weight of a: 1.08 (should be 1; LR p = 0.17; logL(U) − logL(g∘h only) = +666.9) |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v3 | O | 171 | 0.450 | 0.476 | -1.27 (MC) | 0.924 / 0.899 | 1.29 (p=0.22) | weight of a: 0.01 (should be 0; LR p = 0.69; logL(g) − logL(g + a) = +664.8) |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v3_knownS | D | 827 | 0.533 | 0.521 | +0.84 (z) | 0.735 / 0.728 | 1.06 (p=0.58) | weight of a: 1.00 (should be 1; LR p = 0.99; logL(U) − logL(g∘h only) = +316.7) |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v3_knownS | O | 173 | 0.451 | 0.472 | -1.06 (MC) | 0.936 / 0.899 | 1.65 (p=0.03) | weight of a: 0.03 (should be 0; LR p = 0.057; logL(g) − logL(g + a) = +490.2) |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v3_sparse | D | 805 | 0.530 | 0.519 | +1.04 (z) | 0.834 / 0.847 | 0.90 (p=0.23) | weight of a: 0.94 (should be 1; LR p = 0.32; logL(U) − logL(g∘h only) = +312.3) |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v3_sparse | O | 195 | 0.446 | 0.473 | -1.42 (MC) | 0.892 / 0.894 | 1.15 (p=0.45) | weight of a: 0.01 (should be 0; LR p = 0.61; logL(g) − logL(g + a) = +709.1) |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.537 | 0.535 | +0.17 (z) | 0.802 / 0.802 | 0.98 (p=0.77) | weight of a: 1.01 (should be 1; LR p = 0.88; logL(U) − logL(g∘h only) = +346.6) |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | pbo_v3 | D | 1000 | 0.526 | 0.520 | +0.56 (z) | 0.803 / 0.812 | 1.01 (p=0.9) | weight of a: 1.06 (should be 1; LR p = 0.45; logL(U) − logL(g∘h only) = +319.6) |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 0.492 | 0.499 | -0.63 (z) | 0.852 / 0.826 | 1.21 (p=0.019) | weight of a: 1.15 (should be 1; LR p = 0.092; logL(U) − logL(g∘h only) = +400.4) |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 0.522 | 0.512 | +0.92 (z) | 0.811 / 0.807 | 1.04 (p=0.64) | weight of a: 0.96 (should be 1; LR p = 0.6; logL(U) − logL(g∘h only) = +350.7) |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 0.526 | 0.512 | +1.28 (z) | 0.816 / 0.829 | 0.97 (p=0.69) | weight of a: 1.05 (should be 1; LR p = 0.5; logL(U) − logL(g∘h only) = +376.5) |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 0.478 | 0.481 | -0.27 (z) | 0.758 / 0.773 | 0.93 (p=0.45) | weight of a: 0.89 (should be 1; LR p = 0.035; logL(U) − logL(g∘h only) = +399.4) |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 0.497 | 0.502 | -0.60 (z) | 0.888 / 0.886 | 0.99 (p=0.94) | weight of a: 0.94 (should be 1; LR p = 0.2; logL(U) − logL(g∘h only) = +526.5) |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | bope | O | 1000 | 0.476 | 0.479 | -0.64 (z) | 0.967 / 0.964 | 1.19 (p=0.22) | weight of a: -0.01 (should be 0; LR p = 0.43; logL(g) − logL(g + a) = +949.0) |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | bope_then_pick | D | 500 | 0.512 | 0.492 | +1.10 (z) | 0.752 / 0.729 | 0.99 (p=0.95) | weight of a: 1.00 (should be 1; LR p = 0.97; logL(U) − logL(g∘h only) = +133.2) |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | bope_then_pick | O | 500 | 0.464 | 0.476 | -1.32 (MC) | 0.944 / 0.942 | 1.13 (p=0.43) | weight of a: -0.01 (should be 0; LR p = 0.45; logL(g) − logL(g + a) = +770.9) |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v2_beta1 | D | 969 | 0.520 | 0.521 | -0.11 (z) | 0.781 / 0.793 | 0.98 (p=0.85) | weight of a: 1.00 (should be 1; LR p = 0.98; logL(U) − logL(g∘h only) = +500.6) |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v2_beta1 | O | 31 | 0.387 | 0.379 | +0.15 (MC) | 0.903 / 0.874 | 1.95 (p=0.18) | weight of a: 0.01 (should be 0; LR p = 0.55; logL(g) − logL(g + a) = +143.5) |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v3 | D | 815 | 0.510 | 0.496 | +1.19 (z) | 0.833 / 0.825 | 1.05 (p=0.61) | weight of a: 0.97 (should be 1; LR p = 0.58; logL(U) − logL(g∘h only) = +717.2) |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v3 | O | 185 | 0.400 | 0.413 | -0.75 (MC) | 0.924 / 0.921 | 0.93 (p=0.67) | weight of a: 0.00 (should be 0; LR p = 0.99; logL(g) − logL(g + a) = +690.8) |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v3_knownS | D | 816 | 0.511 | 0.503 | +0.58 (z) | 0.755 / 0.753 | 1.14 (p=0.21) | weight of a: 0.97 (should be 1; LR p = 0.76; logL(U) − logL(g∘h only) = +290.7) |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v3_knownS | O | 184 | 0.435 | 0.456 | -1.19 (MC) | 0.940 / 0.921 | 1.11 (p=0.58) | weight of a: 0.00 (should be 0; LR p = 0.93; logL(g) − logL(g + a) = +753.0) |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v3_sparse | D | 806 | 0.536 | 0.532 | +0.32 (z) | 0.862 / 0.838 | 1.21 (p=0.07) | weight of a: 1.15 (should be 1; LR p = 0.099; logL(U) − logL(g∘h only) = +505.7) |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v3_sparse | O | 194 | 0.418 | 0.416 | +0.06 (MC) | 0.928 / 0.919 | 0.91 (p=0.55) | weight of a: 0.00 (should be 0; LR p = 0.97; logL(g) − logL(g + a) = +793.0) |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.538 | 0.542 | -0.33 (z) | 0.806 / 0.806 | 1.04 (p=0.58) | weight of a: 1.01 (should be 1; LR p = 0.81; logL(U) − logL(g∘h only) = +485.8) |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | pbo_v3 | D | 1000 | 0.491 | 0.496 | -0.45 (z) | 0.799 / 0.819 | 0.94 (p=0.41) | weight of a: 0.96 (should be 1; LR p = 0.45; logL(U) − logL(g∘h only) = +417.4) |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 0.506 | 0.498 | +0.78 (z) | 0.821 / 0.821 | 1.02 (p=0.77) | weight of a: 0.98 (should be 1; LR p = 0.71; logL(U) − logL(g∘h only) = +438.1) |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 0.502 | 0.503 | -0.13 (z) | 0.809 / 0.805 | 1.06 (p=0.47) | weight of a: 1.03 (should be 1; LR p = 0.67; logL(U) − logL(g∘h only) = +445.1) |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 0.522 | 0.514 | +0.73 (z) | 0.818 / 0.837 | 0.96 (p=0.61) | weight of a: 1.04 (should be 1; LR p = 0.48; logL(U) − logL(g∘h only) = +551.2) |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 0.529 | 0.509 | +1.65 (z) | 0.770 / 0.767 | 1.09 (p=0.35) | weight of a: 1.04 (should be 1; LR p = 0.54; logL(U) − logL(g∘h only) = +366.4) |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 0.485 | 0.492 | -0.68 (z) | 0.853 / 0.842 | 1.17 (p=0.1) | weight of a: 1.06 (should be 1; LR p = 0.36; logL(U) − logL(g∘h only) = +914.3) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | bope | O | 1000 | 0.521 | 0.526 | -0.91 (z) | 0.962 / 0.960 | 1.10 (p=0.52) | weight of a: 0.04 (should be 0; LR p = 0.027; logL(g) − logL(g + a) = +356.0) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | bope_then_pick | D | 500 | 0.496 | 0.489 | +0.37 (z) | 0.688 / 0.703 | 1.03 (p=0.78) | weight of a: 1.01 (should be 1; LR p = 0.9; logL(U) − logL(g∘h only) = +179.5) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | bope_then_pick | O | 500 | 0.502 | 0.508 | -0.64 (MC) | 0.950 / 0.948 | 1.16 (p=0.37) | weight of a: 0.04 (should be 0; LR p = 0.046; logL(g) − logL(g + a) = +325.1) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | D | 961 | 0.531 | 0.506 | +2.07 (z) | 0.771 / 0.780 | 0.96 (p=0.62) | weight of a: 1.06 (should be 1; LR p = 0.28; logL(U) − logL(g∘h only) = +461.4) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | O | 39 | 0.590 | 0.594 | -0.10 (MC) | 0.949 / 0.901 | 3.15 (p=0.076) | weight of a: -0.03 (should be 0; LR p = 0.36; logL(g) − logL(g + a) = +143.6) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v3 | D | 817 | 0.529 | 0.513 | +1.21 (z) | 0.788 / 0.780 | 1.08 (p=0.44) | weight of a: 0.99 (should be 1; LR p = 0.84; logL(U) − logL(g∘h only) = +535.9) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v3 | O | 183 | 0.437 | 0.438 | -0.05 (MC) | 0.885 / 0.906 | 0.85 (p=0.35) | weight of a: -0.00 (should be 0; LR p = 0.74; logL(g) − logL(g + a) = +758.9) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v3_knownS | D | 816 | 0.504 | 0.504 | -0.04 (z) | 0.733 / 0.732 | 0.94 (p=0.55) | weight of a: 1.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +312.4) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v3_knownS | O | 184 | 0.457 | 0.465 | -0.43 (MC) | 0.886 / 0.904 | 0.96 (p=0.83) | weight of a: -0.01 (should be 0; LR p = 0.52; logL(g) − logL(g + a) = +721.8) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v3_sparse | D | 801 | 0.482 | 0.487 | -0.43 (z) | 0.795 / 0.796 | 1.04 (p=0.74) | weight of a: 1.02 (should be 1; LR p = 0.73; logL(U) − logL(g∘h only) = +311.7) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v3_sparse | O | 199 | 0.477 | 0.464 | +0.72 (MC) | 0.920 / 0.905 | 1.16 (p=0.41) | weight of a: -0.00 (should be 0; LR p = 0.83; logL(g) − logL(g + a) = +813.8) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.532 | 0.514 | +1.54 (z) | 0.779 / 0.766 | 1.20 (p=0.054) | weight of a: 1.00 (should be 1; LR p = 0.99; logL(U) − logL(g∘h only) = +407.1) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v3 | D | 1000 | 0.496 | 0.499 | -0.25 (z) | 0.779 / 0.793 | 0.95 (p=0.53) | weight of a: 1.07 (should be 1; LR p = 0.17; logL(U) − logL(g∘h only) = +472.2) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 0.519 | 0.518 | +0.07 (z) | 0.810 / 0.802 | 0.97 (p=0.77) | weight of a: 0.98 (should be 1; LR p = 0.73; logL(U) − logL(g∘h only) = +473.6) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 0.513 | 0.506 | +0.58 (z) | 0.807 / 0.797 | 1.14 (p=0.12) | weight of a: 1.07 (should be 1; LR p = 0.31; logL(U) − logL(g∘h only) = +437.3) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 0.536 | 0.528 | +0.73 (z) | 0.824 / 0.833 | 0.88 (p=0.16) | weight of a: 0.92 (should be 1; LR p = 0.1; logL(U) − logL(g∘h only) = +493.2) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 0.509 | 0.498 | +0.95 (z) | 0.791 / 0.795 | 0.96 (p=0.69) | weight of a: 0.99 (should be 1; LR p = 0.9; logL(U) − logL(g∘h only) = +1009.4) |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 0.514 | 0.498 | +1.64 (z) | 0.854 / 0.851 | 1.12 (p=0.25) | weight of a: 1.07 (should be 1; LR p = 0.25; logL(U) − logL(g∘h only) = +425.1) |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | bope | O | 1000 | 0.520 | 0.510 | +1.70 (z) | 0.945 / 0.946 | 0.97 (p=0.84) | weight of a: -0.00 (should be 0; LR p = 0.69; logL(g) − logL(g + a) = +2627.9) |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | bope_then_pick | D | 500 | 0.488 | 0.480 | +0.42 (z) | 0.712 / 0.695 | 0.95 (p=0.79) | weight of a: 0.98 (should be 1; LR p = 0.91; logL(U) − logL(g∘h only) = +124.8) |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | bope_then_pick | O | 500 | 0.524 | 0.512 | +1.20 (z) | 0.934 / 0.927 | 1.11 (p=0.49) | weight of a: -0.02 (should be 0; LR p = 0.17; logL(g) − logL(g + a) = +1139.8) |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | ours_v2_beta1 | D | 803 | 0.544 | 0.535 | +0.69 (z) | 0.831 / 0.797 | 1.37 (p=0.00068) | weight of a: 1.20 (should be 1; LR p = 0.031; logL(U) − logL(g∘h only) = +261.0) |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | ours_v2_beta1 | O | 197 | 0.584 | 0.606 | -2.07 (MC) | 0.964 / 0.975 | 0.91 (p=0.57) | weight of a: 0.08 (should be 0; LR p = 0.042; logL(g) − logL(g + a) = +231.1) |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | ours_v3 | D | 896 | 0.546 | 0.540 | +0.53 (z) | 0.849 / 0.827 | 1.17 (p=0.11) | weight of a: 1.01 (should be 1; LR p = 0.77; logL(U) − logL(g∘h only) = +1141.3) |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | ours_v3 | O | 104 | 0.587 | 0.577 | +0.40 (MC) | 0.923 / 0.922 | 0.98 (p=0.93) | weight of a: 0.01 (should be 0; LR p = 0.71; logL(g) − logL(g + a) = +360.5) |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | ours_v3_knownS | D | 854 | 0.525 | 0.511 | +0.93 (z) | 0.713 / 0.722 | 1.16 (p=0.15) | weight of a: 1.02 (should be 1; LR p = 0.79; logL(U) − logL(g∘h only) = +412.8) |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | ours_v3_knownS | O | 146 | 0.507 | 0.532 | -1.08 (MC) | 0.897 / 0.887 | 1.11 (p=0.63) | weight of a: 0.04 (should be 0; LR p = 0.19; logL(g) − logL(g + a) = +359.9) |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | ours_v3_sparse | D | 866 | 0.493 | 0.488 | +0.54 (z) | 0.891 / 0.894 | 0.98 (p=0.85) | weight of a: 1.09 (should be 1; LR p = 0.038; logL(U) − logL(g∘h only) = +1065.3) |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | ours_v3_sparse | O | 134 | 0.567 | 0.534 | +1.55 (MC) | 0.881 / 0.908 | 0.86 (p=0.45) | weight of a: -0.02 (should be 0; LR p = 0.47; logL(g) − logL(g + a) = +543.6) |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.539 | 0.543 | -0.34 (z) | 0.828 / 0.803 | 1.09 (p=0.34) | weight of a: 1.02 (should be 1; LR p = 0.76; logL(U) − logL(g∘h only) = +530.9) |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | pbo_v3 | D | 1000 | 0.531 | 0.523 | +0.69 (z) | 0.801 / 0.794 | 1.04 (p=0.68) | weight of a: 1.01 (should be 1; LR p = 0.93; logL(U) − logL(g∘h only) = +535.5) |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 0.518 | 0.503 | +1.33 (z) | 0.778 / 0.787 | 0.89 (p=0.17) | weight of a: 0.94 (should be 1; LR p = 0.4; logL(U) − logL(g∘h only) = +423.6) |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 0.521 | 0.520 | +0.09 (z) | 0.822 / 0.817 | 1.00 (p=0.97) | weight of a: 1.03 (should be 1; LR p = 0.65; logL(U) − logL(g∘h only) = +546.5) |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 0.510 | 0.503 | +0.68 (z) | 0.830 / 0.818 | 1.07 (p=0.43) | weight of a: 1.06 (should be 1; LR p = 0.21; logL(U) − logL(g∘h only) = +805.5) |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 0.496 | 0.493 | +0.26 (z) | 0.770 / 0.756 | 1.07 (p=0.45) | weight of a: 1.13 (should be 1; LR p = 0.045; logL(U) − logL(g∘h only) = +670.8) |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 0.502 | 0.486 | +1.81 (z) | 0.903 / 0.888 | 1.17 (p=0.096) | weight of a: 0.99 (should be 1; LR p = 0.77; logL(U) − logL(g∘h only) = +1087.8) |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | bope | O | 1000 | 0.464 | 0.468 | -0.61 (z) | 0.938 / 0.934 | 1.11 (p=0.45) | weight of a: -0.00 (should be 0; LR p = 0.7; logL(g) − logL(g + a) = +2977.4) |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | bope_then_pick | D | 500 | 0.476 | 0.483 | -0.37 (z) | 0.702 / 0.719 | 0.83 (p=0.11) | weight of a: 0.83 (should be 1; LR p = 0.12; logL(U) − logL(g∘h only) = +96.5) |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | bope_then_pick | O | 500 | 0.434 | 0.450 | -1.41 (z) | 0.912 / 0.903 | 1.13 (p=0.42) | weight of a: -0.00 (should be 0; LR p = 0.71; logL(g) − logL(g + a) = +1687.8) |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | ours_v2_beta1 | D | 893 | 0.524 | 0.506 | +1.56 (z) | 0.811 / 0.813 | 0.94 (p=0.49) | weight of a: 0.94 (should be 1; LR p = 0.28; logL(U) − logL(g∘h only) = +431.6) |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | ours_v2_beta1 | O | 107 | 0.579 | 0.577 | +0.16 (MC) | 0.991 / 0.977 | 3.15 (p=0.099) | weight of a: 0.06 (should be 0; LR p = 0.48; logL(g) − logL(g + a) = +118.1) |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | ours_v3 | D | 870 | 0.516 | 0.499 | +1.56 (z) | 0.838 / 0.840 | 0.89 (p=0.18) | weight of a: 0.99 (should be 1; LR p = 0.84; logL(U) − logL(g∘h only) = +1087.0) |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | ours_v3 | O | 130 | 0.585 | 0.587 | -0.10 (MC) | 0.931 / 0.920 | 1.05 (p=0.82) | weight of a: 0.01 (should be 0; LR p = 0.8; logL(g) − logL(g + a) = +665.3) |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | ours_v3_knownS | D | 844 | 0.515 | 0.504 | +0.86 (z) | 0.746 / 0.757 | 0.89 (p=0.3) | weight of a: 0.91 (should be 1; LR p = 0.22; logL(U) − logL(g∘h only) = +504.2) |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | ours_v3_knownS | O | 156 | 0.551 | 0.543 | +0.40 (MC) | 0.917 / 0.899 | 1.23 (p=0.31) | weight of a: 0.00 (should be 0; LR p = 0.86; logL(g) − logL(g + a) = +743.3) |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | ours_v3_sparse | D | 847 | 0.508 | 0.511 | -0.32 (z) | 0.877 / 0.865 | 1.30 (p=0.025) | weight of a: 1.00 (should be 1; LR p = 0.92; logL(U) − logL(g∘h only) = +722.1) |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | ours_v3_sparse | O | 153 | 0.608 | 0.590 | +0.89 (MC) | 0.915 / 0.909 | 0.94 (p=0.74) | weight of a: 0.03 (should be 0; LR p = 0.12; logL(g) − logL(g + a) = +736.8) |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.555 | 0.540 | +1.38 (z) | 0.810 / 0.820 | 1.03 (p=0.67) | weight of a: 1.01 (should be 1; LR p = 0.9; logL(U) − logL(g∘h only) = +652.2) |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | pbo_v3 | D | 1000 | 0.516 | 0.512 | +0.40 (z) | 0.838 / 0.827 | 1.06 (p=0.44) | weight of a: 1.08 (should be 1; LR p = 0.15; logL(U) − logL(g∘h only) = +665.0) |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 0.520 | 0.515 | +0.45 (z) | 0.821 / 0.826 | 0.95 (p=0.5) | weight of a: 1.06 (should be 1; LR p = 0.19; logL(U) − logL(g∘h only) = +572.2) |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 0.505 | 0.497 | +0.73 (z) | 0.825 / 0.811 | 1.11 (p=0.2) | weight of a: 1.00 (should be 1; LR p = 0.98; logL(U) − logL(g∘h only) = +482.6) |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 0.516 | 0.520 | -0.36 (z) | 0.837 / 0.823 | 1.15 (p=0.1) | weight of a: 0.97 (should be 1; LR p = 0.38; logL(U) − logL(g∘h only) = +845.4) |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 0.503 | 0.489 | +1.12 (z) | 0.760 / 0.748 | 0.99 (p=0.95) | weight of a: 0.98 (should be 1; LR p = 0.67; logL(U) − logL(g∘h only) = +523.4) |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 0.440 | 0.470 | -3.16 (z) | 0.863 / 0.862 | 0.85 (p=0.064) | weight of a: 0.96 (should be 1; LR p = 0.21; logL(U) − logL(g∘h only) = +1131.8) |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | bope | O | 1000 | 0.503 | 0.500 | +0.46 (z) | 0.930 / 0.929 | 1.09 (p=0.48) | weight of a: 0.01 (should be 0; LR p = 0.4; logL(g) − logL(g + a) = +2139.0) |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | bope_then_pick | D | 500 | 0.500 | 0.471 | +1.56 (z) | 0.718 / 0.721 | 0.94 (p=0.63) | weight of a: 0.96 (should be 1; LR p = 0.72; logL(U) − logL(g∘h only) = +118.6) |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | bope_then_pick | O | 500 | 0.492 | 0.491 | +0.06 (z) | 0.908 / 0.905 | 1.08 (p=0.61) | weight of a: 0.02 (should be 0; LR p = 0.082; logL(g) − logL(g + a) = +1384.2) |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | ours_v2_beta1 | D | 929 | 0.543 | 0.533 | +0.84 (z) | 0.806 / 0.797 | 1.06 (p=0.51) | weight of a: 1.04 (should be 1; LR p = 0.42; logL(U) − logL(g∘h only) = +496.7) |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | ours_v2_beta1 | O | 71 | 0.634 | 0.642 | -0.54 (MC) | 0.986 / 0.974 | 1.51 (p=0.48) | weight of a: 0.00 (should be 0; LR p = 0.95; logL(g) − logL(g + a) = +120.9) |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | ours_v3 | D | 864 | 0.547 | 0.532 | +1.48 (z) | 0.856 / 0.848 | 1.14 (p=0.19) | weight of a: 1.00 (should be 1; LR p = 0.95; logL(U) − logL(g∘h only) = +898.1) |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | ours_v3 | O | 136 | 0.566 | 0.573 | -0.37 (MC) | 0.919 / 0.932 | 0.98 (p=0.95) | weight of a: 0.01 (should be 0; LR p = 0.73; logL(g) − logL(g + a) = +642.2) |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | ours_v3_knownS | D | 862 | 0.527 | 0.518 | +0.60 (z) | 0.740 / 0.745 | 0.85 (p=0.098) | weight of a: 0.94 (should be 1; LR p = 0.31; logL(U) − logL(g∘h only) = +484.2) |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | ours_v3_knownS | O | 138 | 0.580 | 0.600 | -1.04 (MC) | 0.913 / 0.921 | 1.04 (p=0.87) | weight of a: 0.01 (should be 0; LR p = 0.62; logL(g) − logL(g + a) = +605.4) |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | ours_v3_sparse | D | 838 | 0.523 | 0.505 | +1.44 (z) | 0.783 / 0.797 | 0.93 (p=0.42) | weight of a: 1.06 (should be 1; LR p = 0.36; logL(U) − logL(g∘h only) = +465.7) |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | ours_v3_sparse | O | 162 | 0.568 | 0.581 | -0.68 (MC) | 0.889 / 0.908 | 0.93 (p=0.74) | weight of a: 0.03 (should be 0; LR p = 0.17; logL(g) − logL(g + a) = +701.4) |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.564 | 0.545 | +1.66 (z) | 0.779 / 0.803 | 0.93 (p=0.4) | weight of a: 1.01 (should be 1; LR p = 0.74; logL(U) − logL(g∘h only) = +618.8) |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | pbo_v3 | D | 1000 | 0.524 | 0.520 | +0.36 (z) | 0.801 / 0.815 | 0.93 (p=0.4) | weight of a: 1.00 (should be 1; LR p = 0.95; logL(U) − logL(g∘h only) = +683.0) |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 0.532 | 0.519 | +1.17 (z) | 0.796 / 0.801 | 1.08 (p=0.4) | weight of a: 1.05 (should be 1; LR p = 0.33; logL(U) − logL(g∘h only) = +757.8) |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 0.519 | 0.508 | +0.93 (z) | 0.784 / 0.801 | 0.94 (p=0.43) | weight of a: 0.99 (should be 1; LR p = 0.54; logL(U) − logL(g∘h only) = +941.0) |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 0.524 | 0.504 | +1.77 (z) | 0.806 / 0.805 | 1.03 (p=0.72) | weight of a: 0.97 (should be 1; LR p = 0.48; logL(U) − logL(g∘h only) = +672.4) |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 0.483 | 0.488 | -0.39 (z) | 0.752 / 0.761 | 0.94 (p=0.49) | weight of a: 1.00 (should be 1; LR p = 0.93; logL(U) − logL(g∘h only) = +469.6) |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 0.507 | 0.503 | +0.43 (z) | 0.843 / 0.849 | 0.97 (p=0.72) | weight of a: 1.02 (should be 1; LR p = 0.61; logL(U) − logL(g∘h only) = +646.8) |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | bope | O | 1000 | 0.516 | 0.521 | -0.80 (z) | 0.927 / 0.930 | 1.02 (p=0.86) | weight of a: 0.00 (should be 0; LR p = 0.95; logL(g) − logL(g + a) = +1744.1) |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | bope_then_pick | D | 500 | 0.484 | 0.461 | +1.27 (z) | 0.716 / 0.723 | 1.11 (p=0.43) | weight of a: 1.03 (should be 1; LR p = 0.78; logL(U) − logL(g∘h only) = +179.6) |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | bope_then_pick | O | 500 | 0.508 | 0.515 | -0.64 (z) | 0.896 / 0.903 | 1.07 (p=0.65) | weight of a: 0.00 (should be 0; LR p = 0.94; logL(g) − logL(g + a) = +1231.6) |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1 | D | 960 | 0.539 | 0.530 | +0.71 (z) | 0.752 / 0.755 | 0.91 (p=0.36) | weight of a: 0.99 (should be 1; LR p = 0.87; logL(U) − logL(g∘h only) = +500.9) |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1 | O | 40 | 0.825 | 0.824 | +0.07 (MC) | 1.000 / 0.992 | 20.00 (p=0.42) | weight of a: 0.04 (should be 0; LR p = 0.81; logL(g) − logL(g + a) = +25.3) |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v3 | D | 854 | 0.514 | 0.512 | +0.19 (z) | 0.819 / 0.820 | 1.14 (p=0.24) | weight of a: 1.02 (should be 1; LR p = 0.72; logL(U) − logL(g∘h only) = +728.3) |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v3 | O | 146 | 0.555 | 0.550 | +0.29 (MC) | 0.938 / 0.935 | 1.15 (p=0.56) | weight of a: -0.02 (should be 0; LR p = 0.17; logL(g) − logL(g + a) = +878.1) |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v3_knownS | D | 851 | 0.542 | 0.527 | +1.12 (z) | 0.743 / 0.734 | 1.04 (p=0.75) | weight of a: 1.07 (should be 1; LR p = 0.25; logL(U) − logL(g∘h only) = +476.0) |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v3_knownS | O | 149 | 0.597 | 0.583 | +0.81 (MC) | 0.940 / 0.938 | 1.16 (p=0.53) | weight of a: -0.03 (should be 0; LR p = 0.12; logL(g) − logL(g + a) = +887.7) |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v3_sparse | D | 828 | 0.501 | 0.495 | +0.47 (z) | 0.772 / 0.768 | 1.12 (p=0.3) | weight of a: 0.93 (should be 1; LR p = 0.033; logL(U) − logL(g∘h only) = +416.5) |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v3_sparse | O | 172 | 0.547 | 0.536 | +0.59 (MC) | 0.913 / 0.920 | 0.95 (p=0.77) | weight of a: -0.02 (should be 0; LR p = 0.16; logL(g) − logL(g + a) = +914.2) |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 0.524 | 0.515 | +0.72 (z) | 0.756 / 0.761 | 1.00 (p=0.98) | weight of a: 0.97 (should be 1; LR p = 0.4; logL(U) − logL(g∘h only) = +589.3) |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v3 | D | 1000 | 0.513 | 0.516 | -0.22 (z) | 0.769 / 0.775 | 0.90 (p=0.24) | weight of a: 0.98 (should be 1; LR p = 0.66; logL(U) − logL(g∘h only) = +664.1) |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 0.504 | 0.511 | -0.56 (z) | 0.772 / 0.777 | 1.11 (p=0.31) | weight of a: 1.03 (should be 1; LR p = 0.49; logL(U) − logL(g∘h only) = +1261.2) |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 0.518 | 0.512 | +0.52 (z) | 0.783 / 0.769 | 1.13 (p=0.18) | weight of a: 1.03 (should be 1; LR p = 0.52; logL(U) − logL(g∘h only) = +725.5) |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 0.533 | 0.515 | +1.90 (z) | 0.859 / 0.856 | 1.02 (p=0.81) | weight of a: 0.96 (should be 1; LR p = 0.4; logL(U) − logL(g∘h only) = +691.2) |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 0.503 | 0.501 | +0.18 (z) | 0.731 / 0.739 | 0.92 (p=0.43) | weight of a: 0.97 (should be 1; LR p = 0.36; logL(U) − logL(g∘h only) = +656.4) |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 0.530 | 0.521 | +0.90 (z) | 0.837 / 0.848 | 0.87 (p=0.16) | weight of a: 0.93 (should be 1; LR p = 0.1; logL(U) − logL(g∘h only) = +1181.9) |

**Query quality**

| task | method | type | n | foregone (|gap| > 3 s) | median |gap| / s | near-duplicate | repeated pair | comparison designs on a cube vertex |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | bope | O | 1000 | 85 % | 16.0 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | bope_then_pick | D | 500 | 1 % | 0.2 | 0.0 % | 85 % | 6 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | bope_then_pick | O | 500 | 77 % | 14.4 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | ours_v2_beta1 | D | 910 | 15 % | 0.8 | 0.0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | ours_v2_beta1 | O | 90 | 74 % | 5.0 | 0.0 % | 1 % | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | ours_v3 | D | 911 | 17 % | 0.9 | 0.0 % | 0 % | 3 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | ours_v3 | O | 89 | 74 % | 4.9 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | ours_v3_knownS | D | 910 | 12 % | 0.7 | 0.0 % | 19 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | ours_v3_knownS | O | 90 | 72 % | 4.9 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | ours_v3_sparse | D | 891 | 16 % | 0.9 | 0.0 % | 10 % | 1 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | ours_v3_sparse | O | 109 | 68 % | 4.2 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 14 % | 0.9 | 0.0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | pbo_v3 | D | 1000 | 17 % | 1.0 | 0.0 % | 0 % | 4 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 15 % | 1.0 | 0.0 % | 0 % | 2 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 12 % | 0.9 | 0.0 % | 3 % | 2 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 19 % | 1.1 | 0.0 % | 0 % | 1 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 16 % | 0.7 | 0.0 % | 19 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 27 % | 1.3 | 0.0 % | 3 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | bope | O | 1000 | 84 % | 16.8 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | bope_then_pick | D | 500 | 3 % | 0.4 | 0.0 % | 81 % | 9 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | bope_then_pick | O | 500 | 75 % | 15.5 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | ours_v2_beta1 | D | 947 | 18 % | 1.0 | 0.0 % | 3 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | ours_v2_beta1 | O | 53 | 75 % | 6.7 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | ours_v3 | D | 904 | 20 % | 1.0 | 0.0 % | 4 % | 2 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | ours_v3 | O | 96 | 75 % | 5.1 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | ours_v3_knownS | D | 903 | 13 % | 0.5 | 0.0 % | 17 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | ours_v3_knownS | O | 97 | 75 % | 5.1 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | ours_v3_sparse | D | 890 | 15 % | 1.0 | 0.2 % | 21 % | 3 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | ours_v3_sparse | O | 110 | 72 % | 4.4 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 18 % | 1.0 | 0.0 % | 4 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | pbo_v3 | D | 1000 | 22 % | 1.1 | 0.0 % | 3 % | 4 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 19 % | 1.0 | 0.0 % | 3 % | 3 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 15 % | 0.9 | 0.0 % | 7 % | 3 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 23 % | 1.2 | 0.0 % | 6 % | 2 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 17 % | 0.7 | 0.0 % | 15 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 25 % | 1.2 | 0.0 % | 11 % | 1 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | bope | O | 1000 | 90 % | 17.5 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | bope_then_pick | D | 500 | 23 % | 0.5 | 0.0 % | 81 % | 8 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | bope_then_pick | O | 500 | 86 % | 17.0 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v2_beta1 | D | 982 | 14 % | 0.5 | 0.0 % | 10 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v2_beta1 | O | 18 | 67 % | 8.3 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v3 | D | 889 | 17 % | 0.4 | 0.0 % | 9 % | 1 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v3 | O | 111 | 83 % | 6.6 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v3_knownS | D | 876 | 15 % | 0.5 | 0.0 % | 7 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v3_knownS | O | 124 | 80 % | 6.1 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v3_sparse | D | 863 | 21 % | 0.7 | 0.0 % | 16 % | 1 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v3_sparse | O | 137 | 74 % | 5.3 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 20 % | 0.8 | 0.0 % | 5 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_v3 | D | 1000 | 20 % | 0.7 | 0.0 % | 8 % | 4 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 17 % | 0.6 | 0.0 % | 7 % | 4 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 17 % | 0.7 | 0.0 % | 7 % | 4 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 17 % | 0.5 | 0.0 % | 9 % | 1 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 15 % | 0.5 | 0.0 % | 9 % | 1 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 17 % | 0.5 | 0.0 % | 12 % | 1 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | bope | O | 1000 | 91 % | 17.2 | 0.0 % | 0 % | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | bope_then_pick | D | 500 | 0 % | 0.1 | 0.0 % | 74 % | 5 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | bope_then_pick | O | 500 | 87 % | 16.7 | 0.0 % | 0 % | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | ours_v2_beta1 | D | 813 | 20 % | 0.8 | 0.0 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | ours_v2_beta1 | O | 187 | 89 % | 6.3 | 0.0 % | 0 % | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | ours_v3 | D | 907 | 26 % | 1.1 | 0.0 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | ours_v3 | O | 93 | 78 % | 6.6 | 0.0 % | 0 % | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | ours_v3_knownS | D | 906 | 16 % | 0.6 | 0.0 % | 9 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | ours_v3_knownS | O | 94 | 79 % | 6.5 | 0.0 % | 0 % | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | ours_v3_sparse | D | 891 | 39 % | 1.7 | 0.0 % | 8 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | ours_v3_sparse | O | 109 | 75 % | 6.3 | 0.0 % | 0 % | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 24 % | 1.1 | 0.0 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | pbo_v3 | D | 1000 | 26 % | 1.2 | 0.0 % | 0 % | 1 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 23 % | 1.2 | 0.0 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 22 % | 1.0 | 0.0 % | 2 % | 1 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 28 % | 1.1 | 0.0 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 26 % | 0.8 | 0.0 % | 11 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 44 % | 2.2 | 0.0 % | 2 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | bope | O | 1000 | 92 % | 18.2 | 0.0 % | 0 % | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | bope_then_pick | D | 500 | 11 % | 0.1 | 0.0 % | 84 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | bope_then_pick | O | 500 | 87 % | 17.7 | 0.0 % | 0 % | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | ours_v2_beta1 | D | 884 | 22 % | 1.0 | 0.0 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | ours_v2_beta1 | O | 116 | 84 % | 8.0 | 0.0 % | 0 % | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | ours_v3 | D | 895 | 28 % | 1.3 | 0.0 % | 0 % | 5 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | ours_v3 | O | 105 | 82 % | 7.3 | 0.0 % | 0 % | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | ours_v3_knownS | D | 888 | 14 % | 0.4 | 0.0 % | 20 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | ours_v3_knownS | O | 112 | 79 % | 6.6 | 0.0 % | 0 % | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | ours_v3_sparse | D | 887 | 17 % | 0.9 | 0.0 % | 7 % | 1 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | ours_v3_sparse | O | 113 | 81 % | 6.7 | 0.0 % | 0 % | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 26 % | 1.2 | 0.0 % | 1 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | pbo_v3 | D | 1000 | 29 % | 1.3 | 0.0 % | 0 % | 4 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 27 % | 1.3 | 0.0 % | 0 % | 2 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 25 % | 1.2 | 0.0 % | 5 % | 2 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 27 % | 1.2 | 0.0 % | 0 % | 3 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 23 % | 0.6 | 0.0 % | 18 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 34 % | 1.5 | 0.0 % | 11 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | bope | O | 1000 | 90 % | 18.4 | 0.0 % | 0 % | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | bope_then_pick | D | 500 | 4 % | 0.8 | 0.0 % | 84 % | 4 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | bope_then_pick | O | 500 | 87 % | 18.1 | 0.0 % | 0 % | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | ours_v2_beta1 | D | 932 | 22 % | 0.9 | 0.0 % | 2 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | ours_v2_beta1 | O | 68 | 91 % | 9.2 | 0.0 % | 0 % | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | ours_v3 | D | 890 | 28 % | 1.1 | 0.0 % | 4 % | 2 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | ours_v3 | O | 110 | 86 % | 7.9 | 0.0 % | 0 % | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | ours_v3_knownS | D | 888 | 15 % | 0.5 | 0.0 % | 16 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | ours_v3_knownS | O | 112 | 85 % | 7.8 | 0.0 % | 0 % | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | ours_v3_sparse | D | 880 | 23 % | 0.8 | 0.0 % | 12 % | 2 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | ours_v3_sparse | O | 120 | 81 % | 7.2 | 0.0 % | 0 % | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 26 % | 1.1 | 0.0 % | 4 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | pbo_v3 | D | 1000 | 25 % | 1.0 | 0.0 % | 4 % | 4 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 25 % | 1.0 | 0.0 % | 7 % | 3 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 23 % | 1.0 | 0.0 % | 9 % | 4 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 28 % | 1.2 | 0.0 % | 4 % | 3 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 25 % | 0.8 | 0.0 % | 14 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 31 % | 1.1 | 0.0 % | 14 % | 1 % |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | bope | O | 1000 | 92 % | 18.7 | 0.0 % | 0 % | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | bope_then_pick | D | 500 | 6 % | 0.6 | 0.0 % | 85 % | 2 % |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | bope_then_pick | O | 500 | 89 % | 18.4 | 0.0 % | 0 % | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v2_beta1 | D | 962 | 22 % | 0.7 | 0.0 % | 10 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v2_beta1 | O | 38 | 92 % | 11.8 | 0.0 % | 0 % | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v3 | D | 888 | 24 % | 0.9 | 0.0 % | 7 % | 5 % |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v3 | O | 112 | 85 % | 8.3 | 0.0 % | 0 % | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v3_knownS | D | 887 | 16 % | 0.5 | 0.0 % | 11 % | 2 % |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v3_knownS | O | 113 | 84 % | 8.3 | 0.0 % | 0 % | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v3_sparse | D | 879 | 15 % | 0.3 | 0.0 % | 20 % | 2 % |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v3_sparse | O | 121 | 82 % | 8.0 | 0.0 % | 0 % | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 22 % | 0.7 | 0.0 % | 10 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_v3 | D | 1000 | 22 % | 0.7 | 0.0 % | 8 % | 6 % |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 21 % | 0.6 | 0.0 % | 12 % | 5 % |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 22 % | 0.8 | 0.0 % | 10 % | 5 % |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 28 % | 0.7 | 0.0 % | 13 % | 7 % |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 19 % | 0.7 | 0.0 % | 15 % | 2 % |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 33 % | 1.2 | 0.0 % | 19 % | 5 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | bope | O | 1000 | 77 % | 10.2 | 0.0 % | 0 % | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | bope_then_pick | D | 500 | 33 % | 1.8 | 0.0 % | 72 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | bope_then_pick | O | 500 | 68 % | 9.5 | 0.0 % | 0 % | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | ours_v2_beta1 | D | 883 | 28 % | 1.1 | 0.0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | ours_v2_beta1 | O | 117 | 72 % | 4.6 | 0.0 % | 0 % | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | ours_v3 | D | 832 | 37 % | 1.8 | 0.0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | ours_v3 | O | 168 | 71 % | 4.1 | 0.0 % | 0 % | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | ours_v3_knownS | D | 760 | 22 % | 0.8 | 0.0 % | 4 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | ours_v3_knownS | O | 240 | 50 % | 3.0 | 0.0 % | 0 % | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | ours_v3_sparse | D | 797 | 45 % | 2.4 | 0.0 % | 8 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | ours_v3_sparse | O | 203 | 57 % | 3.6 | 0.0 % | 0 % | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 28 % | 1.0 | 0.0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | pbo_v3 | D | 1000 | 29 % | 1.2 | 0.0 % | 0 % | 1 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 26 % | 1.0 | 0.0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 27 % | 1.2 | 0.0 % | 2 % | 1 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 32 % | 1.4 | 0.0 % | 0 % | 3 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 28 % | 1.2 | 0.0 % | 2 % | 1 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 57 % | 4.0 | 0.0 % | 0 % | 1 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | bope | O | 1000 | 77 % | 10.1 | 0.0 % | 0 % | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | bope_then_pick | D | 500 | 8 % | 0.8 | 0.0 % | 85 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | bope_then_pick | O | 500 | 69 % | 7.8 | 0.0 % | 0 % | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | ours_v2_beta1 | D | 954 | 27 % | 1.1 | 0.0 % | 6 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | ours_v2_beta1 | O | 46 | 91 % | 7.4 | 0.0 % | 0 % | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | ours_v3 | D | 769 | 34 % | 1.6 | 0.0 % | 1 % | 1 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | ours_v3 | O | 231 | 55 % | 3.8 | 0.0 % | 0 % | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | ours_v3_knownS | D | 754 | 20 % | 0.6 | 0.0 % | 16 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | ours_v3_knownS | O | 246 | 58 % | 4.3 | 0.0 % | 0 % | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | ours_v3_sparse | D | 747 | 32 % | 1.5 | 0.0 % | 10 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | ours_v3_sparse | O | 253 | 55 % | 3.5 | 0.0 % | 0 % | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 25 % | 1.0 | 0.0 % | 6 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | pbo_v3 | D | 1000 | 29 % | 1.3 | 0.0 % | 6 % | 4 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 30 % | 1.2 | 0.0 % | 4 % | 5 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 25 % | 1.1 | 0.0 % | 8 % | 4 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 32 % | 1.4 | 0.0 % | 3 % | 2 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 26 % | 0.7 | 0.0 % | 12 % | 2 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 39 % | 1.8 | 0.0 % | 6 % | 2 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | bope | O | 1000 | 84 % | 15.9 | 0.0 % | 0 % | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | bope_then_pick | D | 500 | 9 % | 0.6 | 0.0 % | 83 % | 14 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | bope_then_pick | O | 500 | 73 % | 13.1 | 0.0 % | 0 % | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | ours_v2_beta1 | D | 887 | 29 % | 1.2 | 0.0 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | ours_v2_beta1 | O | 113 | 90 % | 5.4 | 0.0 % | 4 % | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | ours_v3 | D | 907 | 40 % | 2.0 | 0.0 % | 0 % | 4 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | ours_v3 | O | 93 | 67 % | 3.8 | 0.0 % | 0 % | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | ours_v3_knownS | D | 893 | 20 % | 0.6 | 0.0 % | 20 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | ours_v3_knownS | O | 107 | 59 % | 3.6 | 0.0 % | 0 % | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | ours_v3_sparse | D | 884 | 49 % | 2.7 | 0.0 % | 16 % | 1 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | ours_v3_sparse | O | 116 | 62 % | 3.7 | 0.0 % | 1 % | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 33 % | 1.4 | 0.0 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | pbo_v3 | D | 1000 | 33 % | 1.3 | 0.0 % | 0 % | 1 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 30 % | 1.3 | 0.0 % | 2 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 31 % | 1.3 | 0.0 % | 2 % | 1 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 37 % | 1.8 | 0.0 % | 0 % | 1 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 32 % | 1.0 | 0.0 % | 15 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 61 % | 4.5 | 0.0 % | 2 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | bope | O | 1000 | 78 % | 12.0 | 0.0 % | 0 % | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | bope_then_pick | D | 500 | 15 % | 2.1 | 0.0 % | 90 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | bope_then_pick | O | 500 | 72 % | 9.3 | 0.0 % | 0 % | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1 | D | 977 | 22 % | 0.4 | 0.0 % | 14 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1 | O | 23 | 52 % | 4.6 | 0.0 % | 4 % | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v3 | D | 724 | 25 % | 0.7 | 0.0 % | 11 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v3 | O | 276 | 62 % | 4.1 | 0.0 % | 0 % | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v3_knownS | D | 724 | 25 % | 0.7 | 0.0 % | 11 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v3_knownS | O | 276 | 62 % | 4.1 | 0.0 % | 0 % | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v3_sparse | D | 688 | 24 % | 0.7 | 0.0 % | 17 % | 2 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v3_sparse | O | 312 | 61 % | 4.1 | 0.0 % | 1 % | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 21 % | 0.5 | 0.0 % | 11 % | 1 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v3 | D | 1000 | 23 % | 0.5 | 0.0 % | 12 % | 5 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 23 % | 0.4 | 0.0 % | 16 % | 5 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 25 % | 0.5 | 0.0 % | 11 % | 5 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 24 % | 0.5 | 0.0 % | 15 % | 3 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 24 % | 0.5 | 0.0 % | 15 % | 3 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 35 % | 0.6 | 0.0 % | 22 % | 2 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | bope | O | 1000 | 78 % | 17.2 | 0.0 % | 0 % | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | bope_then_pick | D | 500 | 41 % | 1.6 | 0.0 % | 87 % | 11 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | bope_then_pick | O | 500 | 63 % | 13.9 | 0.0 % | 0 % | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | ours_v2_beta1 | D | 900 | 34 % | 1.5 | 0.0 % | 1 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | ours_v2_beta1 | O | 100 | 86 % | 6.1 | 0.0 % | 0 % | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | ours_v3 | D | 896 | 42 % | 2.2 | 0.0 % | 0 % | 7 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | ours_v3 | O | 104 | 60 % | 4.1 | 0.0 % | 0 % | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | ours_v3_knownS | D | 889 | 18 % | 0.6 | 0.0 % | 29 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | ours_v3_knownS | O | 111 | 54 % | 3.7 | 0.0 % | 0 % | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | ours_v3_sparse | D | 871 | 49 % | 2.9 | 0.0 % | 31 % | 5 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | ours_v3_sparse | O | 129 | 47 % | 2.9 | 0.0 % | 0 % | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 32 % | 1.3 | 0.0 % | 2 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | pbo_v3 | D | 1000 | 36 % | 1.7 | 0.0 % | 0 % | 4 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 35 % | 1.8 | 0.0 % | 1 % | 3 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 30 % | 1.3 | 0.0 % | 6 % | 1 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 38 % | 1.8 | 0.0 % | 2 % | 1 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 28 % | 0.7 | 0.0 % | 28 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 49 % | 2.8 | 0.0 % | 14 % | 1 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | bope | O | 1000 | 83 % | 16.4 | 0.0 % | 0 % | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | bope_then_pick | D | 500 | 5 % | 0.4 | 0.0 % | 87 % | 9 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | bope_then_pick | O | 500 | 70 % | 13.3 | 0.0 % | 0 % | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | ours_v2_beta1 | D | 924 | 29 % | 1.2 | 0.0 % | 7 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | ours_v2_beta1 | O | 76 | 82 % | 7.0 | 0.0 % | 0 % | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | ours_v3 | D | 876 | 37 % | 1.6 | 0.0 % | 5 % | 7 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | ours_v3 | O | 124 | 60 % | 3.6 | 0.0 % | 0 % | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | ours_v3_knownS | D | 877 | 28 % | 0.8 | 0.0 % | 26 % | 1 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | ours_v3_knownS | O | 123 | 63 % | 3.8 | 0.0 % | 0 % | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | ours_v3_sparse | D | 863 | 45 % | 2.1 | 0.0 % | 29 % | 2 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | ours_v3_sparse | O | 137 | 59 % | 3.4 | 0.0 % | 0 % | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 31 % | 1.2 | 0.0 % | 7 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | pbo_v3 | D | 1000 | 33 % | 1.3 | 0.0 % | 6 % | 4 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 34 % | 1.4 | 0.0 % | 6 % | 5 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 29 % | 1.1 | 0.0 % | 10 % | 3 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 42 % | 2.1 | 0.0 % | 14 % | 1 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 26 % | 0.6 | 0.0 % | 26 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 33 % | 1.1 | 0.0 % | 17 % | 2 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | bope | O | 1000 | 82 % | 16.3 | 0.0 % | 0 % | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | bope_then_pick | D | 500 | 30 % | 1.6 | 0.0 % | 85 % | 4 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | bope_then_pick | O | 500 | 70 % | 14.1 | 0.0 % | 0 % | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1 | D | 974 | 25 % | 0.6 | 0.0 % | 17 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1 | O | 26 | 92 % | 7.1 | 0.0 % | 0 % | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v3 | D | 860 | 35 % | 0.7 | 0.0 % | 19 % | 4 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v3 | O | 140 | 66 % | 4.1 | 0.0 % | 0 % | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v3_knownS | D | 854 | 25 % | 0.6 | 0.0 % | 14 % | 4 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v3_knownS | O | 146 | 64 % | 4.0 | 0.0 % | 0 % | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v3_sparse | D | 842 | 43 % | 1.6 | 0.0 % | 35 % | 3 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v3_sparse | O | 158 | 63 % | 3.9 | 0.0 % | 0 % | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 26 % | 0.7 | 0.0 % | 15 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v3 | D | 1000 | 26 % | 0.7 | 0.0 % | 16 % | 6 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 32 % | 1.0 | 0.0 % | 19 % | 6 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 27 % | 0.8 | 0.0 % | 11 % | 4 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 44 % | 1.8 | 0.0 % | 23 % | 2 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 40 % | 1.1 | 0.0 % | 25 % | 2 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 29 % | 0.8 | 0.0 % | 15 % | 3 % |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | bope | O | 1000 | 77 % | 10.6 | 0.0 % | 0 % | – |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | bope_then_pick | D | 500 | 39 % | 1.7 | 0.0 % | 77 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | bope_then_pick | O | 500 | 66 % | 7.1 | 0.0 % | 0 % | – |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | ours_v2_beta1 | D | 909 | 36 % | 1.5 | 0.0 % | 1 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | ours_v2_beta1 | O | 91 | 79 % | 5.5 | 0.0 % | 0 % | – |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | ours_v3 | D | 776 | 50 % | 2.9 | 0.0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | ours_v3 | O | 224 | 55 % | 3.7 | 0.0 % | 0 % | – |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | ours_v3_knownS | D | 732 | 30 % | 0.9 | 0.0 % | 8 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | ours_v3_knownS | O | 268 | 54 % | 3.3 | 0.0 % | 0 % | – |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | ours_v3_sparse | D | 773 | 53 % | 3.6 | 0.0 % | 13 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | ours_v3_sparse | O | 227 | 53 % | 3.4 | 0.0 % | 0 % | – |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 37 % | 1.5 | 0.0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | pbo_v3 | D | 1000 | 38 % | 1.7 | 0.0 % | 0 % | 4 % |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 37 % | 1.7 | 0.0 % | 0 % | 3 % |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 34 % | 1.4 | 0.0 % | 6 % | 1 % |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 40 % | 1.8 | 0.0 % | 0 % | 3 % |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 33 % | 1.2 | 0.0 % | 5 % | 2 % |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 55 % | 3.8 | 0.0 % | 2 % | 3 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | bope | O | 1000 | 83 % | 14.1 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | bope_then_pick | D | 500 | 10 % | 0.6 | 0.0 % | 85 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | bope_then_pick | O | 500 | 72 % | 12.1 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | ours_v2_beta1 | D | 917 | 35 % | 1.5 | 0.0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | ours_v2_beta1 | O | 83 | 17 % | 1.2 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | ours_v3 | D | 852 | 42 % | 1.9 | 0.0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | ours_v3 | O | 148 | 70 % | 4.7 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | ours_v3_knownS | D | 834 | 29 % | 0.9 | 0.0 % | 21 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | ours_v3_knownS | O | 166 | 64 % | 4.1 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | ours_v3_sparse | D | 822 | 47 % | 2.6 | 0.0 % | 11 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | ours_v3_sparse | O | 178 | 66 % | 4.6 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 35 % | 1.3 | 0.0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | pbo_v3 | D | 1000 | 35 % | 1.3 | 0.0 % | 0 % | 1 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 31 % | 1.1 | 0.0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 36 % | 1.3 | 0.0 % | 2 % | 1 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 37 % | 1.4 | 0.0 % | 0 % | 1 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 34 % | 1.0 | 0.0 % | 11 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 63 % | 5.4 | 0.0 % | 4 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | bope | O | 1000 | 86 % | 16.5 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | bope_then_pick | D | 500 | 5 % | 0.7 | 0.0 % | 86 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | bope_then_pick | O | 500 | 76 % | 13.8 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v2_beta1 | D | 930 | 35 % | 1.6 | 0.0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v2_beta1 | O | 70 | 49 % | 3.0 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v3 | D | 829 | 43 % | 2.2 | 0.0 % | 0 % | 1 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v3 | O | 171 | 60 % | 4.2 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v3_knownS | D | 827 | 23 % | 0.7 | 0.0 % | 20 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v3_knownS | O | 173 | 63 % | 4.1 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v3_sparse | D | 805 | 46 % | 2.6 | 0.0 % | 17 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v3_sparse | O | 195 | 63 % | 4.1 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 33 % | 1.5 | 0.0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | pbo_v3 | D | 1000 | 34 % | 1.7 | 0.0 % | 0 % | 4 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 39 % | 1.9 | 0.0 % | 2 % | 3 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 34 % | 1.6 | 0.0 % | 4 % | 1 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 40 % | 2.0 | 0.0 % | 0 % | 1 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 31 % | 1.0 | 0.0 % | 18 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 60 % | 4.5 | 0.0 % | 6 % | 1 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | bope | O | 1000 | 85 % | 15.1 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | bope_then_pick | D | 500 | 16 % | 0.7 | 0.0 % | 88 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | bope_then_pick | O | 500 | 75 % | 12.5 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v2_beta1 | D | 969 | 32 % | 1.4 | 0.0 % | 5 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v2_beta1 | O | 31 | 52 % | 3.1 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v3 | D | 815 | 41 % | 1.9 | 0.0 % | 2 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v3 | O | 185 | 64 % | 4.4 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v3_knownS | D | 816 | 28 % | 0.9 | 0.0 % | 20 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v3_knownS | O | 184 | 64 % | 4.3 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v3_sparse | D | 806 | 48 % | 2.6 | 0.0 % | 25 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v3_sparse | O | 194 | 65 % | 4.3 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 34 % | 1.6 | 0.0 % | 4 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | pbo_v3 | D | 1000 | 39 % | 1.8 | 0.0 % | 6 % | 4 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 39 % | 1.9 | 0.0 % | 3 % | 5 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 33 % | 1.5 | 0.0 % | 9 % | 3 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 42 % | 2.2 | 0.0 % | 5 % | 2 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 32 % | 1.0 | 0.0 % | 14 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 50 % | 3.1 | 0.0 % | 12 % | 3 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | bope | O | 1000 | 85 % | 14.2 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | bope_then_pick | D | 500 | 22 % | 0.4 | 0.0 % | 86 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | bope_then_pick | O | 500 | 78 % | 13.0 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | D | 961 | 33 % | 1.3 | 0.0 % | 11 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | O | 39 | 64 % | 5.0 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v3 | D | 817 | 33 % | 1.1 | 0.0 % | 7 % | 1 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v3 | O | 183 | 61 % | 3.7 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v3_knownS | D | 816 | 23 % | 0.8 | 0.0 % | 15 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v3_knownS | O | 184 | 60 % | 3.5 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v3_sparse | D | 801 | 39 % | 1.5 | 0.0 % | 22 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v3_sparse | O | 199 | 61 % | 3.8 | 0.0 % | 0 % | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 32 % | 1.0 | 0.0 % | 9 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v3 | D | 1000 | 34 % | 1.4 | 0.0 % | 10 % | 5 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 40 % | 1.6 | 0.0 % | 12 % | 8 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 35 % | 1.5 | 0.0 % | 9 % | 4 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 45 % | 2.2 | 0.0 % | 14 % | 2 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 41 % | 1.5 | 0.0 % | 18 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 51 % | 3.2 | 0.0 % | 18 % | 2 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | bope | O | 1000 | 79 % | 25.6 | 0.0 % | 0 % | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | bope_then_pick | D | 500 | 23 % | 0.4 | 0.0 % | 76 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | bope_then_pick | O | 500 | 71 % | 23.7 | 0.0 % | 0 % | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | ours_v2_beta1 | D | 803 | 32 % | 1.6 | 0.0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | ours_v2_beta1 | O | 197 | 84 % | 6.3 | 0.0 % | 0 % | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | ours_v3 | D | 896 | 45 % | 2.2 | 0.0 % | 0 % | 1 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | ours_v3 | O | 104 | 65 % | 4.8 | 0.0 % | 0 % | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | ours_v3_knownS | D | 854 | 21 % | 0.7 | 0.0 % | 16 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | ours_v3_knownS | O | 146 | 55 % | 3.7 | 0.0 % | 0 % | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | ours_v3_sparse | D | 866 | 61 % | 4.8 | 0.0 % | 14 % | 2 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | ours_v3_sparse | O | 134 | 61 % | 4.3 | 0.0 % | 0 % | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 35 % | 1.5 | 0.0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | pbo_v3 | D | 1000 | 37 % | 1.4 | 0.0 % | 0 % | 1 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 34 % | 1.3 | 0.0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 39 % | 1.7 | 0.0 % | 2 % | 1 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 41 % | 2.1 | 0.0 % | 0 % | 2 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 29 % | 0.9 | 0.0 % | 12 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 61 % | 5.0 | 0.0 % | 3 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | bope | O | 1000 | 77 % | 26.5 | 0.0 % | 0 % | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | bope_then_pick | D | 500 | 16 % | 0.7 | 0.0 % | 85 % | 8 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | bope_then_pick | O | 500 | 64 % | 16.9 | 0.0 % | 0 % | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | ours_v2_beta1 | D | 893 | 36 % | 1.7 | 0.0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | ours_v2_beta1 | O | 107 | 93 % | 7.5 | 0.0 % | 0 % | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | ours_v3 | D | 870 | 46 % | 2.4 | 0.0 % | 0 % | 3 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | ours_v3 | O | 130 | 60 % | 4.4 | 0.0 % | 0 % | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | ours_v3_knownS | D | 844 | 32 % | 0.9 | 0.0 % | 25 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | ours_v3_knownS | O | 156 | 58 % | 3.7 | 0.0 % | 0 % | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | ours_v3_sparse | D | 847 | 58 % | 4.6 | 0.0 % | 24 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | ours_v3_sparse | O | 153 | 58 % | 4.1 | 0.0 % | 0 % | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 38 % | 1.8 | 0.0 % | 1 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | pbo_v3 | D | 1000 | 38 % | 1.9 | 0.0 % | 0 % | 3 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 38 % | 1.9 | 0.0 % | 0 % | 2 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 38 % | 1.7 | 0.0 % | 5 % | 2 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 42 % | 2.1 | 0.0 % | 1 % | 2 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 28 % | 0.8 | 0.0 % | 20 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 53 % | 3.5 | 0.0 % | 7 % | 1 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | bope | O | 1000 | 74 % | 29.1 | 0.0 % | 0 % | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | bope_then_pick | D | 500 | 23 % | 0.8 | 0.0 % | 87 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | bope_then_pick | O | 500 | 64 % | 18.3 | 0.0 % | 0 % | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | ours_v2_beta1 | D | 929 | 33 % | 1.5 | 0.0 % | 4 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | ours_v2_beta1 | O | 71 | 90 % | 12.0 | 0.0 % | 0 % | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | ours_v3 | D | 864 | 50 % | 3.0 | 0.0 % | 5 % | 2 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | ours_v3 | O | 136 | 74 % | 5.9 | 0.0 % | 0 % | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | ours_v3_knownS | D | 862 | 24 % | 0.9 | 0.0 % | 18 % | 1 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | ours_v3_knownS | O | 138 | 71 % | 5.1 | 0.0 % | 0 % | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | ours_v3_sparse | D | 838 | 35 % | 1.5 | 0.0 % | 15 % | 1 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | ours_v3_sparse | O | 162 | 60 % | 4.5 | 0.0 % | 0 % | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 35 % | 1.5 | 0.0 % | 4 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | pbo_v3 | D | 1000 | 38 % | 1.8 | 0.0 % | 5 % | 4 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 37 % | 1.6 | 0.0 % | 6 % | 5 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 34 % | 1.5 | 0.0 % | 10 % | 7 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 38 % | 1.7 | 0.0 % | 4 % | 2 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 31 % | 1.0 | 0.0 % | 18 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 50 % | 2.9 | 0.0 % | 9 % | 1 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | bope | O | 1000 | 77 % | 24.2 | 0.0 % | 0 % | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | bope_then_pick | D | 500 | 22 % | 1.0 | 0.0 % | 89 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | bope_then_pick | O | 500 | 68 % | 18.8 | 0.0 % | 0 % | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1 | D | 960 | 32 % | 0.9 | 0.0 % | 16 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1 | O | 40 | 92 % | 17.5 | 0.0 % | 0 % | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v3 | D | 854 | 47 % | 2.1 | 0.0 % | 12 % | 7 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v3 | O | 146 | 73 % | 6.6 | 0.0 % | 0 % | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v3_knownS | D | 851 | 31 % | 0.6 | 0.0 % | 23 % | 4 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v3_knownS | O | 149 | 74 % | 6.5 | 0.0 % | 0 % | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v3_sparse | D | 828 | 36 % | 1.1 | 0.0 % | 23 % | 2 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v3_sparse | O | 172 | 66 % | 4.4 | 0.0 % | 0 % | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v2_beta1 | D | 1000 | 32 % | 0.9 | 0.0 % | 12 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v3 | D | 1000 | 34 % | 1.1 | 0.0 % | 13 % | 5 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 36 % | 1.1 | 0.0 % | 19 % | 6 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v3_sparse | D | 1000 | 31 % | 1.0 | 0.0 % | 12 % | 4 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v3 | D | 1000 | 55 % | 4.5 | 0.0 % | 25 % | 7 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 28 % | 0.7 | 0.0 % | 23 % | 1 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v3_sparse | D | 1000 | 55 % | 4.3 | 0.0 % | 28 % | 6 % |

**Binned reliability, all O-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 16318 | 0.001 | 0.001 | -0.04 |
| [0.02, 0.10) | 2128 | 0.053 | 0.042 | -2.28 |
| [0.10, 0.30) | 2562 | 0.193 | 0.174 | -2.47 |
| [0.30, 0.50) | 1831 | 0.394 | 0.391 | -0.29 |
| [0.50, 0.70) | 1803 | 0.609 | 0.619 | +0.91 |
| [0.70, 0.90) | 2517 | 0.809 | 0.801 | -0.95 |
| [0.90, 0.98) | 2284 | 0.947 | 0.951 | +0.83 |
| [0.98, 1.00) | 17432 | 0.999 | 0.999 | +1.45 |

**Binned reliability, all D-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 30824 | 0.003 | 0.002 | -0.79 |
| [0.02, 0.10) | 12549 | 0.055 | 0.048 | -3.54 |
| [0.10, 0.30) | 26187 | 0.205 | 0.199 | -2.60 |
| [0.30, 0.50) | 53554 | 0.415 | 0.435 | +9.62 |
| [0.50, 0.70) | 54569 | 0.585 | 0.599 | +6.76 |
| [0.70, 0.90) | 26311 | 0.794 | 0.790 | -1.64 |
| [0.90, 0.98) | 12699 | 0.945 | 0.944 | -0.34 |
| [0.98, 1.00) | 35432 | 0.998 | 0.998 | +2.93 |

## C. Information access and budgets — FAIL

- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s0.json: 67 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s1.json: 67 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s2.json: 67 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s3.json: 67 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s4.json: 67 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s5.json: 67 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s6.json: 67 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s7.json: 67 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s8.json: 67 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__bope_then_pick__b100__s9.json: 67 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__ours_v3__b100__s8.json: 90 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__ours_v3_knownS__b100__s0.json: 91 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__ours_v3_knownS__b100__s1.json: 88 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__ours_v3_knownS__b100__s2.json: 90 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__ours_v3_knownS__b100__s3.json: 85 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__ours_v3_knownS__b100__s4.json: 91 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__ours_v3_knownS__b100__s5.json: 89 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__ours_v3_knownS__b100__s6.json: 82 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__ours_v3_knownS__b100__s7.json: 91 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__ours_v3_knownS__b100__s8.json: 86 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__ours_v3_sparse__b100__s0.json: 89 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__ours_v3_sparse__b100__s1.json: 91 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__ours_v3_sparse__b100__s2.json: 86 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__ours_v3_sparse__b100__s3.json: 90 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__ours_v3_sparse__b100__s4.json: 91 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__ours_v3_sparse__b100__s6.json: 90 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__ours_v3_sparse__b100__s8.json: 90 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__ours_v3_sparse__b100__s9.json: 91 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__sim_design_composite_v3__b100__s2.json: 91 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__sim_design_composite_v3__b100__s7.json: 91 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__sim_design_composite_v3_knownS__b100__s1.json: 89 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__sim_design_composite_v3_knownS__b100__s2.json: 86 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__sim_design_composite_v3_knownS__b100__s3.json: 86 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__sim_design_composite_v3_knownS__b100__s4.json: 88 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__sim_design_composite_v3_knownS__b100__s5.json: 81 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__sim_design_composite_v3_knownS__b100__s6.json: 87 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__sim_design_composite_v3_knownS__b100__s7.json: 81 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__sim_design_composite_v3_knownS__b100__s8.json: 85 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__sim_design_composite_v3_knownS__b100__s9.json: 90 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__sim_design_composite_v3_sparse__b100__s1.json: 90 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__sim_design_composite_v3_sparse__b100__s5.json: 91 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.504_L20_6d3300__sim_design_composite_v3_sparse__b100__s8.json: 91 simulations, protocol says 92
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s0.json: 47 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s1.json: 47 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s2.json: 47 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s3.json: 47 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s4.json: 47 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s5.json: 47 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s6.json: 47 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s7.json: 47 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s8.json: 47 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__bope_then_pick__b100__s9.json: 47 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3__b100__s0.json: 71 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3__b100__s3.json: 71 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3__b100__s4.json: 68 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3__b100__s6.json: 67 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3__b100__s8.json: 70 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3_knownS__b100__s0.json: 67 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3_knownS__b100__s1.json: 63 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3_knownS__b100__s2.json: 69 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3_knownS__b100__s3.json: 66 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3_knownS__b100__s4.json: 64 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3_knownS__b100__s5.json: 63 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3_knownS__b100__s6.json: 70 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3_knownS__b100__s7.json: 67 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3_knownS__b100__s8.json: 60 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3_knownS__b100__s9.json: 70 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3_sparse__b100__s0.json: 49 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3_sparse__b100__s2.json: 70 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3_sparse__b100__s3.json: 60 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3_sparse__b100__s4.json: 71 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3_sparse__b100__s5.json: 71 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3_sparse__b100__s7.json: 64 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3_sparse__b100__s8.json: 67 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__ours_v3_sparse__b100__s9.json: 69 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3__b100__s0.json: 70 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3__b100__s2.json: 71 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3__b100__s3.json: 71 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3__b100__s5.json: 71 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3__b100__s6.json: 69 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3__b100__s7.json: 71 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3__b100__s8.json: 66 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3_knownS__b100__s0.json: 64 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3_knownS__b100__s1.json: 67 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3_knownS__b100__s2.json: 69 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3_knownS__b100__s3.json: 65 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3_knownS__b100__s4.json: 65 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3_knownS__b100__s5.json: 71 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3_knownS__b100__s6.json: 70 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3_knownS__b100__s7.json: 68 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3_knownS__b100__s8.json: 64 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3_knownS__b100__s9.json: 71 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3_sparse__b100__s0.json: 69 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3_sparse__b100__s1.json: 68 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3_sparse__b100__s2.json: 67 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3_sparse__b100__s3.json: 68 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3_sparse__b100__s4.json: 67 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3_sparse__b100__s5.json: 70 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3_sparse__b100__s6.json: 69 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3_sparse__b100__s7.json: 62 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.564_L10_b00f0a__sim_design_composite_v3_sparse__b100__s9.json: 67 simulations, protocol says 72
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s0.json: 35 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s1.json: 35 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s2.json: 35 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s3.json: 35 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s4.json: 35 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s5.json: 35 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s6.json: 35 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s7.json: 35 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s8.json: 35 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__bope_then_pick__b100__s9.json: 35 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3__b100__s0.json: 57 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3__b100__s1.json: 58 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3__b100__s2.json: 47 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3__b100__s3.json: 51 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3__b100__s4.json: 52 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3__b100__s5.json: 55 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3__b100__s6.json: 53 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3__b100__s7.json: 54 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3__b100__s8.json: 51 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3__b100__s9.json: 58 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_knownS__b100__s0.json: 56 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_knownS__b100__s1.json: 54 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_knownS__b100__s2.json: 55 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_knownS__b100__s3.json: 56 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_knownS__b100__s4.json: 49 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_knownS__b100__s5.json: 54 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_knownS__b100__s6.json: 57 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_knownS__b100__s7.json: 56 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_knownS__b100__s8.json: 53 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_knownS__b100__s9.json: 50 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_sparse__b100__s0.json: 58 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_sparse__b100__s1.json: 58 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_sparse__b100__s2.json: 56 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_sparse__b100__s3.json: 57 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_sparse__b100__s4.json: 51 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_sparse__b100__s5.json: 55 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_sparse__b100__s6.json: 56 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_sparse__b100__s7.json: 54 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_sparse__b100__s8.json: 52 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__ours_v3_sparse__b100__s9.json: 57 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3__b100__s0.json: 47 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3__b100__s1.json: 50 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3__b100__s2.json: 49 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3__b100__s3.json: 49 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3__b100__s4.json: 51 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3__b100__s5.json: 55 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3__b100__s6.json: 54 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3__b100__s7.json: 51 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3__b100__s8.json: 49 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3__b100__s9.json: 54 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_knownS__b100__s0.json: 49 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_knownS__b100__s1.json: 51 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_knownS__b100__s2.json: 53 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_knownS__b100__s3.json: 43 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_knownS__b100__s4.json: 46 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_knownS__b100__s5.json: 46 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_knownS__b100__s6.json: 51 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_knownS__b100__s7.json: 48 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_knownS__b100__s8.json: 48 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_knownS__b100__s9.json: 51 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_sparse__b100__s0.json: 54 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_sparse__b100__s1.json: 46 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_sparse__b100__s2.json: 52 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_sparse__b100__s3.json: 47 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_sparse__b100__s4.json: 49 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_sparse__b100__s5.json: 56 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_sparse__b100__s6.json: 39 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_sparse__b100__s7.json: 55 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_sparse__b100__s8.json: 47 simulations, protocol says 60
- **FAIL** RE33_chebyshev_bump_lam0.821_dnat_b026bf__sim_design_composite_v3_sparse__b100__s9.json: 50 simulations, protocol says 60
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s0.json: 127 simulations, protocol says 152
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s1.json: 127 simulations, protocol says 152
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s2.json: 127 simulations, protocol says 152
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s3.json: 127 simulations, protocol says 152
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s4.json: 127 simulations, protocol says 152
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s5.json: 127 simulations, protocol says 152
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s6.json: 127 simulations, protocol says 152
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s7.json: 127 simulations, protocol says 152
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s8.json: 127 simulations, protocol says 152
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__bope_then_pick__b100__s9.json: 127 simulations, protocol says 152
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__ours_v3_knownS__b100__s0.json: 150 simulations, protocol says 152
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__ours_v3_knownS__b100__s1.json: 137 simulations, protocol says 152
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__ours_v3_knownS__b100__s2.json: 150 simulations, protocol says 152
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__ours_v3_knownS__b100__s3.json: 148 simulations, protocol says 152
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__ours_v3_knownS__b100__s4.json: 137 simulations, protocol says 152
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__ours_v3_knownS__b100__s5.json: 147 simulations, protocol says 152
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__ours_v3_knownS__b100__s6.json: 144 simulations, protocol says 152
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__ours_v3_knownS__b100__s7.json: 150 simulations, protocol says 152
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__ours_v3_knownS__b100__s8.json: 151 simulations, protocol says 152
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__ours_v3_knownS__b100__s9.json: 149 simulations, protocol says 152
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__ours_v3_sparse__b100__s1.json: 149 simulations, protocol says 152
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__ours_v3_sparse__b100__s2.json: 150 simulations, protocol says 152
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__ours_v3_sparse__b100__s3.json: 151 simulations, protocol says 152
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__ours_v3_sparse__b100__s4.json: 141 simulations, protocol says 152
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__ours_v3_sparse__b100__s7.json: 149 simulations, protocol says 152
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__ours_v3_sparse__b100__s8.json: 150 simulations, protocol says 152
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__ours_v3_sparse__b100__s9.json: 151 simulations, protocol says 152
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__sim_design_composite_v3_knownS__b100__s0.json: 150 simulations, protocol says 152
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__sim_design_composite_v3_knownS__b100__s1.json: 145 simulations, protocol says 152
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__sim_design_composite_v3_knownS__b100__s2.json: 148 simulations, protocol says 152
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__sim_design_composite_v3_knownS__b100__s3.json: 149 simulations, protocol says 152
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__sim_design_composite_v3_knownS__b100__s4.json: 150 simulations, protocol says 152
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__sim_design_composite_v3_knownS__b100__s5.json: 144 simulations, protocol says 152
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__sim_design_composite_v3_knownS__b100__s6.json: 151 simulations, protocol says 152
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__sim_design_composite_v3_knownS__b100__s7.json: 151 simulations, protocol says 152
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__sim_design_composite_v3_knownS__b100__s8.json: 149 simulations, protocol says 152
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__sim_design_composite_v3_knownS__b100__s9.json: 148 simulations, protocol says 152
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__sim_design_composite_v3_sparse__b100__s3.json: 150 simulations, protocol says 152
- **FAIL** RE34_chebyshev_bump_lam2.72_L50_9e563e__sim_design_composite_v3_sparse__b100__s6.json: 151 simulations, protocol says 152
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s0.json: 67 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s1.json: 67 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s2.json: 67 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s3.json: 67 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s4.json: 67 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s5.json: 67 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s6.json: 67 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s7.json: 67 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s8.json: 67 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__bope_then_pick__b100__s9.json: 67 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__ours_v3_knownS__b100__s0.json: 86 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__ours_v3_knownS__b100__s1.json: 83 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__ours_v3_knownS__b100__s2.json: 86 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__ours_v3_knownS__b100__s3.json: 83 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__ours_v3_knownS__b100__s4.json: 84 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__ours_v3_knownS__b100__s5.json: 84 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__ours_v3_knownS__b100__s6.json: 88 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__ours_v3_knownS__b100__s7.json: 82 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__ours_v3_knownS__b100__s8.json: 79 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__ours_v3_knownS__b100__s9.json: 85 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__ours_v3_sparse__b100__s0.json: 87 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__ours_v3_sparse__b100__s1.json: 87 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__ours_v3_sparse__b100__s2.json: 89 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__ours_v3_sparse__b100__s4.json: 86 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__ours_v3_sparse__b100__s6.json: 89 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__ours_v3_sparse__b100__s7.json: 89 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__ours_v3_sparse__b100__s9.json: 87 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3__b100__s6.json: 91 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3_knownS__b100__s0.json: 83 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3_knownS__b100__s1.json: 84 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3_knownS__b100__s2.json: 86 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3_knownS__b100__s3.json: 86 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3_knownS__b100__s4.json: 85 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3_knownS__b100__s5.json: 77 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3_knownS__b100__s6.json: 83 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3_knownS__b100__s7.json: 86 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3_knownS__b100__s8.json: 77 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3_knownS__b100__s9.json: 83 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3_sparse__b100__s0.json: 85 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3_sparse__b100__s1.json: 89 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3_sparse__b100__s3.json: 90 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3_sparse__b100__s4.json: 91 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3_sparse__b100__s5.json: 91 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3_sparse__b100__s6.json: 88 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3_sparse__b100__s7.json: 91 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3_sparse__b100__s8.json: 90 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.8_L20_b8a32d__sim_design_composite_v3_sparse__b100__s9.json: 88 simulations, protocol says 92
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s0.json: 47 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s1.json: 47 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s2.json: 47 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s3.json: 47 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s4.json: 47 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s5.json: 47 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s6.json: 47 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s7.json: 47 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s8.json: 47 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__bope_then_pick__b100__s9.json: 47 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3__b100__s0.json: 69 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3__b100__s2.json: 69 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3__b100__s3.json: 70 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3__b100__s4.json: 68 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3__b100__s5.json: 70 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3__b100__s6.json: 71 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3__b100__s8.json: 66 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3__b100__s9.json: 71 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_knownS__b100__s0.json: 66 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_knownS__b100__s1.json: 65 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_knownS__b100__s2.json: 58 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_knownS__b100__s3.json: 65 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_knownS__b100__s4.json: 67 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_knownS__b100__s5.json: 60 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_knownS__b100__s6.json: 59 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_knownS__b100__s7.json: 63 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_knownS__b100__s8.json: 66 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_knownS__b100__s9.json: 60 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_sparse__b100__s0.json: 68 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_sparse__b100__s1.json: 68 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_sparse__b100__s2.json: 70 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_sparse__b100__s3.json: 68 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_sparse__b100__s4.json: 65 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_sparse__b100__s5.json: 57 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_sparse__b100__s6.json: 70 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_sparse__b100__s7.json: 69 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_sparse__b100__s8.json: 56 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__ours_v3_sparse__b100__s9.json: 66 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3__b100__s0.json: 68 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3__b100__s1.json: 70 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3__b100__s2.json: 70 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3__b100__s3.json: 68 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3__b100__s4.json: 67 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3__b100__s5.json: 69 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3__b100__s6.json: 69 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3__b100__s7.json: 70 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3__b100__s8.json: 67 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3__b100__s9.json: 67 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_knownS__b100__s0.json: 70 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_knownS__b100__s1.json: 63 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_knownS__b100__s2.json: 65 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_knownS__b100__s3.json: 60 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_knownS__b100__s4.json: 64 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_knownS__b100__s5.json: 65 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_knownS__b100__s6.json: 67 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_knownS__b100__s7.json: 65 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_knownS__b100__s8.json: 64 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_knownS__b100__s9.json: 66 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_sparse__b100__s0.json: 66 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_sparse__b100__s1.json: 66 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_sparse__b100__s2.json: 68 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_sparse__b100__s3.json: 65 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_sparse__b100__s4.json: 70 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_sparse__b100__s5.json: 67 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_sparse__b100__s6.json: 62 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_sparse__b100__s7.json: 67 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_sparse__b100__s8.json: 64 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam2.99_L10_9a31e9__sim_design_composite_v3_sparse__b100__s9.json: 69 simulations, protocol says 72
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s0.json: 37 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s1.json: 37 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s2.json: 37 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s3.json: 37 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s4.json: 37 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s5.json: 37 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s6.json: 37 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s7.json: 37 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s8.json: 37 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__bope_then_pick__b100__s9.json: 37 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3__b100__s0.json: 58 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3__b100__s1.json: 55 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3__b100__s2.json: 59 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3__b100__s3.json: 54 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3__b100__s4.json: 57 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3__b100__s5.json: 61 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3__b100__s6.json: 57 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3__b100__s7.json: 56 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3__b100__s8.json: 56 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3__b100__s9.json: 55 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3_knownS__b100__s0.json: 56 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3_knownS__b100__s1.json: 52 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3_knownS__b100__s2.json: 58 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3_knownS__b100__s3.json: 58 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3_knownS__b100__s4.json: 56 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3_knownS__b100__s5.json: 55 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3_knownS__b100__s6.json: 56 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3_knownS__b100__s7.json: 59 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3_knownS__b100__s8.json: 53 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3_knownS__b100__s9.json: 52 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3_sparse__b100__s0.json: 50 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3_sparse__b100__s1.json: 54 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3_sparse__b100__s3.json: 57 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3_sparse__b100__s4.json: 60 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3_sparse__b100__s5.json: 51 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3_sparse__b100__s6.json: 54 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3_sparse__b100__s7.json: 56 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3_sparse__b100__s8.json: 53 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__ours_v3_sparse__b100__s9.json: 57 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3__b100__s0.json: 54 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3__b100__s1.json: 37 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3__b100__s2.json: 46 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3__b100__s3.json: 56 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3__b100__s4.json: 54 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3__b100__s5.json: 52 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3__b100__s6.json: 55 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3__b100__s7.json: 40 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3__b100__s8.json: 53 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3__b100__s9.json: 58 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_knownS__b100__s0.json: 55 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_knownS__b100__s1.json: 52 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_knownS__b100__s2.json: 56 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_knownS__b100__s3.json: 49 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_knownS__b100__s4.json: 55 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_knownS__b100__s5.json: 56 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_knownS__b100__s6.json: 53 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_knownS__b100__s7.json: 57 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_knownS__b100__s8.json: 43 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_knownS__b100__s9.json: 55 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_sparse__b100__s0.json: 57 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_sparse__b100__s1.json: 51 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_sparse__b100__s2.json: 47 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_sparse__b100__s3.json: 54 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_sparse__b100__s4.json: 54 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_sparse__b100__s5.json: 51 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_sparse__b100__s6.json: 47 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_sparse__b100__s7.json: 56 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_sparse__b100__s8.json: 56 simulations, protocol says 62
- **FAIL** RE34_chebyshev_bump_lam3.28_dnat_7668b1__sim_design_composite_v3_sparse__b100__s9.json: 52 simulations, protocol says 62
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s0.json: 127 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s1.json: 127 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s2.json: 127 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s3.json: 127 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s4.json: 127 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s5.json: 127 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s6.json: 127 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s7.json: 127 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s8.json: 127 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__bope_then_pick__b100__s9.json: 127 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__ours_v3__b100__s1.json: 147 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__ours_v3__b100__s4.json: 151 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__ours_v3__b100__s5.json: 150 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__ours_v3__b100__s6.json: 151 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__ours_v3__b100__s9.json: 150 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__ours_v3_knownS__b100__s0.json: 150 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__ours_v3_knownS__b100__s1.json: 149 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__ours_v3_knownS__b100__s2.json: 147 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__ours_v3_knownS__b100__s4.json: 151 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__ours_v3_knownS__b100__s5.json: 150 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__ours_v3_knownS__b100__s6.json: 150 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__ours_v3_knownS__b100__s7.json: 146 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__ours_v3_knownS__b100__s8.json: 145 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__ours_v3_knownS__b100__s9.json: 150 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__ours_v3_sparse__b100__s0.json: 149 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__ours_v3_sparse__b100__s2.json: 151 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__ours_v3_sparse__b100__s3.json: 151 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__ours_v3_sparse__b100__s6.json: 151 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__ours_v3_sparse__b100__s8.json: 151 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__sim_design_composite_v3__b100__s1.json: 151 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__sim_design_composite_v3__b100__s2.json: 146 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__sim_design_composite_v3__b100__s3.json: 150 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__sim_design_composite_v3__b100__s9.json: 151 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__sim_design_composite_v3_knownS__b100__s0.json: 151 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__sim_design_composite_v3_knownS__b100__s2.json: 150 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__sim_design_composite_v3_knownS__b100__s5.json: 149 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__sim_design_composite_v3_knownS__b100__s6.json: 146 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__sim_design_composite_v3_knownS__b100__s7.json: 147 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__sim_design_composite_v3_knownS__b100__s9.json: 151 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__sim_design_composite_v3_sparse__b100__s1.json: 151 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__sim_design_composite_v3_sparse__b100__s2.json: 151 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__sim_design_composite_v3_sparse__b100__s4.json: 151 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.893_L50_ca87ff__sim_design_composite_v3_sparse__b100__s5.json: 151 simulations, protocol says 152
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s0.json: 67 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s1.json: 67 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s2.json: 67 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s3.json: 67 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s4.json: 67 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s5.json: 67 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s6.json: 67 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s7.json: 67 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s8.json: 67 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__bope_then_pick__b100__s9.json: 67 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__ours_v3__b100__s3.json: 91 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__ours_v3__b100__s5.json: 91 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__ours_v3_knownS__b100__s0.json: 85 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__ours_v3_knownS__b100__s1.json: 85 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__ours_v3_knownS__b100__s2.json: 88 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__ours_v3_knownS__b100__s3.json: 83 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__ours_v3_knownS__b100__s4.json: 87 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__ours_v3_knownS__b100__s5.json: 82 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__ours_v3_knownS__b100__s6.json: 80 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__ours_v3_knownS__b100__s7.json: 82 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__ours_v3_knownS__b100__s8.json: 83 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__ours_v3_knownS__b100__s9.json: 81 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__ours_v3_sparse__b100__s0.json: 90 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__ours_v3_sparse__b100__s1.json: 90 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__ours_v3_sparse__b100__s2.json: 90 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__ours_v3_sparse__b100__s3.json: 91 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__ours_v3_sparse__b100__s6.json: 91 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__ours_v3_sparse__b100__s7.json: 88 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__ours_v3_sparse__b100__s9.json: 89 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3__b100__s0.json: 90 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3__b100__s3.json: 91 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3__b100__s5.json: 91 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3__b100__s7.json: 88 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3__b100__s8.json: 91 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3_knownS__b100__s0.json: 84 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3_knownS__b100__s1.json: 89 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3_knownS__b100__s2.json: 82 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3_knownS__b100__s3.json: 91 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3_knownS__b100__s4.json: 76 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3_knownS__b100__s5.json: 86 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3_knownS__b100__s6.json: 84 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3_knownS__b100__s7.json: 83 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3_knownS__b100__s8.json: 85 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3_knownS__b100__s9.json: 88 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3_sparse__b100__s1.json: 83 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3_sparse__b100__s2.json: 86 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3_sparse__b100__s3.json: 91 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3_sparse__b100__s4.json: 86 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3_sparse__b100__s5.json: 78 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3_sparse__b100__s6.json: 91 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3_sparse__b100__s7.json: 89 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3_sparse__b100__s8.json: 90 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.973_L20_0a186a__sim_design_composite_v3_sparse__b100__s9.json: 84 simulations, protocol says 92
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s0.json: 47 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s1.json: 47 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s2.json: 47 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s3.json: 47 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s4.json: 47 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s5.json: 47 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s6.json: 47 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s7.json: 47 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s8.json: 47 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__bope_then_pick__b100__s9.json: 47 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3__b100__s1.json: 69 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3__b100__s2.json: 69 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3__b100__s3.json: 70 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3__b100__s4.json: 67 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3__b100__s5.json: 71 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3__b100__s6.json: 71 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3__b100__s7.json: 71 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3__b100__s8.json: 68 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3__b100__s9.json: 71 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3_knownS__b100__s0.json: 61 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3_knownS__b100__s1.json: 68 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3_knownS__b100__s2.json: 66 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3_knownS__b100__s3.json: 67 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3_knownS__b100__s4.json: 65 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3_knownS__b100__s5.json: 65 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3_knownS__b100__s6.json: 64 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3_knownS__b100__s7.json: 68 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3_knownS__b100__s8.json: 61 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3_knownS__b100__s9.json: 59 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3_sparse__b100__s1.json: 70 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3_sparse__b100__s2.json: 69 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3_sparse__b100__s3.json: 55 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3_sparse__b100__s4.json: 68 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3_sparse__b100__s5.json: 69 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3_sparse__b100__s6.json: 64 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3_sparse__b100__s7.json: 66 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3_sparse__b100__s8.json: 65 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__ours_v3_sparse__b100__s9.json: 69 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3__b100__s0.json: 66 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3__b100__s1.json: 69 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3__b100__s2.json: 67 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3__b100__s3.json: 70 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3__b100__s4.json: 70 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3__b100__s5.json: 70 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3__b100__s6.json: 68 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3__b100__s7.json: 71 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3__b100__s8.json: 70 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3__b100__s9.json: 68 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_knownS__b100__s0.json: 64 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_knownS__b100__s1.json: 63 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_knownS__b100__s2.json: 62 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_knownS__b100__s3.json: 69 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_knownS__b100__s4.json: 48 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_knownS__b100__s5.json: 62 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_knownS__b100__s6.json: 66 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_knownS__b100__s7.json: 65 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_knownS__b100__s8.json: 64 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_knownS__b100__s9.json: 59 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_sparse__b100__s0.json: 59 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_sparse__b100__s1.json: 68 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_sparse__b100__s2.json: 67 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_sparse__b100__s3.json: 60 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_sparse__b100__s4.json: 71 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_sparse__b100__s5.json: 61 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_sparse__b100__s6.json: 63 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_sparse__b100__s7.json: 65 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_sparse__b100__s8.json: 67 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam0.996_L10_f33c1c__sim_design_composite_v3_sparse__b100__s9.json: 71 simulations, protocol says 72
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s0.json: 41 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s1.json: 41 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s2.json: 41 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s3.json: 41 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s4.json: 41 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s5.json: 41 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s6.json: 41 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s7.json: 41 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s8.json: 41 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__bope_then_pick__b100__s9.json: 41 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3__b100__s0.json: 61 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3__b100__s1.json: 62 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3__b100__s2.json: 61 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3__b100__s3.json: 61 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3__b100__s5.json: 60 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3__b100__s6.json: 59 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3__b100__s7.json: 65 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3__b100__s8.json: 63 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3__b100__s9.json: 61 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s0.json: 61 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s1.json: 63 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s2.json: 58 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s3.json: 52 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s4.json: 49 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s5.json: 60 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s6.json: 60 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s7.json: 58 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s8.json: 60 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_knownS__b100__s9.json: 58 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s0.json: 44 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s1.json: 61 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s2.json: 55 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s3.json: 56 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s4.json: 65 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s5.json: 56 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s6.json: 56 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s7.json: 54 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s8.json: 61 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__ours_v3_sparse__b100__s9.json: 52 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s0.json: 62 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s1.json: 60 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s2.json: 55 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s3.json: 61 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s4.json: 62 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s5.json: 57 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s6.json: 49 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s7.json: 60 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s8.json: 58 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3__b100__s9.json: 59 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s0.json: 49 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s1.json: 50 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s2.json: 57 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s3.json: 62 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s4.json: 60 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s5.json: 53 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s6.json: 61 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s7.json: 63 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s8.json: 59 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_knownS__b100__s9.json: 61 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s0.json: 55 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s1.json: 55 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s2.json: 55 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s3.json: 56 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s4.json: 47 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s5.json: 63 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s6.json: 54 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s7.json: 54 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s8.json: 55 simulations, protocol says 66
- **FAIL** RE35_chebyshev_bump_lam1.09_dnat_711ec4__sim_design_composite_v3_sparse__b100__s9.json: 59 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s0.json: 127 simulations, protocol says 152
- **FAIL** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s1.json: 127 simulations, protocol says 152
- **FAIL** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s2.json: 127 simulations, protocol says 152
- **FAIL** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s3.json: 127 simulations, protocol says 152
- **FAIL** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s4.json: 127 simulations, protocol says 152
- **FAIL** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s5.json: 127 simulations, protocol says 152
- **FAIL** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s6.json: 127 simulations, protocol says 152
- **FAIL** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s7.json: 127 simulations, protocol says 152
- **FAIL** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s8.json: 127 simulations, protocol says 152
- **FAIL** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam4.15_L50_87df07__bope_then_pick__b100__s9.json: 127 simulations, protocol says 152
- **FAIL** RE41_chebyshev_bump_lam4.15_L50_87df07__ours_v3_knownS__b100__s4.json: 150 simulations, protocol says 152
- **FAIL** RE41_chebyshev_bump_lam4.15_L50_87df07__ours_v3_sparse__b100__s1.json: 149 simulations, protocol says 152
- **FAIL** RE41_chebyshev_bump_lam4.15_L50_87df07__ours_v3_sparse__b100__s4.json: 151 simulations, protocol says 152
- **FAIL** RE41_chebyshev_bump_lam4.15_L50_87df07__ours_v3_sparse__b100__s5.json: 150 simulations, protocol says 152
- **FAIL** RE41_chebyshev_bump_lam4.15_L50_87df07__ours_v3_sparse__b100__s7.json: 151 simulations, protocol says 152
- **FAIL** RE41_chebyshev_bump_lam4.15_L50_87df07__ours_v3_sparse__b100__s9.json: 151 simulations, protocol says 152
- **FAIL** RE41_chebyshev_bump_lam4.15_L50_87df07__sim_design_composite_v3__b100__s2.json: 151 simulations, protocol says 152
- **FAIL** RE41_chebyshev_bump_lam4.15_L50_87df07__sim_design_composite_v3_knownS__b100__s0.json: 149 simulations, protocol says 152
- **FAIL** RE41_chebyshev_bump_lam4.15_L50_87df07__sim_design_composite_v3_knownS__b100__s3.json: 149 simulations, protocol says 152
- **FAIL** RE41_chebyshev_bump_lam4.15_L50_87df07__sim_design_composite_v3_knownS__b100__s8.json: 151 simulations, protocol says 152
- **FAIL** RE41_chebyshev_bump_lam4.15_L50_87df07__sim_design_composite_v3_knownS__b100__s9.json: 150 simulations, protocol says 152
- **FAIL** RE41_chebyshev_bump_lam4.15_L50_87df07__sim_design_composite_v3_sparse__b100__s0.json: 151 simulations, protocol says 152
- **FAIL** RE41_chebyshev_bump_lam4.15_L50_87df07__sim_design_composite_v3_sparse__b100__s4.json: 149 simulations, protocol says 152
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s0.json: 67 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s1.json: 67 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s2.json: 67 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s3.json: 67 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s4.json: 67 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s5.json: 67 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s6.json: 67 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s7.json: 67 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s8.json: 67 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__bope_then_pick__b100__s9.json: 67 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__ours_v3_knownS__b100__s0.json: 85 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__ours_v3_knownS__b100__s1.json: 88 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__ours_v3_knownS__b100__s2.json: 88 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__ours_v3_knownS__b100__s3.json: 87 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__ours_v3_knownS__b100__s4.json: 89 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__ours_v3_knownS__b100__s5.json: 89 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__ours_v3_knownS__b100__s6.json: 81 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__ours_v3_knownS__b100__s7.json: 86 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__ours_v3_knownS__b100__s8.json: 89 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__ours_v3_knownS__b100__s9.json: 86 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__ours_v3_sparse__b100__s1.json: 90 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__ours_v3_sparse__b100__s4.json: 91 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__ours_v3_sparse__b100__s6.json: 91 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__ours_v3_sparse__b100__s7.json: 89 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v3__b100__s2.json: 91 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v3__b100__s5.json: 91 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v3__b100__s9.json: 91 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v3_knownS__b100__s0.json: 90 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v3_knownS__b100__s1.json: 89 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v3_knownS__b100__s2.json: 90 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v3_knownS__b100__s3.json: 89 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v3_knownS__b100__s4.json: 83 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v3_knownS__b100__s5.json: 85 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v3_knownS__b100__s6.json: 88 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v3_knownS__b100__s7.json: 80 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v3_knownS__b100__s8.json: 87 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v3_knownS__b100__s9.json: 86 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v3_sparse__b100__s2.json: 89 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v3_sparse__b100__s4.json: 91 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v3_sparse__b100__s5.json: 87 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v3_sparse__b100__s6.json: 90 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v3_sparse__b100__s7.json: 90 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.24_L20_f5af82__sim_design_composite_v3_sparse__b100__s8.json: 91 simulations, protocol says 92
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s0.json: 47 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s1.json: 47 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s2.json: 47 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s3.json: 47 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s4.json: 47 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s5.json: 47 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s6.json: 47 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s7.json: 47 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s8.json: 47 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__bope_then_pick__b100__s9.json: 47 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3__b100__s1.json: 69 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3__b100__s3.json: 70 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3__b100__s5.json: 68 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3__b100__s7.json: 68 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3__b100__s8.json: 69 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3__b100__s9.json: 70 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3_knownS__b100__s0.json: 68 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3_knownS__b100__s1.json: 68 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3_knownS__b100__s2.json: 69 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3_knownS__b100__s3.json: 64 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3_knownS__b100__s4.json: 67 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3_knownS__b100__s5.json: 67 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3_knownS__b100__s6.json: 65 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3_knownS__b100__s7.json: 64 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3_knownS__b100__s8.json: 67 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3_knownS__b100__s9.json: 68 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3_sparse__b100__s1.json: 69 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3_sparse__b100__s4.json: 71 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3_sparse__b100__s6.json: 68 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3_sparse__b100__s7.json: 69 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__ours_v3_sparse__b100__s8.json: 68 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3__b100__s0.json: 71 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3__b100__s1.json: 68 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3__b100__s2.json: 63 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3__b100__s4.json: 66 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3__b100__s5.json: 60 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3__b100__s6.json: 68 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3__b100__s7.json: 66 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3__b100__s8.json: 70 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3__b100__s9.json: 71 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3_knownS__b100__s0.json: 65 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3_knownS__b100__s1.json: 65 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3_knownS__b100__s2.json: 66 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3_knownS__b100__s3.json: 67 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3_knownS__b100__s4.json: 68 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3_knownS__b100__s5.json: 65 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3_knownS__b100__s6.json: 69 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3_knownS__b100__s7.json: 68 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3_knownS__b100__s8.json: 69 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3_knownS__b100__s9.json: 67 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3_sparse__b100__s1.json: 68 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3_sparse__b100__s2.json: 68 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3_sparse__b100__s3.json: 64 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3_sparse__b100__s4.json: 68 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3_sparse__b100__s5.json: 70 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3_sparse__b100__s6.json: 64 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3_sparse__b100__s7.json: 68 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam4.31_L10_54d0e0__sim_design_composite_v3_sparse__b100__s8.json: 69 simulations, protocol says 72
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s0.json: 41 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s1.json: 41 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s2.json: 41 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s3.json: 41 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s4.json: 41 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s5.json: 41 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s6.json: 41 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s7.json: 41 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s8.json: 41 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__bope_then_pick__b100__s9.json: 41 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3__b100__s0.json: 60 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3__b100__s1.json: 65 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3__b100__s2.json: 65 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3__b100__s3.json: 63 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3__b100__s4.json: 62 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3__b100__s5.json: 61 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3__b100__s6.json: 64 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3__b100__s7.json: 62 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3__b100__s8.json: 65 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3__b100__s9.json: 62 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_knownS__b100__s0.json: 58 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_knownS__b100__s1.json: 58 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_knownS__b100__s2.json: 58 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_knownS__b100__s3.json: 60 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_knownS__b100__s4.json: 54 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_knownS__b100__s5.json: 57 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_knownS__b100__s6.json: 57 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_knownS__b100__s7.json: 62 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_knownS__b100__s8.json: 60 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_knownS__b100__s9.json: 64 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_sparse__b100__s0.json: 62 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_sparse__b100__s1.json: 61 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_sparse__b100__s2.json: 58 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_sparse__b100__s3.json: 52 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_sparse__b100__s4.json: 60 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_sparse__b100__s5.json: 65 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_sparse__b100__s6.json: 56 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_sparse__b100__s7.json: 56 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_sparse__b100__s8.json: 57 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__ours_v3_sparse__b100__s9.json: 63 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3__b100__s0.json: 59 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3__b100__s1.json: 49 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3__b100__s2.json: 57 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3__b100__s3.json: 58 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3__b100__s4.json: 64 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3__b100__s5.json: 63 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3__b100__s6.json: 54 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3__b100__s7.json: 58 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3__b100__s8.json: 53 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3__b100__s9.json: 62 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_knownS__b100__s0.json: 58 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_knownS__b100__s1.json: 52 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_knownS__b100__s2.json: 63 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_knownS__b100__s3.json: 58 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_knownS__b100__s4.json: 54 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_knownS__b100__s5.json: 57 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_knownS__b100__s6.json: 55 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_knownS__b100__s7.json: 61 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_knownS__b100__s8.json: 61 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_knownS__b100__s9.json: 61 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_sparse__b100__s0.json: 61 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_sparse__b100__s1.json: 57 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_sparse__b100__s2.json: 63 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_sparse__b100__s3.json: 51 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_sparse__b100__s4.json: 55 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_sparse__b100__s5.json: 58 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_sparse__b100__s6.json: 62 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_sparse__b100__s7.json: 55 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_sparse__b100__s8.json: 61 simulations, protocol says 66
- **FAIL** RE41_chebyshev_bump_lam5.2_dnat_a8f0be__sim_design_composite_v3_sparse__b100__s9.json: 59 simulations, protocol says 66
- **FAIL** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s0.json: 127 simulations, protocol says 152
- **FAIL** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s1.json: 127 simulations, protocol says 152
- **FAIL** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s2.json: 127 simulations, protocol says 152
- **FAIL** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s3.json: 127 simulations, protocol says 152
- **FAIL** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s4.json: 127 simulations, protocol says 152
- **FAIL** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s5.json: 127 simulations, protocol says 152
- **FAIL** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s6.json: 127 simulations, protocol says 152
- **FAIL** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s7.json: 127 simulations, protocol says 152
- **FAIL** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s8.json: 127 simulations, protocol says 152
- **FAIL** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.13_L50_26617e__bope_then_pick__b100__s9.json: 127 simulations, protocol says 152
- **FAIL** RE42_target_then_min_bump_lam1.13_L50_26617e__ours_v3_knownS__b100__s1.json: 151 simulations, protocol says 152
- **FAIL** RE42_target_then_min_bump_lam1.13_L50_26617e__ours_v3_knownS__b100__s3.json: 144 simulations, protocol says 152
- **FAIL** RE42_target_then_min_bump_lam1.13_L50_26617e__ours_v3_knownS__b100__s4.json: 145 simulations, protocol says 152
- **FAIL** RE42_target_then_min_bump_lam1.13_L50_26617e__ours_v3_knownS__b100__s5.json: 146 simulations, protocol says 152
- **FAIL** RE42_target_then_min_bump_lam1.13_L50_26617e__ours_v3_knownS__b100__s6.json: 148 simulations, protocol says 152
- **FAIL** RE42_target_then_min_bump_lam1.13_L50_26617e__ours_v3_knownS__b100__s7.json: 149 simulations, protocol says 152
- **FAIL** RE42_target_then_min_bump_lam1.13_L50_26617e__ours_v3_knownS__b100__s9.json: 150 simulations, protocol says 152
- **FAIL** RE42_target_then_min_bump_lam1.13_L50_26617e__ours_v3_sparse__b100__s8.json: 151 simulations, protocol says 152
- **FAIL** RE42_target_then_min_bump_lam1.13_L50_26617e__sim_design_composite_v3__b100__s3.json: 151 simulations, protocol says 152
- **FAIL** RE42_target_then_min_bump_lam1.13_L50_26617e__sim_design_composite_v3__b100__s8.json: 151 simulations, protocol says 152
- **FAIL** RE42_target_then_min_bump_lam1.13_L50_26617e__sim_design_composite_v3_knownS__b100__s0.json: 151 simulations, protocol says 152
- **FAIL** RE42_target_then_min_bump_lam1.13_L50_26617e__sim_design_composite_v3_knownS__b100__s1.json: 151 simulations, protocol says 152
- **FAIL** RE42_target_then_min_bump_lam1.13_L50_26617e__sim_design_composite_v3_knownS__b100__s3.json: 151 simulations, protocol says 152
- **FAIL** RE42_target_then_min_bump_lam1.13_L50_26617e__sim_design_composite_v3_knownS__b100__s4.json: 151 simulations, protocol says 152
- **FAIL** RE42_target_then_min_bump_lam1.13_L50_26617e__sim_design_composite_v3_knownS__b100__s5.json: 150 simulations, protocol says 152
- **FAIL** RE42_target_then_min_bump_lam1.13_L50_26617e__sim_design_composite_v3_sparse__b100__s9.json: 151 simulations, protocol says 152
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s0.json: 67 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s1.json: 67 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s2.json: 67 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s3.json: 67 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s4.json: 67 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s5.json: 67 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s6.json: 67 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s7.json: 67 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s8.json: 67 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s9.json: 67 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__ours_v3__b100__s1.json: 91 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__ours_v3__b100__s2.json: 91 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__ours_v3_knownS__b100__s0.json: 86 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__ours_v3_knownS__b100__s1.json: 88 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__ours_v3_knownS__b100__s2.json: 91 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__ours_v3_knownS__b100__s3.json: 88 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__ours_v3_knownS__b100__s4.json: 89 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__ours_v3_knownS__b100__s5.json: 81 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__ours_v3_knownS__b100__s6.json: 91 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__ours_v3_knownS__b100__s7.json: 84 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__ours_v3_knownS__b100__s8.json: 82 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__ours_v3_knownS__b100__s9.json: 89 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__ours_v3_sparse__b100__s0.json: 90 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__ours_v3_sparse__b100__s1.json: 90 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__ours_v3_sparse__b100__s4.json: 90 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__ours_v3_sparse__b100__s6.json: 80 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__ours_v3_sparse__b100__s7.json: 91 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__ours_v3_sparse__b100__s8.json: 89 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__sim_design_composite_v3__b100__s2.json: 91 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__sim_design_composite_v3__b100__s4.json: 91 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__sim_design_composite_v3__b100__s5.json: 90 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__sim_design_composite_v3_knownS__b100__s0.json: 72 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__sim_design_composite_v3_knownS__b100__s1.json: 84 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__sim_design_composite_v3_knownS__b100__s2.json: 85 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__sim_design_composite_v3_knownS__b100__s3.json: 83 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__sim_design_composite_v3_knownS__b100__s4.json: 83 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__sim_design_composite_v3_knownS__b100__s5.json: 82 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__sim_design_composite_v3_knownS__b100__s6.json: 90 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__sim_design_composite_v3_knownS__b100__s7.json: 82 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__sim_design_composite_v3_knownS__b100__s8.json: 87 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__sim_design_composite_v3_knownS__b100__s9.json: 82 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__sim_design_composite_v3_sparse__b100__s1.json: 85 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__sim_design_composite_v3_sparse__b100__s2.json: 91 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__sim_design_composite_v3_sparse__b100__s3.json: 89 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__sim_design_composite_v3_sparse__b100__s4.json: 89 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.15_L20_cac1b6__sim_design_composite_v3_sparse__b100__s7.json: 90 simulations, protocol says 92
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s0.json: 47 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s1.json: 47 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s2.json: 47 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s3.json: 47 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s4.json: 47 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s5.json: 47 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s6.json: 47 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s7.json: 47 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s8.json: 47 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__bope_then_pick__b100__s9.json: 47 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3__b100__s0.json: 70 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3__b100__s4.json: 70 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3__b100__s6.json: 71 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3__b100__s7.json: 70 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3__b100__s9.json: 71 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_knownS__b100__s0.json: 62 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_knownS__b100__s1.json: 68 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_knownS__b100__s2.json: 70 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_knownS__b100__s3.json: 68 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_knownS__b100__s4.json: 62 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_knownS__b100__s5.json: 63 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_knownS__b100__s6.json: 67 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_knownS__b100__s7.json: 63 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_knownS__b100__s8.json: 70 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_knownS__b100__s9.json: 71 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_sparse__b100__s0.json: 68 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_sparse__b100__s1.json: 69 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_sparse__b100__s2.json: 71 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_sparse__b100__s3.json: 71 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_sparse__b100__s4.json: 70 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_sparse__b100__s5.json: 67 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_sparse__b100__s6.json: 53 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_sparse__b100__s7.json: 71 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_sparse__b100__s8.json: 70 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__ours_v3_sparse__b100__s9.json: 67 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3__b100__s2.json: 70 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3__b100__s4.json: 69 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3__b100__s5.json: 71 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3__b100__s6.json: 71 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3__b100__s7.json: 70 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3__b100__s8.json: 71 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3__b100__s9.json: 69 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_knownS__b100__s0.json: 59 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_knownS__b100__s1.json: 61 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_knownS__b100__s2.json: 67 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_knownS__b100__s3.json: 68 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_knownS__b100__s4.json: 63 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_knownS__b100__s5.json: 65 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_knownS__b100__s6.json: 68 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_knownS__b100__s7.json: 68 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_knownS__b100__s8.json: 66 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_knownS__b100__s9.json: 67 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_sparse__b100__s0.json: 61 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_sparse__b100__s1.json: 71 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_sparse__b100__s2.json: 69 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_sparse__b100__s3.json: 70 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_sparse__b100__s4.json: 67 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_sparse__b100__s5.json: 69 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_sparse__b100__s6.json: 71 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_sparse__b100__s7.json: 65 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_sparse__b100__s8.json: 61 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.17_L10_1bdbfb__sim_design_composite_v3_sparse__b100__s9.json: 71 simulations, protocol says 72
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s0.json: 39 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s1.json: 39 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s2.json: 39 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s3.json: 39 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s4.json: 39 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s5.json: 39 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s6.json: 39 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s7.json: 39 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s8.json: 39 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__bope_then_pick__b100__s9.json: 39 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3__b100__s0.json: 52 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3__b100__s1.json: 58 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3__b100__s2.json: 62 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3__b100__s4.json: 59 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3__b100__s5.json: 61 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3__b100__s6.json: 61 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3__b100__s7.json: 59 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3__b100__s8.json: 60 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3__b100__s9.json: 60 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_knownS__b100__s0.json: 58 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_knownS__b100__s1.json: 62 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_knownS__b100__s2.json: 63 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_knownS__b100__s3.json: 58 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_knownS__b100__s4.json: 56 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_knownS__b100__s5.json: 55 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_knownS__b100__s6.json: 40 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_knownS__b100__s7.json: 48 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_knownS__b100__s8.json: 59 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_knownS__b100__s9.json: 60 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_sparse__b100__s0.json: 59 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_sparse__b100__s1.json: 63 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_sparse__b100__s2.json: 52 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_sparse__b100__s3.json: 58 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_sparse__b100__s4.json: 59 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_sparse__b100__s5.json: 59 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_sparse__b100__s6.json: 54 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_sparse__b100__s7.json: 63 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_sparse__b100__s8.json: 61 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__ours_v3_sparse__b100__s9.json: 62 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3__b100__s0.json: 56 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3__b100__s1.json: 58 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3__b100__s2.json: 47 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3__b100__s3.json: 53 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3__b100__s4.json: 49 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3__b100__s5.json: 59 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3__b100__s6.json: 52 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3__b100__s7.json: 59 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3__b100__s9.json: 55 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_knownS__b100__s0.json: 54 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_knownS__b100__s1.json: 54 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_knownS__b100__s2.json: 58 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_knownS__b100__s3.json: 57 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_knownS__b100__s4.json: 51 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_knownS__b100__s5.json: 56 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_knownS__b100__s6.json: 55 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_knownS__b100__s7.json: 59 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_knownS__b100__s8.json: 46 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_knownS__b100__s9.json: 57 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_sparse__b100__s0.json: 61 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_sparse__b100__s1.json: 51 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_sparse__b100__s2.json: 58 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_sparse__b100__s3.json: 54 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_sparse__b100__s4.json: 62 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_sparse__b100__s5.json: 61 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_sparse__b100__s6.json: 60 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_sparse__b100__s7.json: 61 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_sparse__b100__s8.json: 48 simulations, protocol says 64
- **FAIL** RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3_sparse__b100__s9.json: 57 simulations, protocol says 64
- **FAIL** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s0.json: 127 simulations, protocol says 152
- **FAIL** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s1.json: 127 simulations, protocol says 152
- **FAIL** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s2.json: 127 simulations, protocol says 152
- **FAIL** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s3.json: 127 simulations, protocol says 152
- **FAIL** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s4.json: 127 simulations, protocol says 152
- **FAIL** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s5.json: 127 simulations, protocol says 152
- **FAIL** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s6.json: 127 simulations, protocol says 152
- **FAIL** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s7.json: 127 simulations, protocol says 152
- **FAIL** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s8.json: 127 simulations, protocol says 152
- **FAIL** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam1.79_L50_0d1d21__bope_then_pick__b100__s9.json: 127 simulations, protocol says 152
- **FAIL** RE61_chebyshev_bump_lam1.79_L50_0d1d21__ours_v3_knownS__b100__s4.json: 148 simulations, protocol says 152
- **FAIL** RE61_chebyshev_bump_lam1.79_L50_0d1d21__ours_v3_knownS__b100__s6.json: 151 simulations, protocol says 152
- **FAIL** RE61_chebyshev_bump_lam1.79_L50_0d1d21__ours_v3_sparse__b100__s4.json: 151 simulations, protocol says 152
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s0.json: 47 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s1.json: 47 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s2.json: 47 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s3.json: 47 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s4.json: 47 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s5.json: 47 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s6.json: 47 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s7.json: 47 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s8.json: 47 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__bope_then_pick__b100__s9.json: 47 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__ours_v3__b100__s3.json: 71 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__ours_v3__b100__s4.json: 71 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__ours_v3__b100__s8.json: 70 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__ours_v3_knownS__b100__s1.json: 67 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__ours_v3_knownS__b100__s2.json: 69 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__ours_v3_knownS__b100__s3.json: 71 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__ours_v3_knownS__b100__s4.json: 70 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__ours_v3_knownS__b100__s5.json: 68 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__ours_v3_knownS__b100__s6.json: 67 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__ours_v3_knownS__b100__s7.json: 70 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__ours_v3_knownS__b100__s8.json: 71 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__ours_v3_knownS__b100__s9.json: 71 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__ours_v3_sparse__b100__s0.json: 71 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__ours_v3_sparse__b100__s1.json: 71 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__ours_v3_sparse__b100__s5.json: 70 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3__b100__s0.json: 63 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3__b100__s2.json: 70 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3__b100__s3.json: 64 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3__b100__s5.json: 70 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3__b100__s6.json: 69 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3__b100__s8.json: 70 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3__b100__s9.json: 71 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3_knownS__b100__s0.json: 64 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3_knownS__b100__s1.json: 66 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3_knownS__b100__s2.json: 66 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3_knownS__b100__s3.json: 68 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3_knownS__b100__s4.json: 65 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3_knownS__b100__s5.json: 65 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3_knownS__b100__s6.json: 61 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3_knownS__b100__s8.json: 65 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3_knownS__b100__s9.json: 66 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3_sparse__b100__s1.json: 70 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3_sparse__b100__s2.json: 70 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3_sparse__b100__s3.json: 69 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3_sparse__b100__s4.json: 70 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3_sparse__b100__s6.json: 71 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam1.86_L10_61548a__sim_design_composite_v3_sparse__b100__s9.json: 71 simulations, protocol says 72
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s0.json: 33 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s1.json: 33 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s2.json: 33 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s3.json: 33 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s4.json: 33 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s5.json: 33 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s6.json: 33 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s7.json: 33 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s8.json: 33 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__bope_then_pick__b100__s9.json: 33 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3__b100__s0.json: 56 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3__b100__s2.json: 57 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3__b100__s3.json: 57 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3__b100__s4.json: 54 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3__b100__s5.json: 57 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3__b100__s6.json: 54 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3__b100__s7.json: 54 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3__b100__s8.json: 57 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3__b100__s9.json: 53 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3_knownS__b100__s0.json: 56 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3_knownS__b100__s2.json: 57 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3_knownS__b100__s3.json: 57 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3_knownS__b100__s4.json: 54 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3_knownS__b100__s5.json: 57 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3_knownS__b100__s6.json: 54 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3_knownS__b100__s7.json: 54 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3_knownS__b100__s8.json: 57 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3_knownS__b100__s9.json: 53 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3_sparse__b100__s0.json: 54 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3_sparse__b100__s1.json: 57 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3_sparse__b100__s2.json: 53 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3_sparse__b100__s3.json: 53 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3_sparse__b100__s4.json: 55 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3_sparse__b100__s5.json: 53 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3_sparse__b100__s6.json: 57 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3_sparse__b100__s7.json: 55 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__ours_v3_sparse__b100__s9.json: 54 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3__b100__s0.json: 53 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3__b100__s1.json: 53 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3__b100__s2.json: 48 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3__b100__s3.json: 47 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3__b100__s4.json: 54 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3__b100__s5.json: 52 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3__b100__s6.json: 53 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3__b100__s7.json: 49 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3__b100__s8.json: 56 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3__b100__s9.json: 48 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_knownS__b100__s0.json: 53 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_knownS__b100__s1.json: 53 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_knownS__b100__s2.json: 48 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_knownS__b100__s3.json: 47 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_knownS__b100__s4.json: 54 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_knownS__b100__s5.json: 52 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_knownS__b100__s6.json: 53 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_knownS__b100__s7.json: 49 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_knownS__b100__s8.json: 56 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_knownS__b100__s9.json: 48 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_sparse__b100__s0.json: 53 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_sparse__b100__s1.json: 52 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_sparse__b100__s2.json: 43 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_sparse__b100__s3.json: 46 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_sparse__b100__s4.json: 38 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_sparse__b100__s5.json: 42 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_sparse__b100__s6.json: 44 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_sparse__b100__s7.json: 45 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_sparse__b100__s8.json: 46 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam2.76_dnat_85c11a__sim_design_composite_v3_sparse__b100__s9.json: 45 simulations, protocol says 58
- **FAIL** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s0.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s0.json: 67 simulations, protocol says 92
- **FAIL** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s1.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s1.json: 67 simulations, protocol says 92
- **FAIL** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s2.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s2.json: 67 simulations, protocol says 92
- **FAIL** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s3.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s3.json: 67 simulations, protocol says 92
- **FAIL** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s4.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s4.json: 67 simulations, protocol says 92
- **FAIL** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s5.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s5.json: 67 simulations, protocol says 92
- **FAIL** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s6.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s6.json: 67 simulations, protocol says 92
- **FAIL** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s7.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s7.json: 67 simulations, protocol says 92
- **FAIL** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s8.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s8.json: 67 simulations, protocol says 92
- **FAIL** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s9.json: bope_then_pick used query type(s) ['D'] it must not have (allowed ['O', 'S'])
- **FAIL** RE61_chebyshev_bump_lam4.09_L20_176a1c__bope_then_pick__b100__s9.json: 67 simulations, protocol says 92
- **FAIL** RE61_chebyshev_bump_lam4.09_L20_176a1c__ours_v3_knownS__b100__s1.json: 91 simulations, protocol says 92
- **FAIL** RE61_chebyshev_bump_lam4.09_L20_176a1c__ours_v3_knownS__b100__s4.json: 91 simulations, protocol says 92
- **FAIL** RE61_chebyshev_bump_lam4.09_L20_176a1c__ours_v3_knownS__b100__s7.json: 86 simulations, protocol says 92
- **FAIL** RE61_chebyshev_bump_lam4.09_L20_176a1c__sim_design_composite_v3__b100__s3.json: 91 simulations, protocol says 92
- **FAIL** RE61_chebyshev_bump_lam4.09_L20_176a1c__sim_design_composite_v3__b100__s6.json: 91 simulations, protocol says 92
- **FAIL** RE61_chebyshev_bump_lam4.09_L20_176a1c__sim_design_composite_v3__b100__s7.json: 91 simulations, protocol says 92
- **FAIL** RE61_chebyshev_bump_lam4.09_L20_176a1c__sim_design_composite_v3_knownS__b100__s3.json: 90 simulations, protocol says 92
- **FAIL** RE61_chebyshev_bump_lam4.09_L20_176a1c__sim_design_composite_v3_knownS__b100__s4.json: 91 simulations, protocol says 92
- **FAIL** RE61_chebyshev_bump_lam4.09_L20_176a1c__sim_design_composite_v3_knownS__b100__s6.json: 87 simulations, protocol says 92
- **FAIL** RE61_chebyshev_bump_lam4.09_L20_176a1c__sim_design_composite_v3_knownS__b100__s7.json: 91 simulations, protocol says 92
- **FAIL** RE61_chebyshev_bump_lam4.09_L20_176a1c__sim_design_composite_v3_knownS__b100__s9.json: 83 simulations, protocol says 92
- **FAIL** per-run information access, counts and budgets: 1401 violation(s) in 2990 runs {'types': 230, 'sims': 1171}
- **CANNOT** CANNOT AUDIT: unknown method.act3=['"staged"'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **CANNOT** CANNOT AUDIT: unknown method.chal_raw=['256'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **CANNOT** CANNOT AUDIT: unknown method.cont=['true'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **CANNOT** CANNOT AUDIT: unknown method.ka_known_S=['false', 'true'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **CANNOT** CANNOT AUDIT: unknown method.ka_saas=['false', 'true'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **CANNOT** CANNOT AUDIT: unknown method.max_frac_O=['0.5'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **CANNOT** CANNOT AUDIT: unknown method.n_O_fixed=['null'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **CANNOT** CANNOT AUDIT: unknown method.n_chal=['16'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **CANNOT** CANNOT AUDIT: unknown method.opt_maxiter=['100'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **CANNOT** CANNOT AUDIT: unknown method.opt_restarts=['8'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **CANNOT** CANNOT AUDIT: unknown method.sim3=['"paced"'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **CANNOT** CANNOT AUDIT: unknown method.tau_O=['1.0'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **WARN** RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '92.0', 'bope_then_pick': '67.0', 'ours_v2_beta1': '46.8', 'ours_v3': '91.8', 'ours_v3_knownS': '88.5', 'ours_v3_sparse': '90.2', 'sim_design_composite_v3': '91.8', 'sim_design_composite_v3_knownS': '86.5', 'sim_design_composite_v3_sparse': '91.6'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '72.0', 'bope_then_pick': '47.0', 'ours_v2_beta1': '30.7', 'ours_v3': '70.7', 'ours_v3_knownS': '65.9', 'ours_v3_sparse': '66.5', 'sim_design_composite_v3': '70.5', 'sim_design_composite_v3_knownS': '67.4', 'sim_design_composite_v3_sparse': '67.9'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '60.0', 'bope_then_pick': '35.0', 'ours_v2_beta1': '21.3', 'ours_v3': '53.6', 'ours_v3_knownS': '54.0', 'ours_v3_sparse': '55.4', 'sim_design_composite_v3': '50.9', 'sim_design_composite_v3_knownS': '48.6', 'sim_design_composite_v3_sparse': '49.5'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '152.0', 'bope_then_pick': '127.0', 'ours_v2_beta1': '103.8', 'ours_v3': '150.9', 'ours_v3_knownS': '149.0', 'ours_v3_sparse': '151.3', 'sim_design_composite_v3': '151.0', 'sim_design_composite_v3_knownS': '150.2', 'sim_design_composite_v3_sparse': '151.6'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '92.0', 'bope_then_pick': '67.0', 'ours_v2_beta1': '45.4', 'ours_v3': '91.8', 'ours_v3_knownS': '83.6', 'ours_v3_sparse': '90.5', 'sim_design_composite_v3': '91.1', 'sim_design_composite_v3_knownS': '84.8', 'sim_design_composite_v3_sparse': '87.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '72.0', 'bope_then_pick': '47.0', 'ours_v2_beta1': '30.5', 'ours_v3': '69.9', 'ours_v3_knownS': '64.4', 'ours_v3_sparse': '66.7', 'sim_design_composite_v3': '68.9', 'sim_design_composite_v3_knownS': '62.2', 'sim_design_composite_v3_sparse': '65.2'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '66.0', 'bope_then_pick': '41.0', 'ours_v2_beta1': '29.8', 'ours_v3': '61.9', 'ours_v3_knownS': '57.9', 'ours_v3_sparse': '56.0', 'sim_design_composite_v3': '58.3', 'sim_design_composite_v3_knownS': '57.5', 'sim_design_composite_v3_sparse': '55.3'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '152.0', 'bope_then_pick': '127.0', 'ours_v2_beta1': '102.5', 'ours_v3': '152.0', 'ours_v3_knownS': '151.5', 'ours_v3_sparse': '151.9', 'sim_design_composite_v3': '152.0', 'sim_design_composite_v3_knownS': '152.0', 'sim_design_composite_v3_sparse': '152.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '72.0', 'bope_then_pick': '47.0', 'ours_v2_beta1': '26.5', 'ours_v3': '71.6', 'ours_v3_knownS': '69.6', 'ours_v3_sparse': '71.6', 'sim_design_composite_v3': '69.3', 'sim_design_composite_v3_knownS': '65.8', 'sim_design_composite_v3_sparse': '70.9'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '152.0', 'bope_then_pick': '127.0', 'ours_v2_beta1': '103.0', 'ours_v3': '152.0', 'ours_v3_knownS': '146.3', 'ours_v3_sparse': '149.7', 'sim_design_composite_v3': '152.0', 'sim_design_composite_v3_knownS': '148.5', 'sim_design_composite_v3_sparse': '151.7'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '58.0', 'bope_then_pick': '33.0', 'ours_v2_beta1': '24.5', 'ours_v3': '55.7', 'ours_v3_knownS': '55.7', 'ours_v3_sparse': '54.9', 'sim_design_composite_v3': '51.3', 'sim_design_composite_v3_knownS': '51.3', 'sim_design_composite_v3_sparse': '45.4'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '92.0', 'bope_then_pick': '67.0', 'ours_v2_beta1': '44.4', 'ours_v3': '92.0', 'ours_v3_knownS': '84.0', 'ours_v3_sparse': '89.0', 'sim_design_composite_v3': '91.9', 'sim_design_composite_v3_knownS': '83.0', 'sim_design_composite_v3_sparse': '89.5'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '72.0', 'bope_then_pick': '47.0', 'ours_v2_beta1': '32.8', 'ours_v3': '69.8', 'ours_v3_knownS': '62.9', 'ours_v3_sparse': '65.7', 'sim_design_composite_v3': '68.5', 'sim_design_composite_v3_knownS': '64.9', 'sim_design_composite_v3_sparse': '66.4'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '62.0', 'bope_then_pick': '37.0', 'ours_v2_beta1': '36.2', 'ours_v3': '56.8', 'ours_v3_knownS': '55.5', 'ours_v3_sparse': '55.4', 'sim_design_composite_v3': '50.5', 'sim_design_composite_v3_knownS': '53.1', 'sim_design_composite_v3_sparse': '52.5'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '92.0', 'bope_then_pick': '67.0', 'ours_v2_beta1': '43.3', 'ours_v3': '92.0', 'ours_v3_knownS': '91.2', 'ours_v3_sparse': '92.0', 'sim_design_composite_v3': '91.7', 'sim_design_composite_v3_knownS': '90.2', 'sim_design_composite_v3_sparse': '92.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '152.0', 'bope_then_pick': '127.0', 'ours_v2_beta1': '102.2', 'ours_v3': '152.0', 'ours_v3_knownS': '151.8', 'ours_v3_sparse': '151.2', 'sim_design_composite_v3': '151.9', 'sim_design_composite_v3_knownS': '151.1', 'sim_design_composite_v3_sparse': '151.6'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '92.0', 'bope_then_pick': '67.0', 'ours_v2_beta1': '43.4', 'ours_v3': '92.0', 'ours_v3_knownS': '86.8', 'ours_v3_sparse': '91.3', 'sim_design_composite_v3': '91.7', 'sim_design_composite_v3_knownS': '86.7', 'sim_design_composite_v3_sparse': '90.6'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '72.0', 'bope_then_pick': '47.0', 'ours_v2_beta1': '30.8', 'ours_v3': '70.2', 'ours_v3_knownS': '66.7', 'ours_v3_sparse': '70.5', 'sim_design_composite_v3': '67.5', 'sim_design_composite_v3_knownS': '66.9', 'sim_design_composite_v3_sparse': '68.3'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '66.0', 'bope_then_pick': '41.0', 'ours_v2_beta1': '25.8', 'ours_v3': '62.9', 'ours_v3_knownS': '58.8', 'ours_v3_sparse': '59.0', 'sim_design_composite_v3': '57.7', 'sim_design_composite_v3_knownS': '58.0', 'sim_design_composite_v3_sparse': '58.2'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '152.0', 'bope_then_pick': '127.0', 'ours_v2_beta1': '103.2', 'ours_v3': '152.0', 'ours_v3_knownS': '148.9', 'ours_v3_sparse': '151.9', 'sim_design_composite_v3': '151.8', 'sim_design_composite_v3_knownS': '151.4', 'sim_design_composite_v3_sparse': '151.9'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '92.0', 'bope_then_pick': '67.0', 'ours_v2_beta1': '43.8', 'ours_v3': '91.8', 'ours_v3_knownS': '86.9', 'ours_v3_sparse': '89.8', 'sim_design_composite_v3': '91.6', 'sim_design_composite_v3_knownS': '83.0', 'sim_design_composite_v3_sparse': '90.4'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '72.0', 'bope_then_pick': '47.0', 'ours_v2_beta1': '31.1', 'ours_v3': '71.2', 'ours_v3_knownS': '66.4', 'ours_v3_sparse': '67.7', 'sim_design_composite_v3': '70.7', 'sim_design_composite_v3_knownS': '65.2', 'sim_design_composite_v3_sparse': '67.5'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'bope': '64.0', 'bope_then_pick': '39.0', 'ours_v2_beta1': '35.8', 'ours_v3': '59.6', 'ours_v3_knownS': '55.9', 'ours_v3_sparse': '59.0', 'sim_design_composite_v3': '55.2', 'sim_design_composite_v3_knownS': '54.7', 'sim_design_composite_v3_sparse': '57.3'}); a regret comparison at equal human budget is not at equal simulation budget
- **NA** λ-invariance of methods without design comparisons: no such method was run independently at two values of λ in this directory
- **PASS** initial designs identical across methods (and λ) for the same problem/dimension/seed: 230/230 (problem, seed) cells consistent

**Query counts per task and method (mean [min–max] over seeds)**

| task | method | runs | N_S | N_O | N_D |
| --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | bope | 10 | 92.0 [92–92] | 100.0 [100–100] | 0.0 [0–0] |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | bope_then_pick | 10 | 67.0 [67–67] | 50.0 [50–50] | 50.0 [50–50] |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 46.8 [43–51] | 9.0 [4–14] | 91.0 [86–96] |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | ours_v3 | 10 | 91.8 [90–92] | 8.9 [7–11] | 91.1 [89–93] |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | ours_v3_knownS | 10 | 88.5 [82–92] | 9.0 [8–11] | 91.0 [89–92] |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | ours_v3_sparse | 10 | 90.2 [86–92] | 10.9 [9–13] | 89.1 [87–91] |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | pbo_v3 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | pbo_v3_sparse | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | sim_design_composite_v3 | 10 | 91.8 [91–92] | 0.0 [0–0] | 100.0 [100–100] |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 86.5 [81–92] | 0.0 [0–0] | 100.0 [100–100] |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 91.6 [90–92] | 0.0 [0–0] | 100.0 [100–100] |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | bope | 10 | 72.0 [72–72] | 100.0 [100–100] | 0.0 [0–0] |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | bope_then_pick | 10 | 47.0 [47–47] | 50.0 [50–50] | 50.0 [50–50] |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 30.7 [27–35] | 5.3 [2–8] | 94.7 [92–98] |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | ours_v3 | 10 | 70.7 [67–72] | 9.6 [9–11] | 90.4 [89–91] |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | ours_v3_knownS | 10 | 65.9 [60–70] | 9.7 [9–11] | 90.3 [89–91] |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | ours_v3_sparse | 10 | 66.5 [49–72] | 11.0 [9–15] | 89.0 [85–91] |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | pbo_v3 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | pbo_v3_sparse | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | sim_design_composite_v3 | 10 | 70.5 [66–72] | 0.0 [0–0] | 100.0 [100–100] |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 67.4 [64–71] | 0.0 [0–0] | 100.0 [100–100] |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 67.9 [62–72] | 0.0 [0–0] | 100.0 [100–100] |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | bope | 10 | 60.0 [60–60] | 100.0 [100–100] | 0.0 [0–0] |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | bope_then_pick | 10 | 35.0 [35–35] | 50.0 [50–50] | 50.0 [50–50] |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v2_beta1 | 10 | 21.3 [15–26] | 1.8 [0–5] | 98.2 [95–100] |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v3 | 10 | 53.6 [47–58] | 11.1 [10–13] | 88.9 [87–90] |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v3_knownS | 10 | 54.0 [49–57] | 12.4 [9–19] | 87.6 [81–91] |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v3_sparse | 10 | 55.4 [51–58] | 13.7 [11–19] | 86.3 [81–89] |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_v3 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_v3_sparse | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | sim_design_composite_v3 | 10 | 50.9 [47–55] | 0.0 [0–0] | 100.0 [100–100] |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 48.6 [43–53] | 0.0 [0–0] | 100.0 [100–100] |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 49.5 [39–56] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | bope | 10 | 152.0 [152–152] | 100.0 [100–100] | 0.0 [0–0] |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | bope_then_pick | 10 | 127.0 [127–127] | 50.0 [50–50] | 50.0 [50–50] |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | ours_v2_beta1 | 10 | 103.8 [103–106] | 18.7 [13–31] | 81.3 [69–87] |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | ours_v3 | 10 | 150.9 [147–152] | 9.3 [8–11] | 90.7 [89–92] |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | ours_v3_knownS | 10 | 149.0 [145–152] | 9.4 [8–11] | 90.6 [89–92] |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | ours_v3_sparse | 10 | 151.3 [149–152] | 10.9 [9–15] | 89.1 [85–91] |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | pbo_v3 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | pbo_v3_sparse | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | sim_design_composite_v3 | 10 | 151.0 [146–152] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 150.2 [146–152] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 151.6 [151–152] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | bope | 10 | 92.0 [92–92] | 100.0 [100–100] | 0.0 [0–0] |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | bope_then_pick | 10 | 67.0 [67–67] | 50.0 [50–50] | 50.0 [50–50] |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 45.4 [43–49] | 11.6 [5–20] | 88.4 [80–95] |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | ours_v3 | 10 | 91.8 [91–92] | 10.5 [9–12] | 89.5 [88–91] |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | ours_v3_knownS | 10 | 83.6 [80–88] | 11.2 [9–14] | 88.8 [86–91] |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | ours_v3_sparse | 10 | 90.5 [88–92] | 11.3 [9–14] | 88.7 [86–91] |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | pbo_v3 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | pbo_v3_sparse | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | sim_design_composite_v3 | 10 | 91.1 [88–92] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 84.8 [76–91] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 87.0 [78–92] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | bope | 10 | 72.0 [72–72] | 100.0 [100–100] | 0.0 [0–0] |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | bope_then_pick | 10 | 47.0 [47–47] | 50.0 [50–50] | 50.0 [50–50] |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 30.5 [28–37] | 6.8 [5–10] | 93.2 [90–95] |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | ours_v3 | 10 | 69.9 [67–72] | 11.0 [10–13] | 89.0 [87–90] |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | ours_v3_knownS | 10 | 64.4 [59–68] | 11.2 [10–14] | 88.8 [86–90] |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | ours_v3_sparse | 10 | 66.7 [55–72] | 12.0 [10–15] | 88.0 [85–90] |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | pbo_v3 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | pbo_v3_sparse | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | sim_design_composite_v3 | 10 | 68.9 [66–71] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 62.2 [48–69] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 65.2 [59–71] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | bope | 10 | 66.0 [66–66] | 100.0 [100–100] | 0.0 [0–0] |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | bope_then_pick | 10 | 41.0 [41–41] | 50.0 [50–50] | 50.0 [50–50] |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v2_beta1 | 10 | 29.8 [19–53] | 3.8 [1–7] | 96.2 [93–99] |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v3 | 10 | 61.9 [59–66] | 11.2 [11–12] | 88.8 [88–89] |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v3_knownS | 10 | 57.9 [49–63] | 11.3 [11–12] | 88.7 [88–89] |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v3_sparse | 10 | 56.0 [44–65] | 12.1 [11–21] | 87.9 [79–89] |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_v3 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_v3_sparse | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | sim_design_composite_v3 | 10 | 58.3 [49–62] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 57.5 [49–63] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 55.3 [47–63] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | bope | 10 | 152.0 [152–152] | 100.0 [100–100] | 0.0 [0–0] |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | bope_then_pick | 10 | 127.0 [127–127] | 50.0 [50–50] | 50.0 [50–50] |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | ours_v2_beta1 | 10 | 102.5 [102–103] | 11.7 [2–26] | 88.3 [74–98] |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | ours_v3 | 10 | 152.0 [152–152] | 16.8 [10–23] | 83.2 [77–90] |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | ours_v3_knownS | 10 | 151.5 [148–152] | 24.0 [16–37] | 76.0 [63–84] |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | ours_v3_sparse | 10 | 151.9 [151–152] | 20.3 [15–30] | 79.7 [70–85] |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | pbo_v3 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | pbo_v3_sparse | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | sim_design_composite_v3 | 10 | 152.0 [152–152] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 152.0 [152–152] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 152.0 [152–152] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | bope | 10 | 72.0 [72–72] | 100.0 [100–100] | 0.0 [0–0] |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | bope_then_pick | 10 | 47.0 [47–47] | 50.0 [50–50] | 50.0 [50–50] |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 26.5 [23–33] | 4.6 [2–9] | 95.4 [91–98] |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | ours_v3 | 10 | 71.6 [70–72] | 23.1 [18–36] | 76.9 [64–82] |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | ours_v3_knownS | 10 | 69.6 [67–72] | 24.6 [18–36] | 75.4 [64–82] |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | ours_v3_sparse | 10 | 71.6 [70–72] | 25.3 [18–36] | 74.7 [64–82] |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | pbo_v3 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | pbo_v3_sparse | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | sim_design_composite_v3 | 10 | 69.3 [63–72] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 65.8 [61–72] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 70.9 [69–72] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | bope | 10 | 152.0 [152–152] | 100.0 [100–100] | 0.0 [0–0] |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | bope_then_pick | 10 | 127.0 [127–127] | 50.0 [50–50] | 50.0 [50–50] |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | ours_v2_beta1 | 10 | 103.0 [102–104] | 11.3 [2–25] | 88.7 [75–98] |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | ours_v3 | 10 | 152.0 [152–152] | 9.3 [6–13] | 90.7 [87–94] |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | ours_v3_knownS | 10 | 146.3 [137–151] | 10.7 [7–14] | 89.3 [86–93] |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | ours_v3_sparse | 10 | 149.7 [141–152] | 11.6 [10–14] | 88.4 [86–90] |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | pbo_v3 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | pbo_v3_sparse | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | sim_design_composite_v3 | 10 | 152.0 [152–152] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 148.5 [144–151] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 151.7 [150–152] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | bope | 10 | 58.0 [58–58] | 100.0 [100–100] | 0.0 [0–0] |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | bope_then_pick | 10 | 33.0 [33–33] | 50.0 [50–50] | 50.0 [50–50] |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1 | 10 | 24.5 [11–51] | 2.3 [0–6] | 97.7 [94–100] |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v3 | 10 | 55.7 [53–58] | 27.6 [22–38] | 72.4 [62–78] |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v3_knownS | 10 | 55.7 [53–58] | 27.6 [22–38] | 72.4 [62–78] |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v3_sparse | 10 | 54.9 [53–58] | 31.2 [23–50] | 68.8 [50–77] |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v3 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v3_sparse | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v3 | 10 | 51.3 [47–56] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 51.3 [47–56] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 45.4 [38–53] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | bope | 10 | 92.0 [92–92] | 100.0 [100–100] | 0.0 [0–0] |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | bope_then_pick | 10 | 67.0 [67–67] | 50.0 [50–50] | 50.0 [50–50] |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 44.4 [43–47] | 10.0 [5–22] | 90.0 [78–95] |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | ours_v3 | 10 | 92.0 [92–92] | 10.4 [9–12] | 89.6 [88–91] |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | ours_v3_knownS | 10 | 84.0 [79–88] | 11.1 [8–15] | 88.9 [85–92] |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | ours_v3_sparse | 10 | 89.0 [86–92] | 12.9 [9–17] | 87.1 [83–91] |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | pbo_v3 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | pbo_v3_sparse | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | sim_design_composite_v3 | 10 | 91.9 [91–92] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 83.0 [77–86] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 89.5 [85–92] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | bope | 10 | 72.0 [72–72] | 100.0 [100–100] | 0.0 [0–0] |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | bope_then_pick | 10 | 47.0 [47–47] | 50.0 [50–50] | 50.0 [50–50] |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 32.8 [26–40] | 7.6 [3–17] | 92.4 [83–97] |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | ours_v3 | 10 | 69.8 [66–72] | 12.4 [7–15] | 87.6 [85–93] |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | ours_v3_knownS | 10 | 62.9 [58–67] | 12.3 [10–16] | 87.7 [84–90] |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | ours_v3_sparse | 10 | 65.7 [56–70] | 13.7 [11–20] | 86.3 [80–89] |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | pbo_v3 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | pbo_v3_sparse | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | sim_design_composite_v3 | 10 | 68.5 [67–70] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 64.9 [60–70] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 66.4 [62–70] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | bope | 10 | 62.0 [62–62] | 100.0 [100–100] | 0.0 [0–0] |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | bope_then_pick | 10 | 37.0 [37–37] | 50.0 [50–50] | 50.0 [50–50] |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1 | 10 | 36.2 [23–62] | 2.6 [0–7] | 97.4 [93–100] |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v3 | 10 | 56.8 [54–61] | 14.0 [11–19] | 86.0 [81–89] |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v3_knownS | 10 | 55.5 [52–59] | 14.6 [13–18] | 85.4 [82–87] |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v3_sparse | 10 | 55.4 [50–62] | 15.8 [12–21] | 84.2 [79–88] |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v3 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v3_sparse | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v3 | 10 | 50.5 [37–58] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 53.1 [43–57] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 52.5 [47–57] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | bope | 10 | 92.0 [92–92] | 100.0 [100–100] | 0.0 [0–0] |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | bope_then_pick | 10 | 67.0 [67–67] | 50.0 [50–50] | 50.0 [50–50] |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 43.3 [42–47] | 9.1 [4–12] | 90.9 [88–96] |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | ours_v3 | 10 | 92.0 [92–92] | 22.4 [19–31] | 77.6 [69–81] |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | ours_v3_knownS | 10 | 91.2 [86–92] | 26.8 [18–48] | 73.2 [52–82] |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | ours_v3_sparse | 10 | 92.0 [92–92] | 22.7 [18–28] | 77.3 [72–82] |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | pbo_v3 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | pbo_v3_sparse | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | sim_design_composite_v3 | 10 | 91.7 [91–92] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 90.2 [83–92] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 92.0 [92–92] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | bope | 10 | 152.0 [152–152] | 100.0 [100–100] | 0.0 [0–0] |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | bope_then_pick | 10 | 127.0 [127–127] | 50.0 [50–50] | 50.0 [50–50] |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | ours_v2_beta1 | 10 | 102.2 [102–104] | 8.3 [4–11] | 91.7 [89–96] |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | ours_v3 | 10 | 152.0 [152–152] | 14.8 [12–20] | 85.2 [80–88] |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | ours_v3_knownS | 10 | 151.8 [150–152] | 16.6 [14–21] | 83.4 [79–86] |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | ours_v3_sparse | 10 | 151.2 [149–152] | 17.8 [13–25] | 82.2 [75–87] |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | pbo_v3 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | pbo_v3_sparse | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | sim_design_composite_v3 | 10 | 151.9 [151–152] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 151.1 [149–152] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 151.6 [149–152] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | bope | 10 | 92.0 [92–92] | 100.0 [100–100] | 0.0 [0–0] |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | bope_then_pick | 10 | 67.0 [67–67] | 50.0 [50–50] | 50.0 [50–50] |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 43.4 [42–45] | 7.0 [4–12] | 93.0 [88–96] |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v3 | 10 | 92.0 [92–92] | 17.1 [14–23] | 82.9 [77–86] |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v3_knownS | 10 | 86.8 [81–89] | 17.3 [14–24] | 82.7 [76–86] |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v3_sparse | 10 | 91.3 [89–92] | 19.5 [16–24] | 80.5 [76–84] |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | pbo_v3 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | pbo_v3_sparse | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v3 | 10 | 91.7 [91–92] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 86.7 [80–90] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 90.6 [87–92] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | bope | 10 | 72.0 [72–72] | 100.0 [100–100] | 0.0 [0–0] |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | bope_then_pick | 10 | 47.0 [47–47] | 50.0 [50–50] | 50.0 [50–50] |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 30.8 [23–49] | 3.1 [1–7] | 96.9 [93–99] |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v3 | 10 | 70.2 [68–72] | 18.5 [15–22] | 81.5 [78–85] |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v3_knownS | 10 | 66.7 [64–69] | 18.4 [16–23] | 81.6 [77–84] |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v3_sparse | 10 | 70.5 [68–72] | 19.4 [16–22] | 80.6 [78–84] |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | pbo_v3 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | pbo_v3_sparse | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v3 | 10 | 67.5 [60–72] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 66.9 [65–69] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 68.3 [64–72] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | bope | 10 | 66.0 [66–66] | 100.0 [100–100] | 0.0 [0–0] |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | bope_then_pick | 10 | 41.0 [41–41] | 50.0 [50–50] | 50.0 [50–50] |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | 10 | 25.8 [21–35] | 3.9 [0–14] | 96.1 [86–100] |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v3 | 10 | 62.9 [60–65] | 18.3 [14–26] | 81.7 [74–86] |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v3_knownS | 10 | 58.8 [54–64] | 18.4 [16–22] | 81.6 [78–84] |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v3_sparse | 10 | 59.0 [52–65] | 19.9 [15–34] | 80.1 [66–85] |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v3 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v3_sparse | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v3 | 10 | 57.7 [49–64] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 58.0 [52–63] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 58.2 [51–63] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | bope | 10 | 152.0 [152–152] | 100.0 [100–100] | 0.0 [0–0] |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | bope_then_pick | 10 | 127.0 [127–127] | 50.0 [50–50] | 50.0 [50–50] |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | ours_v2_beta1 | 10 | 103.2 [102–110] | 19.7 [10–26] | 80.3 [74–90] |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | ours_v3 | 10 | 152.0 [152–152] | 10.4 [8–14] | 89.6 [86–92] |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | ours_v3_knownS | 10 | 148.9 [144–152] | 14.6 [9–23] | 85.4 [77–91] |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | ours_v3_sparse | 10 | 151.9 [151–152] | 13.4 [10–19] | 86.6 [81–90] |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | pbo_v3 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | pbo_v3_sparse | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | sim_design_composite_v3 | 10 | 151.8 [151–152] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 151.4 [150–152] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 151.9 [151–152] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | bope | 10 | 92.0 [92–92] | 100.0 [100–100] | 0.0 [0–0] |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | bope_then_pick | 10 | 67.0 [67–67] | 50.0 [50–50] | 50.0 [50–50] |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 43.8 [42–45] | 10.7 [6–21] | 89.3 [79–94] |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | ours_v3 | 10 | 91.8 [91–92] | 13.0 [9–18] | 87.0 [82–91] |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | ours_v3_knownS | 10 | 86.9 [81–91] | 15.6 [11–20] | 84.4 [80–89] |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | ours_v3_sparse | 10 | 89.8 [80–92] | 15.3 [12–19] | 84.7 [81–88] |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | pbo_v3 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | pbo_v3_sparse | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | sim_design_composite_v3 | 10 | 91.6 [90–92] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 83.0 [72–90] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 90.4 [85–92] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | bope | 10 | 72.0 [72–72] | 100.0 [100–100] | 0.0 [0–0] |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | bope_then_pick | 10 | 47.0 [47–47] | 50.0 [50–50] | 50.0 [50–50] |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 31.1 [24–39] | 7.1 [4–10] | 92.9 [90–96] |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | ours_v3 | 10 | 71.2 [70–72] | 13.6 [10–20] | 86.4 [80–90] |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | ours_v3_knownS | 10 | 66.4 [62–71] | 13.8 [10–18] | 86.2 [82–90] |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | ours_v3_sparse | 10 | 67.7 [53–71] | 16.2 [10–20] | 83.8 [80–90] |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | pbo_v3 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | pbo_v3_sparse | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | sim_design_composite_v3 | 10 | 70.7 [69–72] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 65.2 [59–68] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 67.5 [61–71] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | bope | 10 | 64.0 [64–64] | 100.0 [100–100] | 0.0 [0–0] |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | bope_then_pick | 10 | 39.0 [39–39] | 50.0 [50–50] | 50.0 [50–50] |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1 | 10 | 35.8 [25–64] | 4.0 [1–8] | 96.0 [92–99] |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v3 | 10 | 59.6 [52–64] | 14.6 [11–19] | 85.4 [81–89] |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v3_knownS | 10 | 55.9 [40–63] | 14.9 [12–23] | 85.1 [77–88] |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v3_sparse | 10 | 59.0 [52–63] | 17.2 [12–23] | 82.8 [77–88] |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v3 | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v3_sparse | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v3 | 10 | 55.2 [47–64] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 54.7 [46–59] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 57.3 [48–62] | 0.0 [0–0] | 100.0 [100–100] |

## D. Completeness, balance, mixtures — WARN

- **WARN** mixed engines in one directory: {'pilot': ['bope'], 'bope_then_pick': ['bope_then_pick'], 'v2': ['ours_v2_beta1', 'pbo_v2_beta1'], 'v3': ['ours_v3', 'ours_v3_knownS', 'ours_v3_sparse', 'pbo_v3', 'pbo_v3_knownS', 'pbo_v3_sparse', 'sim_design_composite_v3', 'sim_design_composite_v3_knownS', 'sim_design_composite_v3_sparse']}
- **NA** no task list given (--tasks): cells or whole methods/problems that never produced a log cannot be detected, only imbalance among what is present
- PASS × 27 (e.g. 2990/2990 logs have the full checkpoint sequence)

**Seeds present per task and method**

| task | method | n | seeds | missing vs union |
| --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – |

## E. Model health — FAIL

- **FAIL** RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100: ours_v3 and ours_v3_knownS have identical comparison sequences in 10/10 seeds and identical recommendations at every checkpoint in 10/10 — the two settings do not differ in effect
- **FAIL** RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100: sim_design_composite_v3 and sim_design_composite_v3_knownS have identical comparison sequences in 10/10 seeds and identical recommendations at every checkpoint in 10/10 — the two settings do not differ in effect
- **WARN** RE34_chebyshev_bump_lam2.72_L50_9e563e__ours_v3_sparse__b100__s4.json: 2 non-finite number(s), e.g. .checkpoints[3].diag.corr_a
- **WARN** non-finite values: 1 log(s) affected
- **WARN** ours_v3_sparse: 35.8 non-converged fits per run (0.36 per comparison)
- **WARN** pbo_v3_sparse: 21.3 non-converged fits per run (0.21 per comparison)
- **WARN** sim_design_composite_v3_sparse: 44.7 non-converged fits per run (0.45 per comparison)
- **WARN** RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100: ours_v2_beta1 has not learned the unmeasured part: corr(â, a) = 0.22 at the final checkpoint
- **WARN** RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100: ours_v3_sparse has not learned the unmeasured part: corr(â, a) = 0.17 at the final checkpoint
- **WARN** RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100: ours_v3_sparse has not learned the unmeasured part: corr(â, a) = 0.23 at the final checkpoint
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100: ours_v3_sparse has not learned the unmeasured part: corr(â, a) = 0.29 at the final checkpoint
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100: ours_v3_sparse has not learned the unmeasured part: corr(â, a) = 0.24 at the final checkpoint
- **WARN** RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100: amplitude shrinkage at the final checkpoint for 4 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.49; ours_v2_beta1: slope_a = 0.49; pbo_v2_beta1: slope_U = 0.45; sim_design_composite_v3: slope_gh = 0.42
- **WARN** RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100: amplitude shrinkage at the final checkpoint for 3 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.49; ours_v2_beta1: slope_gh = 0.47, slope_a = 0.39; sim_design_composite_v3: slope_gh = 0.43
- **WARN** RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 7 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.35; ours_v2_beta1: slope_gh = 0.41, slope_a = 0.41; ours_v3_sparse: slope_gh = 0.49; pbo_v3_sparse: slope_U = 0.47; sim_design_composite_v3: slope_gh = 0.44, slope_a = 0.43; sim_design_composite_v3_knownS: slope_gh = 0.36, slope_a = 0.45; sim_design_composite_v3_sparse: slope_gh = 0.38, slope_a = 0.39
- **WARN** RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100: amplitude shrinkage at the final checkpoint for 7 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.13, slope_a = 0.04; ours_v3: slope_U = 0.16, slope_gh = 0.50, slope_a = 0.10; ours_v3_sparse: slope_U = 0.20, slope_a = 0.14; pbo_v2_beta1: slope_U = 0.32; pbo_v3: slope_U = 0.15; pbo_v3_sparse: slope_U = 0.30; sim_design_composite_v3: slope_U = 0.12, slope_gh = 0.36, slope_a = 0.07
- **WARN** RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100: amplitude shrinkage at the final checkpoint for 9 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.45; ours_v2_beta1: slope_U = 0.30, slope_gh = 0.49, slope_a = 0.21; ours_v3: slope_U = 0.31, slope_gh = 0.49, slope_a = 0.20; ours_v3_knownS: slope_gh = 0.40; ours_v3_sparse: slope_U = 0.40, slope_a = 0.27; pbo_v2_beta1: slope_U = 0.41; pbo_v3: slope_U = 0.37; sim_design_composite_v3: slope_gh = 0.31; sim_design_composite_v3_knownS: slope_gh = 0.40
- **WARN** RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100: amplitude shrinkage at the final checkpoint for 10 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.38; ours_v2_beta1: slope_U = 0.43, slope_gh = 0.31, slope_a = 0.34; ours_v3: slope_gh = 0.43, slope_a = 0.47; ours_v3_knownS: slope_gh = 0.41; ours_v3_sparse: slope_gh = 0.47; pbo_v2_beta1: slope_U = 0.33; pbo_v3: slope_U = 0.44; sim_design_composite_v3: slope_gh = 0.15; sim_design_composite_v3_knownS: slope_U = 0.46, slope_gh = 0.30; sim_design_composite_v3_sparse: slope_gh = 0.17, slope_a = 0.49
- **WARN** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 12 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.37; ours_v2_beta1: slope_U = 0.44, slope_gh = 0.35, slope_a = 0.41; ours_v3: slope_U = 0.40, slope_gh = 0.42, slope_a = 0.34; ours_v3_knownS: slope_U = 0.37, slope_gh = 0.34, slope_a = 0.39; ours_v3_sparse: slope_U = 0.40, slope_gh = 0.44, slope_a = 0.29; pbo_v2_beta1: slope_U = 0.44; pbo_v3: slope_U = 0.37; pbo_v3_knownS: slope_U = 0.40; pbo_v3_sparse: slope_U = 0.31; sim_design_composite_v3: slope_gh = 0.23; sim_design_composite_v3_knownS: slope_U = 0.36, slope_gh = 0.30, slope_a = 0.40; sim_design_composite_v3_sparse: slope_gh = 0.29
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100: amplitude shrinkage at the final checkpoint for 9 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.18, slope_a = 0.17; ours_v3: slope_U = 0.09, slope_gh = 0.39, slope_a = 0.08; ours_v3_knownS: slope_gh = 0.43; ours_v3_sparse: slope_U = 0.37, slope_a = 0.36; pbo_v2_beta1: slope_U = 0.23; pbo_v3: slope_U = 0.15; sim_design_composite_v3: slope_U = 0.13, slope_gh = 0.26, slope_a = 0.13; sim_design_composite_v3_knownS: slope_U = 0.43, slope_gh = 0.50, slope_a = 0.43; sim_design_composite_v3_sparse: slope_U = 0.43, slope_a = 0.43
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100: amplitude shrinkage at the final checkpoint for 7 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_gh = 0.43; ours_v3_sparse: slope_U = 0.49, slope_a = 0.49; pbo_v2_beta1: slope_U = 0.44; pbo_v3: slope_U = 0.35; sim_design_composite_v3: slope_gh = 0.38; sim_design_composite_v3_knownS: slope_gh = 0.39; sim_design_composite_v3_sparse: slope_gh = 0.43
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100: amplitude shrinkage at the final checkpoint for 10 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.16, slope_a = 0.15; ours_v3: slope_U = 0.08, slope_gh = 0.22, slope_a = 0.08; ours_v3_knownS: slope_gh = 0.45; ours_v3_sparse: slope_U = 0.17, slope_a = 0.16; pbo_v2_beta1: slope_U = 0.22; pbo_v3: slope_U = 0.12; pbo_v3_sparse: slope_U = 0.38; sim_design_composite_v3: slope_U = 0.07, slope_gh = 0.17, slope_a = 0.07; sim_design_composite_v3_knownS: slope_gh = 0.29; sim_design_composite_v3_sparse: slope_gh = 0.13
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 12 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.37; ours_v2_beta1: slope_U = 0.44, slope_gh = 0.14, slope_a = 0.44; ours_v3: slope_a = 0.49; ours_v3_knownS: slope_a = 0.49; ours_v3_sparse: slope_U = 0.24, slope_gh = 0.48, slope_a = 0.17; pbo_v2_beta1: slope_U = 0.23; pbo_v3: slope_U = 0.26; pbo_v3_knownS: slope_U = 0.38; pbo_v3_sparse: slope_U = 0.25; sim_design_composite_v3: slope_gh = 0.19; sim_design_composite_v3_knownS: slope_gh = 0.19; sim_design_composite_v3_sparse: slope_U = 0.43, slope_gh = 0.31, slope_a = 0.32
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100: amplitude shrinkage at the final checkpoint for 9 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_a = 0.48; ours_v3: slope_U = 0.22, slope_gh = 0.33, slope_a = 0.20; ours_v3_knownS: slope_U = 0.50, slope_gh = 0.48, slope_a = 0.50; ours_v3_sparse: slope_U = 0.32, slope_a = 0.31; pbo_v2_beta1: slope_U = 0.38; pbo_v3: slope_U = 0.24; sim_design_composite_v3: slope_gh = -0.11; sim_design_composite_v3_knownS: slope_gh = 0.24; sim_design_composite_v3_sparse: slope_gh = 0.27
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100: amplitude shrinkage at the final checkpoint for 6 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v3_sparse: slope_U = 0.33, slope_gh = 0.46, slope_a = 0.30; pbo_v2_beta1: slope_U = 0.32; pbo_v3: slope_U = 0.45; sim_design_composite_v3: slope_gh = -0.18; sim_design_composite_v3_knownS: slope_gh = 0.39; sim_design_composite_v3_sparse: slope_U = 0.41, slope_gh = 0.23, slope_a = 0.40
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 10 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.44; ours_v2_beta1: slope_U = 0.45, slope_gh = 0.29, slope_a = 0.44; ours_v3_knownS: slope_U = 0.41, slope_a = 0.39; ours_v3_sparse: slope_U = 0.38, slope_a = 0.35; pbo_v2_beta1: slope_U = 0.27; pbo_v3: slope_U = 0.29; pbo_v3_sparse: slope_U = 0.32; sim_design_composite_v3: slope_gh = 0.07; sim_design_composite_v3_knownS: slope_U = 0.41, slope_gh = 0.26, slope_a = 0.42; sim_design_composite_v3_sparse: slope_U = 0.33, slope_gh = 0.21, slope_a = 0.32
- **WARN** RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100: amplitude shrinkage at the final checkpoint for 7 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.22, slope_a = 0.21; ours_v3: slope_U = 0.17, slope_gh = 0.50, slope_a = 0.16; pbo_v2_beta1: slope_U = 0.25; pbo_v3: slope_U = 0.23; pbo_v3_sparse: slope_U = 0.49; sim_design_composite_v3: slope_U = 0.35, slope_gh = 0.39, slope_a = 0.34; sim_design_composite_v3_knownS: slope_U = 0.47, slope_a = 0.46
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100: amplitude shrinkage at the final checkpoint for 7 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.19, slope_gh = 0.45, slope_a = 0.19; ours_v3: slope_U = 0.12, slope_gh = 0.37, slope_a = 0.11; ours_v3_knownS: slope_U = 0.44, slope_a = 0.44; ours_v3_sparse: slope_U = 0.13, slope_a = 0.13; pbo_v2_beta1: slope_U = 0.19; pbo_v3: slope_U = 0.09; sim_design_composite_v3: slope_U = 0.08, slope_gh = 0.27, slope_a = 0.08
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100: amplitude shrinkage at the final checkpoint for 10 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.49; ours_v2_beta1: slope_U = 0.32, slope_a = 0.30; ours_v3: slope_U = 0.29, slope_a = 0.28; ours_v3_knownS: slope_a = 0.50; ours_v3_sparse: slope_U = 0.25, slope_a = 0.24; pbo_v2_beta1: slope_U = 0.22; pbo_v3: slope_U = 0.22; pbo_v3_sparse: slope_U = 0.44; sim_design_composite_v3: slope_U = 0.34, slope_gh = 0.49, slope_a = 0.33; sim_design_composite_v3_knownS: slope_U = 0.42, slope_a = 0.41
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100: amplitude shrinkage at the final checkpoint for 7 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v2_beta1: slope_U = 0.43, slope_gh = 0.36, slope_a = 0.43; ours_v3_sparse: slope_U = 0.45, slope_a = 0.43; pbo_v2_beta1: slope_U = 0.27; pbo_v3: slope_U = 0.28; pbo_v3_sparse: slope_U = 0.48; sim_design_composite_v3: slope_gh = 0.29; sim_design_composite_v3_knownS: slope_U = 0.43, slope_a = 0.42
- **WARN** RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 10 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.33; ours_v2_beta1: slope_U = 0.41, slope_gh = 0.42, slope_a = 0.41; ours_v3: slope_U = 0.42, slope_a = 0.40; ours_v3_knownS: slope_U = 0.49, slope_a = 0.49; ours_v3_sparse: slope_U = 0.24, slope_a = 0.21; pbo_v2_beta1: slope_U = 0.28; pbo_v3: slope_U = 0.26; pbo_v3_sparse: slope_U = 0.33; sim_design_composite_v3: slope_gh = 0.33; sim_design_composite_v3_sparse: slope_gh = 0.38
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100: amplitude shrinkage at the final checkpoint for 12 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.28; ours_v2_beta1: slope_U = 0.06, slope_gh = 0.29, slope_a = 0.04; ours_v3: slope_U = 0.12, slope_gh = 0.11, slope_a = 0.12; ours_v3_knownS: slope_gh = 0.16; ours_v3_sparse: slope_gh = 0.25; pbo_v2_beta1: slope_U = 0.17; pbo_v3: slope_U = 0.09; pbo_v3_knownS: slope_U = 0.50; pbo_v3_sparse: slope_U = 0.48; sim_design_composite_v3: slope_U = 0.07, slope_gh = 0.11, slope_a = 0.07; sim_design_composite_v3_knownS: slope_U = 0.38, slope_gh = 0.29, slope_a = 0.39; sim_design_composite_v3_sparse: slope_gh = 0.37
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100: amplitude shrinkage at the final checkpoint for 11 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.19; ours_v2_beta1: slope_U = 0.21, slope_gh = 0.23, slope_a = 0.19; ours_v3: slope_U = 0.23, slope_gh = 0.16, slope_a = 0.24; ours_v3_knownS: slope_gh = 0.25; ours_v3_sparse: slope_gh = 0.26; pbo_v2_beta1: slope_U = 0.29; pbo_v3: slope_U = 0.21; pbo_v3_sparse: slope_U = 0.40; sim_design_composite_v3: slope_U = 0.38, slope_gh = 0.20, slope_a = 0.37; sim_design_composite_v3_knownS: slope_U = 0.30, slope_gh = 0.25, slope_a = 0.30; sim_design_composite_v3_sparse: slope_gh = 0.21
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100: amplitude shrinkage at the final checkpoint for 12 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.15; ours_v2_beta1: slope_U = 0.26, slope_gh = 0.14, slope_a = 0.26; ours_v3: slope_U = 0.43, slope_gh = 0.22, slope_a = 0.48; ours_v3_knownS: slope_U = 0.31, slope_gh = 0.17, slope_a = 0.39; ours_v3_sparse: slope_U = 0.40, slope_gh = 0.19, slope_a = 0.47; pbo_v2_beta1: slope_U = 0.15; pbo_v3: slope_U = 0.19; pbo_v3_knownS: slope_U = 0.40; pbo_v3_sparse: slope_U = 0.36; sim_design_composite_v3: slope_gh = 0.11; sim_design_composite_v3_knownS: slope_U = 0.35, slope_gh = 0.22, slope_a = 0.41; sim_design_composite_v3_sparse: slope_gh = 0.08
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 12 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.14; ours_v2_beta1: slope_U = 0.31, slope_gh = 0.15, slope_a = 0.33; ours_v3: slope_U = 0.41, slope_gh = 0.20, slope_a = 0.48; ours_v3_knownS: slope_U = 0.34, slope_gh = 0.16, slope_a = 0.42; ours_v3_sparse: slope_U = 0.31, slope_gh = 0.19, slope_a = 0.35; pbo_v2_beta1: slope_U = 0.18; pbo_v3: slope_U = 0.22; pbo_v3_knownS: slope_U = 0.32; pbo_v3_sparse: slope_U = 0.26; sim_design_composite_v3: slope_gh = 0.03; sim_design_composite_v3_knownS: slope_U = 0.30, slope_gh = 0.12, slope_a = 0.39; sim_design_composite_v3_sparse: slope_U = 0.47, slope_gh = 0.10
- **WARN** RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100: bope — final recommendation is an exact cube vertex in 10/10 runs (true optimum is not a vertex: 17/20 coordinates on a bound); its regret is then the regret of a corner (best corner: 0.0873), not evidence of learning
- **WARN** RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100: bope — recommendation frozen (bit-identical) over the second half of the run in 70 % of runs
- **WARN** RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100: bope — final recommendation is an exact cube vertex in 9/10 runs (true optimum is not a vertex: 7/10 coordinates on a bound); its regret is then the regret of a corner (best corner: 0.1205), not evidence of learning
- **WARN** RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100: bope — recommendation never changes over the whole run in 10 % of runs
- **WARN** RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100: bope — final recommendation is an exact cube vertex in 10/10 runs (true optimum is not a vertex: 0/4 coordinates on a bound); its regret is then the regret of a corner (best corner: 0.2702), not evidence of learning
- **WARN** RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100: bope — recommendation never changes over the whole run in 10 % of runs
- **WARN** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: bope — recommendation never changes over the whole run in 10 % of runs
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100: bope — final recommendation is an exact cube vertex in 9/10 runs (true optimum is not a vertex: 47/50 coordinates on a bound); its regret is then the regret of a corner (best corner: 0.3281), not evidence of learning
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100: bope — recommendation frozen (bit-identical) over the second half of the run in 60 % of runs
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100: bope — final recommendation is an exact cube vertex in 8/10 runs (true optimum is not a vertex: 17/20 coordinates on a bound); its regret is then the regret of a corner (best corner: 0.3271), not evidence of learning
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100: bope — final recommendation is an exact cube vertex in 7/10 runs (true optimum is not a vertex: 7/10 coordinates on a bound); its regret is then the regret of a corner (best corner: 0.3272), not evidence of learning
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100: bope — final recommendation is an exact cube vertex in 8/10 runs (true optimum is not a vertex: 2/5 coordinates on a bound); its regret is then the regret of a corner (best corner: 0.3270), not evidence of learning
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100: bope — recommendation never changes over the whole run in 10 % of runs
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100: bope — final recommendation is an exact cube vertex in 4/10 runs (true optimum is not a vertex: 14/20 coordinates on a bound); its regret is then the regret of a corner (best corner: 1.3759), not evidence of learning
- **WARN** RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100: bope and bope_then_pick have identical comparison sequences in 0/10 seeds and identical recommendations at every checkpoint in 1/10 — the two settings do not differ in effect
- **WARN** RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100: bope and bope_then_pick have identical comparison sequences in 0/10 seeds and identical recommendations at every checkpoint in 2/10 — the two settings do not differ in effect
- **WARN** RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100: bope and bope_then_pick have identical comparison sequences in 0/10 seeds and identical recommendations at every checkpoint in 1/10 — the two settings do not differ in effect
- **NA** hyperparameter bounds/priors are not logged: pile-up at the directory-wide extreme is used as a proxy for 'at bound'
- **NA** identical-queries-across-λ: only one λ per method in this directory
- **NA** fields absent from the logs that would make model-health checks direct: `hyperparameters` (kernel hyperparameters after every fit, with their bounds/priors); `fit_log` (per-fit convergence flag, iterations, gradient norm); `env` (OMP/MKL thread env, hostname, device)
- **INFO** identical-trajectory test across methods done for every method pair with common seeds

**Fit status (as logged)**

| method | runs | non-converged fits / run | per human comparison | fit exceptions | other events |
| --- | --- | --- | --- | --- | --- |
| bope | 230 | 0.0 | 0.00 | 0 | – |
| bope_then_pick | 230 | 0.0 | 0.00 | 0 | – |
| ours_v2_beta1 | 230 | 0.7 | 0.01 | 0 | – |
| ours_v3 | 230 | 0.3 | 0.00 | 0 | – |
| ours_v3_knownS | 230 | 0.0 | 0.00 | 0 | – |
| ours_v3_sparse | 230 | 35.8 | 0.36 | 0 | – |
| pbo_v2_beta1 | 230 | 0.0 | 0.00 | 0 | – |
| pbo_v3 | 230 | 0.1 | 0.00 | 0 | – |
| pbo_v3_knownS | 230 | 1.9 | 0.02 | 0 | – |
| pbo_v3_sparse | 230 | 21.3 | 0.21 | 0 | – |
| sim_design_composite_v3 | 230 | 2.0 | 0.02 | 0 | – |
| sim_design_composite_v3_knownS | 230 | 0.1 | 0.00 | 0 | – |
| sim_design_composite_v3_sparse | 230 | 44.7 | 0.45 | 0 | – |

**Logged hyperparameters (checkpoint diagnostics); pile-up = share within 1 % of the directory-wide min / max**

| hyperparameter | method | n values | min | median | max | at min | at max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ls_a | ours_v2_beta1 | 46200 | 0.054 | 1.684 | 9.785 | 0 % | 0 % |
| ls_a | ours_v3 | 46200 | 0.042 | 1.795 | 15.273 | 0 % | 0 % |
| ls_a | ours_v3_knownS | 6900 | 0.062 | 0.473 | 4.381 | 0 % | 0 % |
| ls_a | ours_v3_sparse | 46200 | 0.033 | 999.370 | 10000.000 | 0 % | 23 % |
| ls_a | pbo_v2_beta1 | 46200 | 0.051 | 2.111 | 10.002 | 0 % | 0 % |
| ls_a | pbo_v3 | 46200 | 0.062 | 2.015 | 14.316 | 0 % | 0 % |
| ls_a | pbo_v3_knownS | 6900 | 0.057 | 0.563 | 2.996 | 0 % | 0 % |
| ls_a | pbo_v3_sparse | 46200 | 0.042 | 2627.595 | 10000.000 | 0 % | 24 % |
| ls_a | sim_design_composite_v3 | 46200 | 0.081 | 1.862 | 21.170 | 0 % | 0 % |
| ls_a | sim_design_composite_v3_knownS | 6900 | 0.062 | 0.548 | 4.099 | 0 % | 0 % |
| ls_a | sim_design_composite_v3_sparse | 46200 | 0.038 | 2177.715 | 10000.000 | 0 % | 22 % |
| rho | ours_v2_beta1 | 2300 | 0.154 | 1.521 | 132.577 | 0 % | 0 % |
| rho | ours_v3 | 2300 | 0.357 | 1.713 | 140.934 | 0 % | 0 % |
| rho | ours_v3_knownS | 2300 | 0.290 | 2.034 | 40.965 | 0 % | 0 % |
| rho | ours_v3_sparse | 2300 | 0.558 | 2.601 | 82.946 | 0 % | 0 % |
| rho | pbo_v3_knownS | 2300 | 0.279 | 3.155 | 142.860 | 0 % | 0 % |
| rho | sim_design_composite_v3 | 2300 | 0.201 | 1.591 | 313.337 | 0 % | 0 % |
| rho | sim_design_composite_v3_knownS | 2300 | 0.254 | 2.007 | 39.205 | 0 % | 0 % |
| rho | sim_design_composite_v3_sparse | 2300 | 0.329 | 2.926 | 100.982 | 0 % | 0 % |
| s2 | ours_v2_beta1 | 2300 | 1.652 | 11.381 | 1000.000 | 0 % | 0 % |
| s2 | ours_v3 | 2300 | 1.760 | 12.242 | 411.550 | 0 % | 0 % |
| s2 | ours_v3_knownS | 2300 | 1.567 | 17.506 | 598.610 | 0 % | 0 % |
| s2 | ours_v3_sparse | 2300 | 1.982 | 23.784 | 506.666 | 0 % | 0 % |
| s2 | pbo_v2_beta1 | 2300 | 2.158 | 12.154 | 1000.000 | 0 % | 0 % |
| s2 | pbo_v3 | 2300 | 1.424 | 10.144 | 1000.000 | 0 % | 0 % |
| s2 | pbo_v3_knownS | 2300 | 1.280 | 7.931 | 1000.000 | 0 % | 0 % |
| s2 | pbo_v3_sparse | 2300 | 2.864 | 35.474 | 1000.000 | 0 % | 1 % |
| s2 | sim_design_composite_v3 | 2300 | 1.325 | 8.319 | 1000.000 | 0 % | 0 % |
| s2 | sim_design_composite_v3_knownS | 2300 | 1.527 | 17.238 | 880.872 | 0 % | 0 % |
| s2 | sim_design_composite_v3_sparse | 2300 | 2.093 | 20.262 | 1000.000 | 0 % | 0 % |

**Logged model diagnostics at the final checkpoint (mean over seeds; computed by pmpbo, not re-derived)**

| task | method | slope Û | slope ĝĥ | slope â | corr â | corr Û | corr ĝĥ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | bope | – | 0.49 | – | – | 0.34 | 0.80 |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | ours_v2_beta1 | 0.76 | 0.61 | 0.49 | 0.33 | 0.52 | 0.89 |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | ours_v3 | 0.88 | 0.55 | 0.76 | 0.51 | 0.62 | 0.86 |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | ours_v3_knownS | 0.71 | 0.53 | 0.83 | 0.68 | 0.64 | 0.86 |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | ours_v3_sparse | 1.34 | 0.60 | 1.21 | 0.46 | 0.52 | 0.93 |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | pbo_v2_beta1 | 0.45 | – | – | – | 0.44 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | pbo_v3 | 0.51 | – | – | – | 0.51 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | pbo_v3_knownS | 1.10 | – | – | – | 0.64 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | pbo_v3_sparse | 0.56 | – | – | – | 0.34 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | sim_design_composite_v3 | 0.70 | 0.42 | 0.58 | 0.43 | 0.59 | 0.85 |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | 0.82 | 0.71 | 0.92 | 0.71 | 0.68 | 0.89 |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | 1.21 | 0.89 | 1.03 | 0.41 | 0.52 | 0.75 |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | bope | – | 0.49 | – | – | 0.38 | 0.83 |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | ours_v2_beta1 | 0.60 | 0.47 | 0.39 | 0.44 | 0.62 | 0.80 |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | ours_v3 | 0.86 | 0.70 | 0.77 | 0.54 | 0.61 | 0.91 |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | ours_v3_knownS | 0.61 | 0.58 | 0.67 | 0.69 | 0.66 | 0.88 |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | ours_v3_sparse | 0.96 | 0.62 | 0.95 | 0.58 | 0.63 | 0.93 |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | pbo_v2_beta1 | 0.61 | – | – | – | 0.62 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | pbo_v3 | 0.63 | – | – | – | 0.54 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | pbo_v3_knownS | 0.94 | – | – | – | 0.64 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | pbo_v3_sparse | 0.69 | – | – | – | 0.50 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | sim_design_composite_v3 | 0.99 | 0.43 | 0.78 | 0.55 | 0.72 | 0.70 |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | 1.06 | 0.91 | 1.14 | 0.77 | 0.74 | 0.86 |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | 1.34 | 0.83 | 1.09 | 0.53 | 0.66 | 0.69 |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | bope | – | 0.35 | – | – | 0.19 | 0.76 |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v2_beta1 | 0.96 | 0.41 | 0.41 | 0.43 | 0.79 | 0.74 |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v3 | 1.20 | 0.67 | 0.89 | 0.65 | 0.79 | 0.94 |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v3_knownS | 1.15 | 0.73 | 0.96 | 0.74 | 0.79 | 0.92 |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v3_sparse | 0.79 | 0.49 | 0.51 | 0.49 | 0.63 | 0.91 |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_v2_beta1 | 0.52 | – | – | – | 0.70 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_v3 | 0.70 | – | – | – | 0.69 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_v3_knownS | 0.62 | – | – | – | 0.60 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_v3_sparse | 0.47 | – | – | – | 0.64 | – |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | sim_design_composite_v3 | 1.11 | 0.44 | 0.43 | 0.40 | 0.81 | 0.67 |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | sim_design_composite_v3_knownS | 0.97 | 0.36 | 0.45 | 0.39 | 0.78 | 0.68 |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | sim_design_composite_v3_sparse | 0.95 | 0.38 | 0.39 | 0.47 | 0.78 | 0.64 |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | bope | – | 0.56 | – | – | 0.33 | 0.78 |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | ours_v2_beta1 | 0.13 | 0.62 | 0.04 | 0.22 | 0.44 | 0.89 |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | ours_v3 | 0.16 | 0.50 | 0.10 | 0.37 | 0.52 | 0.90 |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | ours_v3_knownS | 0.66 | 0.50 | 0.69 | 0.80 | 0.81 | 0.91 |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | ours_v3_sparse | 0.20 | 0.53 | 0.14 | 0.17 | 0.35 | 0.90 |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | pbo_v2_beta1 | 0.32 | – | – | – | 0.59 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | pbo_v3 | 0.15 | – | – | – | 0.61 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | pbo_v3_knownS | 0.83 | – | – | – | 0.82 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | pbo_v3_sparse | 0.30 | – | – | – | 0.25 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | sim_design_composite_v3 | 0.12 | 0.36 | 0.07 | 0.32 | 0.49 | 0.89 |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | sim_design_composite_v3_knownS | 0.77 | 0.52 | 0.82 | 0.74 | 0.75 | 0.85 |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | sim_design_composite_v3_sparse | 0.65 | 0.66 | 0.60 | 0.36 | 0.45 | 0.70 |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | bope | – | 0.45 | – | – | 0.45 | 0.79 |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | ours_v2_beta1 | 0.30 | 0.49 | 0.21 | 0.43 | 0.63 | 0.90 |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | ours_v3 | 0.31 | 0.49 | 0.20 | 0.44 | 0.64 | 0.91 |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | ours_v3_knownS | 0.66 | 0.40 | 0.75 | 0.77 | 0.77 | 0.86 |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | ours_v3_sparse | 0.40 | 0.54 | 0.27 | 0.23 | 0.43 | 0.92 |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | pbo_v2_beta1 | 0.41 | – | – | – | 0.79 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | pbo_v3 | 0.37 | – | – | – | 0.71 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | pbo_v3_knownS | 0.79 | – | – | – | 0.79 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | pbo_v3_sparse | 0.55 | – | – | – | 0.52 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | sim_design_composite_v3 | 0.66 | 0.31 | 0.63 | 0.60 | 0.70 | 0.60 |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | 0.62 | 0.40 | 0.69 | 0.88 | 0.86 | 0.74 |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | 0.90 | 0.55 | 0.89 | 0.57 | 0.67 | 0.74 |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | bope | – | 0.38 | – | – | 0.60 | 0.83 |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | ours_v2_beta1 | 0.43 | 0.31 | 0.34 | 0.47 | 0.70 | 0.81 |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | ours_v3 | 0.54 | 0.43 | 0.47 | 0.63 | 0.80 | 0.93 |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | ours_v3_knownS | 0.55 | 0.41 | 0.64 | 0.80 | 0.83 | 0.93 |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | ours_v3_sparse | 0.60 | 0.47 | 0.53 | 0.40 | 0.66 | 0.91 |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | pbo_v2_beta1 | 0.33 | – | – | – | 0.81 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | pbo_v3 | 0.44 | – | – | – | 0.73 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | pbo_v3_knownS | 0.68 | – | – | – | 0.76 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | pbo_v3_sparse | 0.58 | – | – | – | 0.78 | – |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | sim_design_composite_v3 | 0.72 | 0.15 | 0.71 | 0.63 | 0.76 | 0.55 |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | 0.46 | 0.30 | 0.60 | 0.79 | 0.77 | 0.73 |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | 0.56 | 0.17 | 0.49 | 0.47 | 0.74 | 0.48 |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | bope | – | 0.37 | – | – | 0.65 | 0.83 |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v2_beta1 | 0.44 | 0.35 | 0.41 | 0.58 | 0.78 | 0.88 |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v3 | 0.40 | 0.42 | 0.34 | 0.66 | 0.85 | 0.93 |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v3_knownS | 0.37 | 0.34 | 0.39 | 0.77 | 0.85 | 0.91 |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v3_sparse | 0.40 | 0.44 | 0.29 | 0.41 | 0.69 | 0.93 |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_v2_beta1 | 0.44 | – | – | – | 0.74 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_v3 | 0.37 | – | – | – | 0.73 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_v3_knownS | 0.40 | – | – | – | 0.81 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_v3_sparse | 0.31 | – | – | – | 0.74 | – |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | sim_design_composite_v3 | 0.61 | 0.23 | 0.66 | 0.71 | 0.88 | 0.80 |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | sim_design_composite_v3_knownS | 0.36 | 0.30 | 0.40 | 0.70 | 0.77 | 0.78 |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | sim_design_composite_v3_sparse | 0.65 | 0.29 | 0.71 | 0.56 | 0.76 | 0.60 |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | bope | – | 0.65 | – | – | 0.09 | 0.74 |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | ours_v2_beta1 | 0.18 | 0.55 | 0.17 | 0.48 | 0.47 | 0.84 |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | ours_v3 | 0.09 | 0.39 | 0.08 | 0.43 | 0.40 | 0.72 |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | ours_v3_knownS | 0.58 | 0.43 | 0.58 | 0.80 | 0.79 | 0.68 |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | ours_v3_sparse | 0.37 | 0.66 | 0.36 | 0.43 | 0.44 | 0.84 |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | pbo_v2_beta1 | 0.23 | – | – | – | 0.74 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | pbo_v3 | 0.15 | – | – | – | 0.71 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | pbo_v3_knownS | 0.89 | – | – | – | 0.91 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | pbo_v3_sparse | 0.59 | – | – | – | 0.62 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | sim_design_composite_v3 | 0.13 | 0.26 | 0.13 | 0.60 | 0.60 | 0.67 |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | sim_design_composite_v3_knownS | 0.43 | 0.50 | 0.43 | 0.87 | 0.86 | 0.70 |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | sim_design_composite_v3_sparse | 0.43 | 0.53 | 0.43 | 0.62 | 0.62 | 0.69 |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | bope | – | 0.59 | – | – | 0.16 | 0.79 |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | ours_v2_beta1 | 0.55 | 0.43 | 0.55 | 0.82 | 0.82 | 0.76 |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | ours_v3 | 0.96 | 0.73 | 0.95 | 0.78 | 0.79 | 0.88 |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | ours_v3_knownS | 0.66 | 0.54 | 0.66 | 0.83 | 0.82 | 0.76 |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | ours_v3_sparse | 0.49 | 0.69 | 0.49 | 0.66 | 0.67 | 0.82 |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | pbo_v2_beta1 | 0.44 | – | – | – | 0.85 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | pbo_v3 | 0.35 | – | – | – | 0.83 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | pbo_v3_knownS | 1.01 | – | – | – | 0.86 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | pbo_v3_sparse | 0.53 | – | – | – | 0.80 | – |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | sim_design_composite_v3 | 0.61 | 0.38 | 0.60 | 0.78 | 0.78 | 0.59 |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | 0.59 | 0.39 | 0.62 | 0.88 | 0.85 | 0.62 |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | 0.87 | 0.43 | 0.88 | 0.77 | 0.77 | 0.57 |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | bope | – | 0.56 | – | – | 0.15 | 0.91 |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | ours_v2_beta1 | 0.16 | 0.60 | 0.15 | 0.54 | 0.53 | 0.91 |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | ours_v3 | 0.08 | 0.22 | 0.08 | 0.52 | 0.52 | 0.80 |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | ours_v3_knownS | 0.71 | 0.45 | 0.72 | 0.83 | 0.83 | 0.90 |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | ours_v3_sparse | 0.17 | 0.55 | 0.16 | 0.29 | 0.33 | 0.92 |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | pbo_v2_beta1 | 0.22 | – | – | – | 0.82 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | pbo_v3 | 0.12 | – | – | – | 0.72 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | pbo_v3_knownS | 0.67 | – | – | – | 0.90 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | pbo_v3_sparse | 0.38 | – | – | – | 0.74 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | sim_design_composite_v3 | 0.07 | 0.17 | 0.07 | 0.48 | 0.50 | 0.55 |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | sim_design_composite_v3_knownS | 0.79 | 0.29 | 0.80 | 0.87 | 0.86 | 0.31 |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | sim_design_composite_v3_sparse | 0.68 | 0.13 | 0.68 | 0.62 | 0.64 | 0.47 |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | bope | – | 0.37 | – | – | 0.38 | 0.75 |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1 | 0.44 | 0.14 | 0.44 | 0.82 | 0.85 | 0.28 |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v3 | 0.50 | 0.59 | 0.49 | 0.74 | 0.80 | 0.82 |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v3_knownS | 0.50 | 0.59 | 0.49 | 0.74 | 0.80 | 0.82 |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v3_sparse | 0.24 | 0.48 | 0.17 | 0.52 | 0.72 | 0.78 |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v2_beta1 | 0.23 | – | – | – | 0.88 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v3 | 0.26 | – | – | – | 0.87 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v3_knownS | 0.38 | – | – | – | 0.83 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v3_sparse | 0.25 | – | – | – | 0.84 | – |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v3 | 0.55 | 0.19 | 0.52 | 0.83 | 0.87 | 0.41 |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v3_knownS | 0.55 | 0.19 | 0.52 | 0.83 | 0.87 | 0.41 |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v3_sparse | 0.43 | 0.31 | 0.32 | 0.62 | 0.79 | 0.32 |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | bope | – | 0.53 | – | – | 0.22 | 0.88 |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | ours_v2_beta1 | 0.51 | 0.69 | 0.48 | 0.71 | 0.72 | 0.92 |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | ours_v3 | 0.22 | 0.33 | 0.20 | 0.65 | 0.67 | 0.82 |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | ours_v3_knownS | 0.50 | 0.48 | 0.50 | 0.86 | 0.87 | 0.92 |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | ours_v3_sparse | 0.32 | 0.54 | 0.31 | 0.51 | 0.54 | 0.91 |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | pbo_v2_beta1 | 0.38 | – | – | – | 0.83 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | pbo_v3 | 0.24 | – | – | – | 0.77 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | pbo_v3_knownS | 0.71 | – | – | – | 0.88 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | pbo_v3_sparse | 0.72 | – | – | – | 0.82 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | sim_design_composite_v3 | 1.26 | -0.11 | 1.24 | 0.78 | 0.80 | -0.27 |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | 0.56 | 0.24 | 0.57 | 0.84 | 0.83 | 0.58 |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | 0.70 | 0.27 | 0.70 | 0.79 | 0.80 | 0.50 |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | bope | – | 0.52 | – | – | 0.30 | 0.90 |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | ours_v2_beta1 | 0.72 | 0.55 | 0.70 | 0.79 | 0.80 | 0.89 |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | ours_v3 | 0.85 | 0.53 | 0.82 | 0.78 | 0.80 | 0.84 |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | ours_v3_knownS | 0.53 | 0.52 | 0.53 | 0.78 | 0.79 | 0.90 |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | ours_v3_sparse | 0.33 | 0.46 | 0.30 | 0.51 | 0.56 | 0.85 |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | pbo_v2_beta1 | 0.32 | – | – | – | 0.87 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | pbo_v3 | 0.45 | – | – | – | 0.80 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | pbo_v3_knownS | 0.81 | – | – | – | 0.89 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | pbo_v3_sparse | 0.53 | – | – | – | 0.85 | – |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | sim_design_composite_v3 | 0.72 | -0.18 | 0.73 | 0.77 | 0.80 | -0.31 |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | 0.59 | 0.39 | 0.61 | 0.86 | 0.85 | 0.65 |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | 0.41 | 0.23 | 0.40 | 0.79 | 0.80 | 0.61 |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | bope | – | 0.44 | – | – | 0.36 | 0.84 |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1 | 0.45 | 0.29 | 0.44 | 0.84 | 0.88 | 0.75 |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v3 | 0.64 | 0.57 | 0.60 | 0.83 | 0.85 | 0.88 |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v3_knownS | 0.41 | 0.54 | 0.39 | 0.79 | 0.80 | 0.83 |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v3_sparse | 0.38 | 0.53 | 0.35 | 0.62 | 0.68 | 0.85 |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v2_beta1 | 0.27 | – | – | – | 0.88 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v3 | 0.29 | – | – | – | 0.89 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v3_knownS | 0.59 | – | – | – | 0.88 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v3_sparse | 0.32 | – | – | – | 0.88 | – |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v3 | 0.56 | 0.07 | 0.57 | 0.83 | 0.86 | 0.26 |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v3_knownS | 0.41 | 0.26 | 0.42 | 0.86 | 0.85 | 0.63 |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v3_sparse | 0.33 | 0.21 | 0.32 | 0.72 | 0.76 | 0.56 |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | bope | – | 0.56 | – | – | 0.10 | 0.72 |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | ours_v2_beta1 | 0.22 | 0.57 | 0.21 | 0.75 | 0.75 | 0.86 |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | ours_v3 | 0.17 | 0.50 | 0.16 | 0.71 | 0.71 | 0.89 |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | ours_v3_knownS | 0.57 | 0.70 | 0.56 | 0.85 | 0.85 | 0.77 |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | ours_v3_sparse | 0.65 | 0.82 | 0.64 | 0.73 | 0.74 | 0.89 |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | pbo_v2_beta1 | 0.25 | – | – | – | 0.83 | – |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | pbo_v3 | 0.23 | – | – | – | 0.83 | – |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | pbo_v3_knownS | 0.69 | – | – | – | 0.91 | – |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | pbo_v3_sparse | 0.49 | – | – | – | 0.80 | – |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | sim_design_composite_v3 | 0.35 | 0.39 | 0.34 | 0.82 | 0.82 | 0.63 |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | 0.47 | 0.77 | 0.46 | 0.89 | 0.89 | 0.85 |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | 0.72 | 1.07 | 0.72 | 0.91 | 0.91 | 0.80 |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | bope | – | 0.57 | – | – | 0.09 | 0.58 |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | ours_v2_beta1 | 0.19 | 0.45 | 0.19 | 0.74 | 0.72 | 0.64 |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | ours_v3 | 0.12 | 0.37 | 0.11 | 0.79 | 0.78 | 0.89 |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | ours_v3_knownS | 0.44 | 0.74 | 0.44 | 0.88 | 0.88 | 0.85 |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | ours_v3_sparse | 0.13 | 0.68 | 0.13 | 0.24 | 0.30 | 0.89 |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | pbo_v2_beta1 | 0.19 | – | – | – | 0.77 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | pbo_v3 | 0.09 | – | – | – | 0.75 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | pbo_v3_knownS | 0.55 | – | – | – | 0.91 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | pbo_v3_sparse | 0.63 | – | – | – | 0.77 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | sim_design_composite_v3 | 0.08 | 0.27 | 0.08 | 0.62 | 0.60 | 0.70 |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | sim_design_composite_v3_knownS | 0.64 | 1.07 | 0.64 | 0.88 | 0.88 | 0.85 |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | sim_design_composite_v3_sparse | 0.59 | 0.98 | 0.58 | 0.78 | 0.78 | 0.76 |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | bope | – | 0.49 | – | – | 0.23 | 0.63 |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v2_beta1 | 0.32 | 0.80 | 0.30 | 0.77 | 0.76 | 0.77 |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v3 | 0.29 | 0.54 | 0.28 | 0.79 | 0.80 | 0.93 |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v3_knownS | 0.50 | 0.61 | 0.50 | 0.87 | 0.87 | 0.91 |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v3_sparse | 0.25 | 0.57 | 0.24 | 0.61 | 0.63 | 0.93 |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | pbo_v2_beta1 | 0.22 | – | – | – | 0.83 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | pbo_v3 | 0.22 | – | – | – | 0.83 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | pbo_v3_knownS | 0.94 | – | – | – | 0.92 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | pbo_v3_sparse | 0.44 | – | – | – | 0.79 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v3 | 0.34 | 0.49 | 0.33 | 0.74 | 0.74 | 0.65 |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | 0.42 | 0.67 | 0.41 | 0.89 | 0.89 | 0.73 |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | 1.00 | 1.16 | 1.00 | 0.90 | 0.90 | 0.71 |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | bope | – | 0.51 | – | – | 0.24 | 0.76 |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v2_beta1 | 0.43 | 0.36 | 0.43 | 0.79 | 0.80 | 0.62 |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v3 | 0.57 | 0.63 | 0.56 | 0.83 | 0.84 | 0.89 |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v3_knownS | 0.55 | 0.88 | 0.53 | 0.84 | 0.84 | 0.91 |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v3_sparse | 0.45 | 0.66 | 0.43 | 0.64 | 0.69 | 0.92 |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | pbo_v2_beta1 | 0.27 | – | – | – | 0.86 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | pbo_v3 | 0.28 | – | – | – | 0.84 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | pbo_v3_knownS | 0.69 | – | – | – | 0.91 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | pbo_v3_sparse | 0.48 | – | – | – | 0.83 | – |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v3 | 0.50 | 0.29 | 0.52 | 0.82 | 0.83 | 0.61 |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | 0.43 | 0.60 | 0.42 | 0.91 | 0.90 | 0.85 |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | 0.99 | 0.61 | 0.99 | 0.84 | 0.86 | 0.65 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | bope | – | 0.33 | – | – | 0.35 | 0.63 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | 0.41 | 0.42 | 0.41 | 0.82 | 0.83 | 0.60 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v3 | 0.42 | 0.63 | 0.40 | 0.83 | 0.83 | 0.81 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v3_knownS | 0.49 | 0.68 | 0.49 | 0.81 | 0.81 | 0.87 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v3_sparse | 0.24 | 0.70 | 0.21 | 0.57 | 0.62 | 0.86 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v2_beta1 | 0.28 | – | – | – | 0.81 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v3 | 0.26 | – | – | – | 0.91 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v3_knownS | 0.64 | – | – | – | 0.91 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v3_sparse | 0.33 | – | – | – | 0.87 | – |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v3 | 0.58 | 0.33 | 0.60 | 0.86 | 0.87 | 0.48 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v3_knownS | 0.53 | 0.72 | 0.51 | 0.85 | 0.86 | 0.78 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v3_sparse | 0.87 | 0.38 | 0.91 | 0.87 | 0.86 | 0.42 |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | bope | – | 0.28 | – | – | 0.27 | 0.83 |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | ours_v2_beta1 | 0.06 | 0.29 | 0.04 | 0.47 | 0.50 | 0.86 |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | ours_v3 | 0.12 | 0.11 | 0.12 | 0.73 | 0.74 | 0.84 |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | ours_v3_knownS | 0.59 | 0.16 | 0.62 | 0.89 | 0.87 | 0.75 |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | ours_v3_sparse | 0.54 | 0.25 | 0.55 | 0.65 | 0.66 | 0.85 |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | pbo_v2_beta1 | 0.17 | – | – | – | 0.79 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | pbo_v3 | 0.09 | – | – | – | 0.73 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | pbo_v3_knownS | 0.50 | – | – | – | 0.89 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | pbo_v3_sparse | 0.48 | – | – | – | 0.79 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | sim_design_composite_v3 | 0.07 | 0.11 | 0.07 | 0.64 | 0.65 | 0.72 |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | sim_design_composite_v3_knownS | 0.38 | 0.29 | 0.39 | 0.91 | 0.91 | 0.81 |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | sim_design_composite_v3_sparse | 0.74 | 0.37 | 0.75 | 0.79 | 0.79 | 0.68 |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | bope | – | 0.19 | – | – | 0.29 | 0.72 |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | ours_v2_beta1 | 0.21 | 0.23 | 0.19 | 0.67 | 0.71 | 0.81 |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | ours_v3 | 0.23 | 0.16 | 0.24 | 0.72 | 0.74 | 0.74 |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | ours_v3_knownS | 0.52 | 0.25 | 0.57 | 0.87 | 0.85 | 0.82 |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | ours_v3_sparse | 0.58 | 0.26 | 0.61 | 0.68 | 0.69 | 0.82 |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | pbo_v2_beta1 | 0.29 | – | – | – | 0.80 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | pbo_v3 | 0.21 | – | – | – | 0.78 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | pbo_v3_knownS | 0.63 | – | – | – | 0.84 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | pbo_v3_sparse | 0.40 | – | – | – | 0.80 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | sim_design_composite_v3 | 0.38 | 0.20 | 0.37 | 0.74 | 0.78 | 0.36 |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | 0.30 | 0.25 | 0.30 | 0.89 | 0.89 | 0.85 |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | 0.81 | 0.21 | 0.86 | 0.84 | 0.85 | 0.46 |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | bope | – | 0.15 | – | – | 0.51 | 0.76 |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | ours_v2_beta1 | 0.26 | 0.14 | 0.26 | 0.72 | 0.78 | 0.72 |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | ours_v3 | 0.43 | 0.22 | 0.48 | 0.74 | 0.80 | 0.82 |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | ours_v3_knownS | 0.31 | 0.17 | 0.39 | 0.85 | 0.81 | 0.81 |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | ours_v3_sparse | 0.40 | 0.19 | 0.47 | 0.76 | 0.78 | 0.77 |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | pbo_v2_beta1 | 0.15 | – | – | – | 0.77 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | pbo_v3 | 0.19 | – | – | – | 0.81 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | pbo_v3_knownS | 0.40 | – | – | – | 0.81 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | pbo_v3_sparse | 0.36 | – | – | – | 0.77 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | sim_design_composite_v3 | 0.52 | 0.11 | 0.58 | 0.74 | 0.80 | 0.37 |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | 0.35 | 0.22 | 0.41 | 0.86 | 0.84 | 0.75 |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | 0.64 | 0.08 | 0.72 | 0.72 | 0.80 | 0.15 |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | bope | – | 0.14 | – | – | 0.58 | 0.77 |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1 | 0.31 | 0.15 | 0.33 | 0.82 | 0.88 | 0.69 |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v3 | 0.41 | 0.20 | 0.48 | 0.81 | 0.85 | 0.78 |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v3_knownS | 0.34 | 0.16 | 0.42 | 0.84 | 0.84 | 0.78 |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v3_sparse | 0.31 | 0.19 | 0.35 | 0.62 | 0.68 | 0.73 |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v2_beta1 | 0.18 | – | – | – | 0.85 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v3 | 0.22 | – | – | – | 0.87 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v3_knownS | 0.32 | – | – | – | 0.83 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v3_sparse | 0.26 | – | – | – | 0.86 | – |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v3 | 0.60 | 0.03 | 0.71 | 0.72 | 0.81 | 0.08 |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v3_knownS | 0.30 | 0.12 | 0.39 | 0.85 | 0.85 | 0.60 |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v3_sparse | 0.47 | 0.10 | 0.53 | 0.77 | 0.86 | 0.34 |

**Recommendations: cube corners and frozen recommendations**

| task | method | runs | final rec on exact vertex | final-rec coords exactly 0/1 | x* coords on bound | compared designs on vertex | frozen over 2nd half | never changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | bope | 10 | 10/10 | 100 % | 17/20 | – | 70 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | bope_then_pick | 10 | 2/10 | 83 % | 17/20 | 6 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 52 % | 17/20 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | ours_v3 | 10 | 0/10 | 66 % | 17/20 | 3 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | ours_v3_knownS | 10 | 0/10 | 83 % | 17/20 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | ours_v3_sparse | 10 | 0/10 | 84 % | 17/20 | 1 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 42 % | 17/20 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | pbo_v3 | 10 | 0/10 | 57 % | 17/20 | 4 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | pbo_v3_knownS | 10 | 0/10 | 62 % | 17/20 | 2 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | pbo_v3_sparse | 10 | 0/10 | 38 % | 17/20 | 2 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | sim_design_composite_v3 | 10 | 0/10 | 58 % | 17/20 | 1 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0/10 | 85 % | 17/20 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0/10 | 60 % | 17/20 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | bope | 10 | 9/10 | 99 % | 7/10 | – | 80 % | 10 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | bope_then_pick | 10 | 1/10 | 55 % | 7/10 | 9 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 50 % | 7/10 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | ours_v3 | 10 | 0/10 | 57 % | 7/10 | 2 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | ours_v3_knownS | 10 | 0/10 | 65 % | 7/10 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | ours_v3_sparse | 10 | 1/10 | 76 % | 7/10 | 3 % | 10 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 57 % | 7/10 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | pbo_v3 | 10 | 0/10 | 43 % | 7/10 | 4 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | pbo_v3_knownS | 10 | 0/10 | 55 % | 7/10 | 3 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | pbo_v3_sparse | 10 | 0/10 | 49 % | 7/10 | 3 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | sim_design_composite_v3 | 10 | 0/10 | 54 % | 7/10 | 2 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0/10 | 67 % | 7/10 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0/10 | 61 % | 7/10 | 1 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | bope | 10 | 10/10 | 100 % | 0/4 | – | 100 % | 10 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | bope_then_pick | 10 | 1/10 | 10 % | 0/4 | 8 % | 10 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 0 % | 0/4 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v3 | 10 | 0/10 | 8 % | 0/4 | 1 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v3_knownS | 10 | 0/10 | 2 % | 0/4 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v3_sparse | 10 | 0/10 | 38 % | 0/4 | 1 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 5 % | 0/4 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_v3 | 10 | 0/10 | 5 % | 0/4 | 4 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0/10 | 8 % | 0/4 | 4 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_v3_sparse | 10 | 0/10 | 8 % | 0/4 | 4 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | sim_design_composite_v3 | 10 | 0/10 | 5 % | 0/4 | 1 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0/10 | 8 % | 0/4 | 1 % | 0 % | 0 % |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0/10 | 8 % | 0/4 | 1 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | bope | 10 | 0/10 | 92 % | 47/50 | – | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | bope_then_pick | 10 | 1/10 | 89 % | 47/50 | 5 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 23 % | 47/50 | 0 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | ours_v3 | 10 | 0/10 | 40 % | 47/50 | 0 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | ours_v3_knownS | 10 | 0/10 | 82 % | 47/50 | 0 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | ours_v3_sparse | 10 | 0/10 | 79 % | 47/50 | 0 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 17 % | 47/50 | 0 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | pbo_v3 | 10 | 0/10 | 31 % | 47/50 | 1 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | pbo_v3_knownS | 10 | 0/10 | 34 % | 47/50 | 0 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | pbo_v3_sparse | 10 | 0/10 | 30 % | 47/50 | 1 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | sim_design_composite_v3 | 10 | 0/10 | 40 % | 47/50 | 0 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0/10 | 78 % | 47/50 | 0 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0/10 | 62 % | 47/50 | 0 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | bope | 10 | 2/10 | 88 % | 15/20 | – | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | bope_then_pick | 10 | 0/10 | 87 % | 15/20 | 0 % | 10 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 48 % | 15/20 | 0 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | ours_v3 | 10 | 0/10 | 64 % | 15/20 | 5 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | ours_v3_knownS | 10 | 0/10 | 76 % | 15/20 | 0 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | ours_v3_sparse | 10 | 0/10 | 76 % | 15/20 | 1 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 56 % | 15/20 | 0 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | pbo_v3 | 10 | 0/10 | 68 % | 15/20 | 4 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | pbo_v3_knownS | 10 | 0/10 | 56 % | 15/20 | 2 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | pbo_v3_sparse | 10 | 0/10 | 42 % | 15/20 | 2 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | sim_design_composite_v3 | 10 | 0/10 | 72 % | 15/20 | 3 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0/10 | 72 % | 15/20 | 0 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0/10 | 73 % | 15/20 | 0 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | bope | 10 | 3/10 | 89 % | 7/10 | – | 10 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | bope_then_pick | 10 | 0/10 | 62 % | 7/10 | 4 % | 10 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 48 % | 7/10 | 0 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | ours_v3 | 10 | 0/10 | 58 % | 7/10 | 2 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | ours_v3_knownS | 10 | 0/10 | 67 % | 7/10 | 0 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | ours_v3_sparse | 10 | 0/10 | 62 % | 7/10 | 2 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 50 % | 7/10 | 0 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | pbo_v3 | 10 | 0/10 | 52 % | 7/10 | 4 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | pbo_v3_knownS | 10 | 0/10 | 62 % | 7/10 | 3 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | pbo_v3_sparse | 10 | 0/10 | 53 % | 7/10 | 4 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | sim_design_composite_v3 | 10 | 0/10 | 55 % | 7/10 | 3 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0/10 | 67 % | 7/10 | 0 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0/10 | 69 % | 7/10 | 1 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | bope | 10 | 3/10 | 87 % | 0/7 | – | 30 % | 10 % |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | bope_then_pick | 10 | 0/10 | 37 % | 0/7 | 2 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 47 % | 0/7 | 0 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v3 | 10 | 0/10 | 60 % | 0/7 | 5 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v3_knownS | 10 | 0/10 | 60 % | 0/7 | 2 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v3_sparse | 10 | 0/10 | 70 % | 0/7 | 2 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 43 % | 0/7 | 0 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_v3 | 10 | 0/10 | 47 % | 0/7 | 6 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0/10 | 53 % | 0/7 | 5 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_v3_sparse | 10 | 0/10 | 50 % | 0/7 | 5 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | sim_design_composite_v3 | 10 | 0/10 | 53 % | 0/7 | 7 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0/10 | 63 % | 0/7 | 2 % | 0 % | 0 % |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0/10 | 54 % | 0/7 | 5 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | bope | 10 | 0/10 | 75 % | 16/50 | – | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | bope_then_pick | 10 | 0/10 | 61 % | 16/50 | 0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 24 % | 16/50 | 0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | ours_v3 | 10 | 0/10 | 50 % | 16/50 | 0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | ours_v3_knownS | 10 | 0/10 | 78 % | 16/50 | 0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | ours_v3_sparse | 10 | 0/10 | 76 % | 16/50 | 0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 21 % | 16/50 | 0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | pbo_v3 | 10 | 0/10 | 35 % | 16/50 | 1 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | pbo_v3_knownS | 10 | 0/10 | 30 % | 16/50 | 0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | pbo_v3_sparse | 10 | 0/10 | 22 % | 16/50 | 1 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | sim_design_composite_v3 | 10 | 0/10 | 34 % | 16/50 | 3 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0/10 | 61 % | 16/50 | 1 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0/10 | 66 % | 16/50 | 1 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | bope | 10 | 0/10 | 65 % | 6/10 | – | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | bope_then_pick | 10 | 0/10 | 50 % | 6/10 | 0 % | 10 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 49 % | 6/10 | 0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | ours_v3 | 10 | 0/10 | 49 % | 6/10 | 1 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | ours_v3_knownS | 10 | 0/10 | 58 % | 6/10 | 0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | ours_v3_sparse | 10 | 0/10 | 56 % | 6/10 | 0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 53 % | 6/10 | 0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | pbo_v3 | 10 | 0/10 | 56 % | 6/10 | 4 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | pbo_v3_knownS | 10 | 0/10 | 50 % | 6/10 | 5 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | pbo_v3_sparse | 10 | 0/10 | 60 % | 6/10 | 4 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | sim_design_composite_v3 | 10 | 0/10 | 49 % | 6/10 | 2 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0/10 | 58 % | 6/10 | 2 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0/10 | 50 % | 6/10 | 2 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | bope | 10 | 9/10 | 90 % | 47/50 | – | 60 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | bope_then_pick | 10 | 2/10 | 69 % | 47/50 | 14 % | 20 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 29 % | 47/50 | 0 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | ours_v3 | 10 | 0/10 | 62 % | 47/50 | 4 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | ours_v3_knownS | 10 | 0/10 | 83 % | 47/50 | 0 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | ours_v3_sparse | 10 | 0/10 | 80 % | 47/50 | 1 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 25 % | 47/50 | 0 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | pbo_v3 | 10 | 0/10 | 35 % | 47/50 | 1 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | pbo_v3_knownS | 10 | 0/10 | 31 % | 47/50 | 0 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | pbo_v3_sparse | 10 | 0/10 | 25 % | 47/50 | 1 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | sim_design_composite_v3 | 10 | 0/10 | 46 % | 47/50 | 1 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0/10 | 92 % | 47/50 | 0 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0/10 | 88 % | 47/50 | 0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | bope | 10 | 0/10 | 33 % | 0/3 | – | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | bope_then_pick | 10 | 0/10 | 17 % | 0/3 | 0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 0 % | 0/3 | 0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v3 | 10 | 0/10 | 0 % | 0/3 | 0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v3_knownS | 10 | 0/10 | 0 % | 0/3 | 0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v3_sparse | 10 | 0/10 | 20 % | 0/3 | 2 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 0 % | 0/3 | 1 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v3 | 10 | 0/10 | 0 % | 0/3 | 5 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0/10 | 0 % | 0/3 | 5 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v3_sparse | 10 | 0/10 | 3 % | 0/3 | 5 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v3 | 10 | 0/10 | 0 % | 0/3 | 3 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0/10 | 0 % | 0/3 | 3 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0/10 | 0 % | 0/3 | 2 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | bope | 10 | 8/10 | 98 % | 17/20 | – | 50 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | bope_then_pick | 10 | 0/10 | 76 % | 17/20 | 11 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 54 % | 17/20 | 0 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | ours_v3 | 10 | 0/10 | 74 % | 17/20 | 7 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | ours_v3_knownS | 10 | 0/10 | 85 % | 17/20 | 0 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | ours_v3_sparse | 10 | 0/10 | 83 % | 17/20 | 5 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 60 % | 17/20 | 0 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | pbo_v3 | 10 | 0/10 | 61 % | 17/20 | 4 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | pbo_v3_knownS | 10 | 0/10 | 69 % | 17/20 | 3 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | pbo_v3_sparse | 10 | 0/10 | 46 % | 17/20 | 1 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | sim_design_composite_v3 | 10 | 0/10 | 62 % | 17/20 | 1 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0/10 | 86 % | 17/20 | 0 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0/10 | 73 % | 17/20 | 1 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | bope | 10 | 7/10 | 87 % | 7/10 | – | 50 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | bope_then_pick | 10 | 0/10 | 68 % | 7/10 | 9 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 53 % | 7/10 | 0 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | ours_v3 | 10 | 0/10 | 57 % | 7/10 | 7 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | ours_v3_knownS | 10 | 0/10 | 68 % | 7/10 | 1 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | ours_v3_sparse | 10 | 0/10 | 64 % | 7/10 | 2 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 60 % | 7/10 | 0 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | pbo_v3 | 10 | 0/10 | 57 % | 7/10 | 4 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | pbo_v3_knownS | 10 | 0/10 | 58 % | 7/10 | 5 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | pbo_v3_sparse | 10 | 0/10 | 48 % | 7/10 | 3 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | sim_design_composite_v3 | 10 | 0/10 | 57 % | 7/10 | 1 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0/10 | 70 % | 7/10 | 0 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0/10 | 70 % | 7/10 | 2 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | bope | 10 | 8/10 | 96 % | 2/5 | – | 70 % | 10 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | bope_then_pick | 10 | 0/10 | 40 % | 2/5 | 4 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 38 % | 2/5 | 0 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v3 | 10 | 0/10 | 38 % | 2/5 | 4 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v3_knownS | 10 | 0/10 | 40 % | 2/5 | 4 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v3_sparse | 10 | 0/10 | 48 % | 2/5 | 3 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 38 % | 2/5 | 0 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v3 | 10 | 0/10 | 38 % | 2/5 | 6 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0/10 | 40 % | 2/5 | 6 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v3_sparse | 10 | 0/10 | 36 % | 2/5 | 4 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v3 | 10 | 0/10 | 36 % | 2/5 | 2 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0/10 | 34 % | 2/5 | 2 % | 0 % | 0 % |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0/10 | 40 % | 2/5 | 3 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | bope | 10 | 0/10 | 62 % | 5/20 | – | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | bope_then_pick | 10 | 0/10 | 46 % | 5/20 | 0 % | 10 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 55 % | 5/20 | 0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | ours_v3 | 10 | 0/10 | 60 % | 5/20 | 0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | ours_v3_knownS | 10 | 0/10 | 57 % | 5/20 | 0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | ours_v3_sparse | 10 | 0/10 | 68 % | 5/20 | 0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 46 % | 5/20 | 0 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | pbo_v3 | 10 | 0/10 | 62 % | 5/20 | 4 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | pbo_v3_knownS | 10 | 0/10 | 66 % | 5/20 | 3 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | pbo_v3_sparse | 10 | 0/10 | 36 % | 5/20 | 1 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | sim_design_composite_v3 | 10 | 0/10 | 60 % | 5/20 | 3 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0/10 | 60 % | 5/20 | 2 % | 0 % | 0 % |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0/10 | 60 % | 5/20 | 3 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | bope | 10 | 0/10 | 86 % | 41/50 | – | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | bope_then_pick | 10 | 0/10 | 80 % | 41/50 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 20 % | 41/50 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | ours_v3 | 10 | 0/10 | 49 % | 41/50 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | ours_v3_knownS | 10 | 0/10 | 85 % | 41/50 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | ours_v3_sparse | 10 | 0/10 | 77 % | 41/50 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 28 % | 41/50 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | pbo_v3 | 10 | 0/10 | 33 % | 41/50 | 1 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | pbo_v3_knownS | 10 | 0/10 | 31 % | 41/50 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | pbo_v3_sparse | 10 | 0/10 | 24 % | 41/50 | 1 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | sim_design_composite_v3 | 10 | 0/10 | 36 % | 41/50 | 1 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0/10 | 85 % | 41/50 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0/10 | 61 % | 41/50 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | bope | 10 | 0/10 | 84 % | 15/20 | – | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | bope_then_pick | 10 | 0/10 | 79 % | 15/20 | 0 % | 10 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 42 % | 15/20 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v3 | 10 | 0/10 | 63 % | 15/20 | 1 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v3_knownS | 10 | 0/10 | 78 % | 15/20 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v3_sparse | 10 | 0/10 | 74 % | 15/20 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 46 % | 15/20 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | pbo_v3 | 10 | 0/10 | 62 % | 15/20 | 4 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | pbo_v3_knownS | 10 | 0/10 | 70 % | 15/20 | 3 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | pbo_v3_sparse | 10 | 0/10 | 32 % | 15/20 | 1 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v3 | 10 | 0/10 | 60 % | 15/20 | 1 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0/10 | 74 % | 15/20 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0/10 | 65 % | 15/20 | 1 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | bope | 10 | 0/10 | 80 % | 7/10 | – | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | bope_then_pick | 10 | 0/10 | 65 % | 7/10 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 51 % | 7/10 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v3 | 10 | 0/10 | 60 % | 7/10 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v3_knownS | 10 | 0/10 | 62 % | 7/10 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v3_sparse | 10 | 0/10 | 63 % | 7/10 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 55 % | 7/10 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | pbo_v3 | 10 | 0/10 | 60 % | 7/10 | 4 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | pbo_v3_knownS | 10 | 0/10 | 54 % | 7/10 | 5 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | pbo_v3_sparse | 10 | 0/10 | 45 % | 7/10 | 3 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v3 | 10 | 0/10 | 55 % | 7/10 | 2 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0/10 | 64 % | 7/10 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0/10 | 64 % | 7/10 | 3 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | bope | 10 | 0/10 | 81 % | 2/7 | – | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | bope_then_pick | 10 | 0/10 | 51 % | 2/7 | 0 % | 10 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 36 % | 2/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v3 | 10 | 0/10 | 31 % | 2/7 | 1 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v3_knownS | 10 | 0/10 | 36 % | 2/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v3_sparse | 10 | 0/10 | 49 % | 2/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 33 % | 2/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v3 | 10 | 0/10 | 46 % | 2/7 | 5 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0/10 | 34 % | 2/7 | 8 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v3_sparse | 10 | 0/10 | 39 % | 2/7 | 4 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v3 | 10 | 0/10 | 37 % | 2/7 | 2 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0/10 | 36 % | 2/7 | 0 % | 0 % | 0 % |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0/10 | 36 % | 2/7 | 2 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | bope | 10 | 1/10 | 92 % | 39/50 | – | 10 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | bope_then_pick | 10 | 0/10 | 75 % | 39/50 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 27 % | 39/50 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | ours_v3 | 10 | 0/10 | 60 % | 39/50 | 1 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | ours_v3_knownS | 10 | 0/10 | 89 % | 39/50 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | ours_v3_sparse | 10 | 0/10 | 83 % | 39/50 | 2 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 27 % | 39/50 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | pbo_v3 | 10 | 0/10 | 31 % | 39/50 | 1 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | pbo_v3_knownS | 10 | 0/10 | 29 % | 39/50 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | pbo_v3_sparse | 10 | 0/10 | 28 % | 39/50 | 1 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | sim_design_composite_v3 | 10 | 0/10 | 44 % | 39/50 | 2 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0/10 | 86 % | 39/50 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0/10 | 71 % | 39/50 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | bope | 10 | 4/10 | 86 % | 14/20 | – | 30 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | bope_then_pick | 10 | 1/10 | 78 % | 14/20 | 8 % | 10 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 46 % | 14/20 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | ours_v3 | 10 | 0/10 | 70 % | 14/20 | 3 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | ours_v3_knownS | 10 | 0/10 | 75 % | 14/20 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | ours_v3_sparse | 10 | 0/10 | 75 % | 14/20 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 46 % | 14/20 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | pbo_v3 | 10 | 0/10 | 62 % | 14/20 | 3 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | pbo_v3_knownS | 10 | 0/10 | 74 % | 14/20 | 2 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | pbo_v3_sparse | 10 | 0/10 | 36 % | 14/20 | 2 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | sim_design_composite_v3 | 10 | 0/10 | 68 % | 14/20 | 2 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0/10 | 76 % | 14/20 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0/10 | 63 % | 14/20 | 1 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | bope | 10 | 1/10 | 87 % | 6/10 | – | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | bope_then_pick | 10 | 0/10 | 73 % | 6/10 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 47 % | 6/10 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | ours_v3 | 10 | 0/10 | 54 % | 6/10 | 2 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | ours_v3_knownS | 10 | 0/10 | 61 % | 6/10 | 1 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | ours_v3_sparse | 10 | 0/10 | 61 % | 6/10 | 1 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 43 % | 6/10 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | pbo_v3 | 10 | 0/10 | 58 % | 6/10 | 4 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | pbo_v3_knownS | 10 | 0/10 | 62 % | 6/10 | 5 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | pbo_v3_sparse | 10 | 0/10 | 46 % | 6/10 | 7 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | sim_design_composite_v3 | 10 | 0/10 | 49 % | 6/10 | 2 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0/10 | 57 % | 6/10 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0/10 | 57 % | 6/10 | 1 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | bope | 10 | 0/10 | 78 % | 3/6 | – | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | bope_then_pick | 10 | 0/10 | 67 % | 3/6 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v2_beta1 | 10 | 0/10 | 47 % | 3/6 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v3 | 10 | 0/10 | 43 % | 3/6 | 7 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v3_knownS | 10 | 0/10 | 50 % | 3/6 | 4 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v3_sparse | 10 | 0/10 | 53 % | 3/6 | 2 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v2_beta1 | 10 | 0/10 | 45 % | 3/6 | 0 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v3 | 10 | 0/10 | 43 % | 3/6 | 5 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0/10 | 48 % | 3/6 | 6 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | pbo_v3_sparse | 10 | 0/10 | 47 % | 3/6 | 4 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v3 | 10 | 0/10 | 43 % | 3/6 | 7 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0/10 | 50 % | 3/6 | 1 % | 0 % | 0 % |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | sim_design_composite_v3_sparse | 10 | 0/10 | 48 % | 3/6 | 6 % | 0 % | 0 % |

**Methods sharing a prefix of identical comparisons (same seed); expected when they share a code path and schedule**

| task | method 1 | method 2 | seeds | mean identical prefix (comparisons) | fully identical | identical recommendations |
| --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | bope | bope_then_pick | 10 | 50.0 | 0 | 0 |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | ours_v3 | ours_v3_knownS | 10 | 2.1 | 0 | 0 |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | ours_v3 | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 | ours_v3_knownS | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | bope | bope_then_pick | 10 | 50.0 | 0 | 0 |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | ours_v3 | ours_v3_knownS | 10 | 4.9 | 0 | 0 |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | ours_v3 | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | ours_v3_knownS | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 | pbo_v3 | pbo_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | bope | bope_then_pick | 10 | 50.0 | 0 | 1 |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v3 | ours_v3_knownS | 10 | 5.4 | 0 | 0 |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v3 | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | ours_v3_knownS | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 | pbo_v3 | pbo_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | bope | bope_then_pick | 10 | 50.0 | 0 | 0 |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | ours_v3 | ours_v3_knownS | 10 | 3.1 | 0 | 0 |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | ours_v3 | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 | ours_v3_knownS | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | bope | bope_then_pick | 10 | 50.0 | 0 | 0 |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | ours_v3 | ours_v3_knownS | 10 | 3.1 | 0 | 0 |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | ours_v3 | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 | ours_v3_knownS | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | bope | bope_then_pick | 10 | 50.0 | 0 | 0 |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | ours_v3 | ours_v3_knownS | 10 | 4.2 | 0 | 0 |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | ours_v3 | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | ours_v3_knownS | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 | pbo_v3 | pbo_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | bope | bope_then_pick | 10 | 50.0 | 0 | 0 |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v3 | ours_v3_knownS | 10 | 3.2 | 0 | 0 |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v3 | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | ours_v3_knownS | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 | pbo_v3 | pbo_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | bope | bope_then_pick | 10 | 50.0 | 0 | 0 |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | ours_v3 | ours_v3_knownS | 10 | 2.0 | 0 | 0 |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | ours_v3 | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 | ours_v3_knownS | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | bope | bope_then_pick | 10 | 50.0 | 0 | 0 |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | ours_v3 | ours_v3_knownS | 10 | 1.8 | 0 | 0 |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | ours_v3 | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | ours_v3_knownS | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 | pbo_v3 | pbo_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | bope | bope_then_pick | 10 | 50.0 | 0 | 2 |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | ours_v3 | ours_v3_knownS | 10 | 2.4 | 0 | 0 |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | ours_v3 | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 | ours_v3_knownS | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | bope | bope_then_pick | 10 | 50.0 | 0 | 0 |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v3 | ours_v3_knownS | 10 | 100.0 | 10 | 10 |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v3 | ours_v3_sparse | 10 | 2.6 | 0 | 0 |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | ours_v3_knownS | ours_v3_sparse | 10 | 2.6 | 0 | 0 |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v3 | pbo_v3_knownS | 10 | 2.0 | 0 | 0 |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v3 | pbo_v3_sparse | 10 | 1.2 | 0 | 0 |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | pbo_v3_knownS | pbo_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 | sim_design_composite_v3 | sim_design_composite_v3_knownS | 10 | 100.0 | 10 | 10 |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | bope | bope_then_pick | 10 | 50.0 | 0 | 0 |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | ours_v3 | ours_v3_knownS | 10 | 2.4 | 0 | 0 |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | ours_v3 | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 | ours_v3_knownS | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | bope | bope_then_pick | 10 | 50.0 | 0 | 0 |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | ours_v3 | ours_v3_knownS | 10 | 4.2 | 0 | 0 |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | ours_v3 | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | ours_v3_knownS | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 | pbo_v3 | pbo_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | bope | bope_then_pick | 10 | 50.0 | 0 | 0 |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v3 | ours_v3_knownS | 10 | 5.0 | 0 | 0 |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v3 | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | ours_v3_knownS | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 | pbo_v3 | pbo_v3_sparse | 10 | 1.1 | 0 | 0 |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | bope | bope_then_pick | 10 | 50.0 | 0 | 0 |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | ours_v3 | ours_v3_knownS | 10 | 2.0 | 0 | 0 |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | ours_v3 | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 | ours_v3_knownS | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | bope | bope_then_pick | 10 | 50.0 | 0 | 0 |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | ours_v3 | ours_v3_knownS | 10 | 2.2 | 0 | 0 |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | ours_v3 | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 | ours_v3_knownS | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | bope | bope_then_pick | 10 | 50.0 | 0 | 0 |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v3 | ours_v3_knownS | 10 | 2.3 | 0 | 0 |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v3 | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 | ours_v3_knownS | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | bope | bope_then_pick | 10 | 50.0 | 0 | 0 |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v3 | ours_v3_knownS | 10 | 5.2 | 0 | 0 |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v3 | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | ours_v3_knownS | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 | pbo_v3 | pbo_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | bope | bope_then_pick | 10 | 50.0 | 0 | 0 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v3 | ours_v3_knownS | 10 | 4.3 | 0 | 0 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v3 | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | ours_v3_knownS | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 | pbo_v3 | pbo_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | bope | bope_then_pick | 10 | 50.0 | 0 | 0 |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | ours_v3 | ours_v3_knownS | 10 | 2.2 | 0 | 0 |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | ours_v3 | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 | ours_v3_knownS | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | bope | bope_then_pick | 10 | 50.0 | 0 | 1 |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | ours_v3 | ours_v3_knownS | 10 | 2.4 | 0 | 0 |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | ours_v3 | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 | ours_v3_knownS | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | bope | bope_then_pick | 10 | 50.0 | 0 | 0 |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | ours_v3 | ours_v3_knownS | 10 | 5.4 | 0 | 0 |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | ours_v3 | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | ours_v3_knownS | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 | pbo_v3 | pbo_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | bope | bope_then_pick | 10 | 50.0 | 0 | 0 |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v3 | ours_v3_knownS | 10 | 5.2 | 0 | 0 |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v3 | ours_v3_sparse | 10 | 1.0 | 0 | 0 |
| RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 | ours_v3_knownS | ours_v3_sparse | 10 | 1.0 | 0 | 0 |

## F. Determinism (reruns) — PASS

- **INFO** determinism: 3/3 randomly chosen logs reproduced bit-identically with a snapshot of /pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v5_R3 (content hash 651fdb824130); candidates: 2198 of 2990 logs
- **PASS** rerun of RE35_chebyshev_bump_lam0.973_L20_0a186a__ours_v3_knownS__b100__s7.json: 182 queries and 10 checkpoint regrets bit-identical (threads 1)
- **PASS** rerun of RE42_target_then_min_bump_lam1.3_dnat_5b1ac0__sim_design_composite_v3__b100__s4.json: 149 queries and 10 checkpoint regrets bit-identical (threads 1)
- **PASS** rerun of RE42_target_then_min_bump_lam1.15_L20_cac1b6__bope_then_pick__b100__s8.json: 167 queries and 10 checkpoint regrets bit-identical (threads 1)

## G. Statistics (independent recomputation) — PASS

- **NA** no project summary given (--diff-summary FILE): the audit's tables were not diffed against the project's
- **INFO** RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100: 78 method pairs — paired differences written to the CSV only
- **INFO** RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100: 78 method pairs — paired differences written to the CSV only
- **INFO** RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100: 78 method pairs — paired differences written to the CSV only
- **INFO** RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100: 78 method pairs — paired differences written to the CSV only
- **INFO** RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100: 78 method pairs — paired differences written to the CSV only
- **INFO** RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100: 78 method pairs — paired differences written to the CSV only
- **INFO** RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100: 78 method pairs — paired differences written to the CSV only
- **INFO** RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100: 78 method pairs — paired differences written to the CSV only
- **INFO** RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100: 78 method pairs — paired differences written to the CSV only
- **INFO** RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100: 78 method pairs — paired differences written to the CSV only
- **INFO** RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100: 78 method pairs — paired differences written to the CSV only
- **INFO** RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100: 78 method pairs — paired differences written to the CSV only
- **INFO** RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100: 78 method pairs — paired differences written to the CSV only
- **INFO** RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100: 78 method pairs — paired differences written to the CSV only
- **INFO** RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100: 78 method pairs — paired differences written to the CSV only
- **INFO** RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100: 78 method pairs — paired differences written to the CSV only
- **INFO** RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100: 78 method pairs — paired differences written to the CSV only
- **INFO** RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100: 78 method pairs — paired differences written to the CSV only
- **INFO** RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100: 78 method pairs — paired differences written to the CSV only
- **INFO** RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100: 78 method pairs — paired differences written to the CSV only
- **INFO** RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100: 78 method pairs — paired differences written to the CSV only
- **INFO** RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100: 78 method pairs — paired differences written to the CSV only
- **INFO** RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100: 78 method pairs — paired differences written to the CSV only
- **INFO** statistics written to reports/v5/v5_heldout_knownS_stats.csv (one row per task × method × checkpoint, and per method pair)
- **PASS** independent statistics computed per task for 23 task(s); nothing is pooled across tasks; paired differences use the seed intersection

**RE33/chebyshev/bump[0,1,2]/lam=0.504/lift20/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.02696**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.2699 ± 0.0000 | 10.01 | 0.2699 |
| bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.2425 ± 0.0125 | 8.99 | 0.2633 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0688 ± 0.0104 | 2.55 | 0.0727 |
| ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0563 ± 0.0089 | 2.09 | 0.0601 |
| ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0147 ± 0.0049 | 0.54 | 0.0083 |
| ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0754 ± 0.0149 | 2.79 | 0.0953 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0998 ± 0.0129 | 3.70 | 0.1021 |
| pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0764 ± 0.0069 | 2.83 | 0.0730 |
| pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0656 ± 0.0046 | 2.43 | 0.0655 |
| pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1144 ± 0.0095 | 4.24 | 0.1138 |
| sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0561 ± 0.0074 | 2.08 | 0.0573 |
| sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0072 ± 0.0021 | 0.27 | 0.0051 |
| sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1293 ± 0.0234 | 4.79 | 0.1325 |

**RE33/chebyshev/bump[0,1,2]/lam=0.564/lift10/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.02696**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.2691 ± 0.0001 | 9.98 | 0.2690 |
| bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.2110 ± 0.0220 | 7.83 | 0.2274 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0237 ± 0.0072 | 0.88 | 0.0179 |
| ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0278 ± 0.0072 | 1.03 | 0.0217 |
| ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0111 ± 0.0037 | 0.41 | 0.0065 |
| ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0673 ± 0.0208 | 2.49 | 0.0590 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0326 ± 0.0058 | 1.21 | 0.0273 |
| pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0348 ± 0.0067 | 1.29 | 0.0327 |
| pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0237 ± 0.0038 | 0.88 | 0.0248 |
| pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0533 ± 0.0075 | 1.98 | 0.0562 |
| sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0256 ± 0.0069 | 0.95 | 0.0251 |
| sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0091 ± 0.0055 | 0.34 | 0.0030 |
| sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0550 ± 0.0147 | 2.04 | 0.0371 |

**RE33/chebyshev/bump[0,1,2]/lam=0.821/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.02696**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.2702 ± 0.0000 | 10.02 | 0.2702 |
| bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0838 ± 0.0260 | 3.11 | 0.0453 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0062 ± 0.0011 | 0.23 | 0.0069 |
| ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0229 ± 0.0106 | 0.85 | 0.0093 |
| ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0147 ± 0.0088 | 0.54 | 0.0062 |
| ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0859 ± 0.0175 | 3.18 | 0.0854 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0124 ± 0.0035 | 0.46 | 0.0091 |
| pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0164 ± 0.0080 | 0.61 | 0.0075 |
| pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0145 ± 0.0026 | 0.54 | 0.0127 |
| pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0126 ± 0.0031 | 0.47 | 0.0081 |
| sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0087 ± 0.0023 | 0.32 | 0.0051 |
| sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0082 ± 0.0031 | 0.30 | 0.0043 |
| sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0115 ± 0.0026 | 0.43 | 0.0109 |

**RE35/chebyshev/bump[0,1,2]/lam=0.893/lift50/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.02740**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.2692 ± 0.0213 | 9.82 | 0.2923 |
| bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.2653 ± 0.0210 | 9.68 | 0.2840 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0636 ± 0.0045 | 2.32 | 0.0673 |
| ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0877 ± 0.0065 | 3.20 | 0.0849 |
| ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0113 ± 0.0026 | 0.41 | 0.0082 |
| ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1177 ± 0.0268 | 4.30 | 0.0837 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1565 ± 0.0081 | 5.71 | 0.1543 |
| pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1349 ± 0.0106 | 4.92 | 0.1258 |
| pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1252 ± 0.0114 | 4.57 | 0.1150 |
| pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1934 ± 0.0135 | 7.06 | 0.1959 |
| sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0829 ± 0.0086 | 3.02 | 0.0775 |
| sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0108 ± 0.0034 | 0.39 | 0.0067 |
| sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0951 ± 0.0123 | 3.47 | 0.0910 |

**RE35/chebyshev/bump[0,1,2]/lam=0.973/lift20/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.02740**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.2700 ± 0.0252 | 9.85 | 0.2972 |
| bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.2584 ± 0.0197 | 9.43 | 0.2850 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0452 ± 0.0062 | 1.65 | 0.0452 |
| ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0451 ± 0.0072 | 1.65 | 0.0448 |
| ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0084 ± 0.0019 | 0.31 | 0.0063 |
| ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0617 ± 0.0131 | 2.25 | 0.0448 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0508 ± 0.0075 | 1.85 | 0.0474 |
| pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0414 ± 0.0061 | 1.51 | 0.0387 |
| pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0368 ± 0.0072 | 1.34 | 0.0374 |
| pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0732 ± 0.0119 | 2.67 | 0.0641 |
| sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0461 ± 0.0080 | 1.68 | 0.0440 |
| sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0125 ± 0.0046 | 0.46 | 0.0077 |
| sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0414 ± 0.0049 | 1.51 | 0.0419 |

**RE35/chebyshev/bump[0,1,2]/lam=0.996/lift10/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.02740**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.2974 ± 0.0028 | 10.85 | 0.2991 |
| bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1996 ± 0.0297 | 7.29 | 0.2353 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0423 ± 0.0033 | 1.54 | 0.0412 |
| ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0204 ± 0.0043 | 0.74 | 0.0171 |
| ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0078 ± 0.0014 | 0.28 | 0.0073 |
| ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0430 ± 0.0077 | 1.57 | 0.0399 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0172 ± 0.0049 | 0.63 | 0.0134 |
| pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0230 ± 0.0035 | 0.84 | 0.0238 |
| pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0170 ± 0.0041 | 0.62 | 0.0143 |
| pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0404 ± 0.0076 | 1.48 | 0.0381 |
| sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0295 ± 0.0050 | 1.08 | 0.0272 |
| sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0111 ± 0.0039 | 0.40 | 0.0052 |
| sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0276 ± 0.0088 | 1.01 | 0.0125 |

**RE35/chebyshev/bump[0,1,2]/lam=1.09/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.02740**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.2936 ± 0.0011 | 10.71 | 0.2948 |
| bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1608 ± 0.0304 | 5.87 | 0.1233 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0207 ± 0.0013 | 0.75 | 0.0202 |
| ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0248 ± 0.0047 | 0.91 | 0.0200 |
| ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0136 ± 0.0015 | 0.50 | 0.0153 |
| ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0398 ± 0.0047 | 1.45 | 0.0474 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0227 ± 0.0031 | 0.83 | 0.0205 |
| pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0273 ± 0.0046 | 1.00 | 0.0228 |
| pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0151 ± 0.0019 | 0.55 | 0.0182 |
| pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0304 ± 0.0077 | 1.11 | 0.0219 |
| sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0291 ± 0.0062 | 1.06 | 0.0198 |
| sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0219 ± 0.0055 | 0.80 | 0.0167 |
| sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0379 ± 0.0101 | 1.38 | 0.0266 |

**RE61/chebyshev/bump[0,1,2]/lam=1.79/lift50/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.00940**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1621 ± 0.0178 | 17.24 | 0.1702 |
| bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0947 ± 0.0178 | 10.07 | 0.0931 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0254 ± 0.0030 | 2.70 | 0.0226 |
| ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0194 ± 0.0025 | 2.06 | 0.0179 |
| ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0042 ± 0.0007 | 0.44 | 0.0041 |
| ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0761 ± 0.0196 | 8.09 | 0.0558 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0433 ± 0.0024 | 4.61 | 0.0409 |
| pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0390 ± 0.0019 | 4.15 | 0.0374 |
| pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0319 ± 0.0024 | 3.40 | 0.0348 |
| pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0550 ± 0.0042 | 5.85 | 0.0512 |
| sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0315 ± 0.0016 | 3.35 | 0.0295 |
| sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0059 ± 0.0011 | 0.62 | 0.0047 |
| sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0334 ± 0.0059 | 3.55 | 0.0310 |

**RE61/chebyshev/bump[0,1,2]/lam=1.86/lift10/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.00940**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1154 ± 0.0145 | 12.28 | 0.0979 |
| bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0756 ± 0.0130 | 8.04 | 0.0622 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0095 ± 0.0020 | 1.01 | 0.0070 |
| ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0088 ± 0.0020 | 0.94 | 0.0088 |
| ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0036 ± 0.0012 | 0.38 | 0.0017 |
| ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0164 ± 0.0040 | 1.74 | 0.0157 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0076 ± 0.0021 | 0.81 | 0.0065 |
| pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0061 ± 0.0012 | 0.65 | 0.0051 |
| pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0080 ± 0.0018 | 0.86 | 0.0071 |
| pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0116 ± 0.0046 | 1.23 | 0.0051 |
| sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0078 ± 0.0017 | 0.83 | 0.0058 |
| sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0035 ± 0.0017 | 0.37 | 0.0018 |
| sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0113 ± 0.0029 | 1.21 | 0.0084 |

**RE34/chebyshev/bump[0,1,2]/lam=2.72/lift50/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.03279**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.4759 ± 0.0710 | 14.52 | 0.3485 |
| bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.4360 ± 0.0900 | 13.30 | 0.3359 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1631 ± 0.0111 | 4.97 | 0.1622 |
| ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1466 ± 0.0094 | 4.47 | 0.1459 |
| ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0201 ± 0.0065 | 0.61 | 0.0104 |
| ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.2004 ± 0.0566 | 6.11 | 0.1625 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.2762 ± 0.0118 | 8.42 | 0.2933 |
| pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.2349 ± 0.0127 | 7.17 | 0.2444 |
| pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.2087 ± 0.0111 | 6.37 | 0.2007 |
| pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.2601 ± 0.0101 | 7.93 | 0.2542 |
| sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1459 ± 0.0130 | 4.45 | 0.1589 |
| sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0163 ± 0.0047 | 0.50 | 0.0121 |
| sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1260 ± 0.0252 | 3.84 | 0.1518 |

**RE61/chebyshev/bump[0,1,2]/lam=2.76/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.00940**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0940 ± 0.0093 | 10.00 | 0.0911 |
| bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0747 ± 0.0168 | 7.95 | 0.0692 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0006 ± 0.0002 | 0.06 | 0.0003 |
| ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0017 ± 0.0003 | 0.18 | 0.0020 |
| ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0017 ± 0.0003 | 0.18 | 0.0020 |
| ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0175 ± 0.0043 | 1.86 | 0.0273 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0007 ± 0.0002 | 0.08 | 0.0007 |
| pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0006 ± 0.0001 | 0.06 | 0.0005 |
| pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0011 ± 0.0005 | 0.11 | 0.0003 |
| pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0038 ± 0.0028 | 0.40 | 0.0004 |
| sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0009 ± 0.0002 | 0.10 | 0.0007 |
| sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0009 ± 0.0002 | 0.10 | 0.0007 |
| sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0012 ± 0.0006 | 0.13 | 0.0007 |

**RE34/chebyshev/bump[0,1,2]/lam=2.8/lift20/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.03279**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.4426 ± 0.0728 | 13.50 | 0.3289 |
| bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.3336 ± 0.0536 | 10.18 | 0.3347 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1249 ± 0.0132 | 3.81 | 0.1165 |
| ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0579 ± 0.0083 | 1.76 | 0.0611 |
| ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0051 ± 0.0018 | 0.16 | 0.0021 |
| ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1623 ± 0.0327 | 4.95 | 0.1967 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1150 ± 0.0129 | 3.51 | 0.0993 |
| pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0817 ± 0.0111 | 2.49 | 0.0815 |
| pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0904 ± 0.0150 | 2.76 | 0.1088 |
| pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1281 ± 0.0147 | 3.91 | 0.1223 |
| sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0788 ± 0.0109 | 2.40 | 0.0723 |
| sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0149 ± 0.0100 | 0.46 | 0.0046 |
| sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0712 ± 0.0191 | 2.17 | 0.0633 |

**RE34/chebyshev/bump[0,1,2]/lam=2.99/lift10/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.03279**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.3574 ± 0.0619 | 10.90 | 0.3272 |
| bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.2881 ± 0.0654 | 8.79 | 0.2293 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0594 ± 0.0109 | 1.81 | 0.0690 |
| ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0440 ± 0.0108 | 1.34 | 0.0352 |
| ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0122 ± 0.0069 | 0.37 | 0.0052 |
| ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0769 ± 0.0210 | 2.34 | 0.0795 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0360 ± 0.0103 | 1.10 | 0.0332 |
| pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0242 ± 0.0082 | 0.74 | 0.0189 |
| pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0263 ± 0.0069 | 0.80 | 0.0237 |
| pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0773 ± 0.0204 | 2.36 | 0.0635 |
| sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0486 ± 0.0125 | 1.48 | 0.0395 |
| sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0082 ± 0.0026 | 0.25 | 0.0054 |
| sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0339 ± 0.0136 | 1.03 | 0.0111 |

**RE34/chebyshev/bump[0,1,2]/lam=3.28/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.03279**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.3307 ± 0.0036 | 10.09 | 0.3270 |
| bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1679 ± 0.0248 | 5.12 | 0.1355 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0091 ± 0.0057 | 0.28 | 0.0032 |
| ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0043 ± 0.0008 | 0.13 | 0.0038 |
| ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0035 ± 0.0010 | 0.11 | 0.0028 |
| ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0855 ± 0.0237 | 2.61 | 0.1021 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0033 ± 0.0007 | 0.10 | 0.0028 |
| pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0039 ± 0.0011 | 0.12 | 0.0025 |
| pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0043 ± 0.0015 | 0.13 | 0.0022 |
| pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0050 ± 0.0017 | 0.15 | 0.0030 |
| sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0064 ± 0.0027 | 0.19 | 0.0038 |
| sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0069 ± 0.0019 | 0.21 | 0.0052 |
| sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0395 ± 0.0151 | 1.21 | 0.0171 |

**RE61/chebyshev/bump[0,1,2]/lam=4.09/lift20/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.00940**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.2614 ± 0.0424 | 27.80 | 0.2615 |
| bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1359 ± 0.0222 | 14.46 | 0.1162 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0153 ± 0.0029 | 1.63 | 0.0119 |
| ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0188 ± 0.0031 | 2.00 | 0.0187 |
| ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0038 ± 0.0006 | 0.41 | 0.0030 |
| ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0195 ± 0.0076 | 2.08 | 0.0085 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0175 ± 0.0031 | 1.87 | 0.0147 |
| pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0142 ± 0.0026 | 1.51 | 0.0110 |
| pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0134 ± 0.0023 | 1.43 | 0.0128 |
| pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0231 ± 0.0024 | 2.45 | 0.0239 |
| sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0174 ± 0.0030 | 1.85 | 0.0194 |
| sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0060 ± 0.0013 | 0.63 | 0.0056 |
| sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0079 ± 0.0014 | 0.84 | 0.0074 |

**RE41/chebyshev/bump[0,1,2]/lam=4.15/lift50/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.01254**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1877 ± 0.0385 | 14.96 | 0.1512 |
| bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1397 ± 0.0235 | 11.13 | 0.1172 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0818 ± 0.0020 | 6.52 | 0.0813 |
| ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0566 ± 0.0026 | 4.51 | 0.0587 |
| ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0037 ± 0.0013 | 0.30 | 0.0020 |
| ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0706 ± 0.0137 | 5.63 | 0.0653 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0778 ± 0.0028 | 6.20 | 0.0784 |
| pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0789 ± 0.0038 | 6.29 | 0.0803 |
| pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0681 ± 0.0027 | 5.43 | 0.0657 |
| pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0915 ± 0.0067 | 7.30 | 0.0864 |
| sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0701 ± 0.0035 | 5.59 | 0.0695 |
| sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0048 ± 0.0013 | 0.38 | 0.0030 |
| sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0269 ± 0.0092 | 2.14 | 0.0132 |

**RE41/chebyshev/bump[0,1,2]/lam=4.24/lift20/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.01254**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.2392 ± 0.0367 | 19.06 | 0.2193 |
| bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1777 ± 0.0282 | 14.17 | 0.1636 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0561 ± 0.0044 | 4.47 | 0.0556 |
| ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0317 ± 0.0051 | 2.52 | 0.0231 |
| ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0020 ± 0.0004 | 0.16 | 0.0018 |
| ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0449 ± 0.0185 | 3.58 | 0.0177 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0512 ± 0.0044 | 4.08 | 0.0534 |
| pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0413 ± 0.0039 | 3.29 | 0.0421 |
| pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0291 ± 0.0057 | 2.32 | 0.0234 |
| pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0608 ± 0.0055 | 4.85 | 0.0565 |
| sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0420 ± 0.0052 | 3.35 | 0.0450 |
| sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0112 ± 0.0053 | 0.89 | 0.0047 |
| sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0157 ± 0.0028 | 1.25 | 0.0129 |

**RE41/chebyshev/bump[0,1,2]/lam=4.31/lift10/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.01254**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.2520 ± 0.0343 | 20.09 | 0.2552 |
| bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1511 ± 0.0201 | 12.04 | 0.1225 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0195 ± 0.0038 | 1.56 | 0.0197 |
| ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0087 ± 0.0016 | 0.70 | 0.0104 |
| ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0025 ± 0.0007 | 0.20 | 0.0014 |
| ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0350 ± 0.0157 | 2.79 | 0.0128 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0184 ± 0.0044 | 1.46 | 0.0176 |
| pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0150 ± 0.0047 | 1.20 | 0.0094 |
| pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0200 ± 0.0050 | 1.59 | 0.0146 |
| pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0319 ± 0.0072 | 2.54 | 0.0305 |
| sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0144 ± 0.0048 | 1.15 | 0.0123 |
| sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0028 ± 0.0010 | 0.23 | 0.0020 |
| sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0048 ± 0.0021 | 0.39 | 0.0013 |

**RE41/chebyshev/bump[0,1,2]/lam=5.2/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.01254**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1174 ± 0.0061 | 9.36 | 0.1133 |
| bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0796 ± 0.0139 | 6.35 | 0.0679 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0156 ± 0.0043 | 1.24 | 0.0100 |
| ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0067 ± 0.0016 | 0.54 | 0.0054 |
| ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0064 ± 0.0018 | 0.51 | 0.0044 |
| ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0371 ± 0.0100 | 2.95 | 0.0380 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0108 ± 0.0030 | 0.86 | 0.0074 |
| pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0066 ± 0.0010 | 0.53 | 0.0067 |
| pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0063 ± 0.0008 | 0.50 | 0.0058 |
| pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0155 ± 0.0048 | 1.24 | 0.0092 |
| sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0099 ± 0.0026 | 0.79 | 0.0071 |
| sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0037 ± 0.0004 | 0.30 | 0.0036 |
| sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0095 ± 0.0025 | 0.75 | 0.0080 |

**RE42/target_then_min/bump[0,1,2]/lam=1.13/lift50/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.11597**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 4.2593 ± 0.3324 | 36.73 | 3.9113 |
| bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 3.3698 ± 0.2799 | 29.06 | 3.6926 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.6909 ± 0.0789 | 5.96 | 0.6988 |
| ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.5689 ± 0.0599 | 4.91 | 0.5560 |
| ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1597 ± 0.0112 | 1.38 | 0.1470 |
| ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 1.3663 ± 0.3535 | 11.78 | 0.7992 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.8648 ± 0.0434 | 7.46 | 0.8730 |
| pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.8165 ± 0.0533 | 7.04 | 0.8688 |
| pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.7985 ± 0.0309 | 6.89 | 0.7895 |
| pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.9788 ± 0.0313 | 8.44 | 0.9688 |
| sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.6329 ± 0.0941 | 5.46 | 0.6415 |
| sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1571 ± 0.0106 | 1.35 | 0.1544 |
| sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.5488 ± 0.2369 | 4.73 | 0.1933 |

**RE42/target_then_min/bump[0,1,2]/lam=1.15/lift20/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.11597**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 4.4033 ± 0.5203 | 37.97 | 4.7157 |
| bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 3.5133 ± 0.4678 | 30.29 | 3.5366 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.3643 ± 0.0345 | 3.14 | 0.3667 |
| ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.2689 ± 0.0487 | 2.32 | 0.2679 |
| ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1156 ± 0.0147 | 1.00 | 0.1166 |
| ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.6782 ± 0.3098 | 5.85 | 0.2844 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.3680 ± 0.0292 | 3.17 | 0.3784 |
| pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.3333 ± 0.0677 | 2.87 | 0.2408 |
| pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.2961 ± 0.0437 | 2.55 | 0.2722 |
| pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.5513 ± 0.0607 | 4.75 | 0.5231 |
| sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.2550 ± 0.0705 | 2.20 | 0.1652 |
| sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1303 ± 0.0141 | 1.12 | 0.1295 |
| sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.2759 ± 0.0610 | 2.38 | 0.2285 |

**RE42/target_then_min/bump[0,1,2]/lam=1.17/lift10/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.11597**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 3.0205 ± 0.3982 | 26.05 | 3.3397 |
| bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 3.1132 ± 0.5363 | 26.84 | 3.2634 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1753 ± 0.0247 | 1.51 | 0.2004 |
| ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.6729 ± 0.5309 | 5.80 | 0.1448 |
| ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0398 ± 0.0103 | 0.34 | 0.0341 |
| ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.2483 ± 0.0601 | 2.14 | 0.1766 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1951 ± 0.0227 | 1.68 | 0.1921 |
| pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1403 ± 0.0174 | 1.21 | 0.1469 |
| pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1389 ± 0.0354 | 1.20 | 0.1072 |
| pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.2328 ± 0.0531 | 2.01 | 0.1730 |
| sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1820 ± 0.0598 | 1.57 | 0.1308 |
| sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0593 ± 0.0139 | 0.51 | 0.0405 |
| sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1015 ± 0.0144 | 0.88 | 0.1040 |

**RE42/target_then_min/bump[0,1,2]/lam=1.3/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.11597**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 3.3953 ± 0.5748 | 29.28 | 3.9974 |
| bope_then_pick | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 2.6161 ± 0.4403 | 22.56 | 2.7324 |
| ours_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0373 ± 0.0110 | 0.32 | 0.0178 |
| ours_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0418 ± 0.0106 | 0.36 | 0.0289 |
| ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0200 ± 0.0041 | 0.17 | 0.0191 |
| ours_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.5328 ± 0.3584 | 4.59 | 0.0650 |
| pbo_v2_beta1 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0599 ± 0.0097 | 0.52 | 0.0714 |
| pbo_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0329 ± 0.0062 | 0.28 | 0.0350 |
| pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0338 ± 0.0074 | 0.29 | 0.0284 |
| pbo_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0688 ± 0.0134 | 0.59 | 0.0822 |
| sim_design_composite_v3 | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0472 ± 0.0160 | 0.41 | 0.0251 |
| sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0165 ± 0.0048 | 0.14 | 0.0099 |
| sim_design_composite_v3_sparse | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1607 ± 0.0742 | 1.39 | 0.0235 |

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
