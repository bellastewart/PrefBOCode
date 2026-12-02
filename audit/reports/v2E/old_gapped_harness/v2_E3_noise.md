# Audit report — /pscratch/sd/i/istewart/prefbo_runs/v2_E3_noise

Generated 2026-11-30 14:17 by `audit/audit.py` (audit seed 20261130). Logs: 600 runs, 6 task(s). Code dir: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521`. Wall time 74 s.

## Verdict: **FAIL**

| check | status | FAIL | WARN | not checkable |
| --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | FAIL | 1248 | 19 | 1 |
| B. Simulated human (calibration, orientation, dependence, query quality) | FAIL | 23 | 13 | 0 |
| C. Information access and budgets | WARN | 0 | 6 | 1 |
| D. Completeness, balance, mixtures | WARN | 0 | 4 | 2 |
| E. Model health | WARN | 0 | 15 | 3 |
| F. Determinism (reruns) | PASS | 0 | 0 | 0 |
| G. Statistics (independent recomputation) | WARN | 0 | 1 | 1 |
| H. Metamorphic tests on the code | NA | 0 | 0 | 1 |

## All FAIL findings

- **A** RE33/chebyshev/bump/lam=1/native/err=0.2/b120: logged c_a differs from the audit's recomputation (0) — logged values: [1.4606212565991588]
- **A** RE33/chebyshev/bump/lam=1/native/err=0.2/b120: cached u_opt is NOT attained at the cached x_opt under the audit's U (diff 6.15e-02)
- **A** RE33/chebyshev/bump/lam=1/native/err=0.2/b120: logged optimum is beaten: u_opt(log) = -0.271428692 < -0.0218526135 found by audit optimiser (corner) (gap 0.25 = 18.5 s); every regret of this task is too small by that amount
- **A** RE33/chebyshev/bump/lam=1/native/err=0.2/b120: a design logged by bope seed 0 has U = -0.0218526135 above the cached optimum -0.271428692
- **A** RE33/chebyshev/bump/lam=1/native/err=0.2/b120: a design logged by bope seed 1 has U = -0.0218526135 above the cached optimum -0.271428692
- **A** RE33/chebyshev/bump/lam=1/native/err=0.2/b120: a design logged by bope seed 10 has U = -0.0218526135 above the cached optimum -0.271428692
- **A** RE33/chebyshev/bump/lam=1/native/err=0.2/b120: a design logged by bope seed 11 has U = -0.0218526135 above the cached optimum -0.271428692
- **A** RE33/chebyshev/bump/lam=1/native/err=0.2/b120: a design logged by bope seed 12 has U = -0.0218526135 above the cached optimum -0.271428692
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (23.7 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.605
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.355 (26.3 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (23.7 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (23.7 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (23.7 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (23.7 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (23.7 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (23.7 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (23.7 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (23.7 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (23.7 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (23.7 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (23.7 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (23.7 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (23.7 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (23.7 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (23.7 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (23.7 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (23.7 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (23.7 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.193
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.192 (14.2 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.305
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.217 (16.1 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.248
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.192 (14.3 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.301
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.208 (15.4 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.272
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.185 (13.7 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.191
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.212 (15.7 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.318
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.195 (14.5 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.212
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.201 (14.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.43
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.235 (17.4 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.209
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.217 (16.1 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.348
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.197 (14.6 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.234
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.218 (16.2 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.336
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.186 (13.8 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.268
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.216 (16 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.303
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.199 (14.7 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.265
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.208 (15.4 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.186
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.216 (16 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.274
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.198 (14.7 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.0514
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.228 (16.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.26
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.203 (15.1 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.191
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.205 (15.2 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.29
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.201 (14.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.145
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.182 (13.5 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.178
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.185 (13.7 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.203
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.226 (16.7 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.424
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.191 (14.2 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.196
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.165 (12.2 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.18
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.198 (14.6 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.216
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.169 (12.5 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.337
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.221 (16.4 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.255
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.194 (14.4 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.233
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.197 (14.6 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.409
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.217 (16.1 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.178
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.196 (14.5 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.194
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.2 (14.8 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.154
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.214 (15.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0867
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.192 (14.2 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.347
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.201 (14.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.231
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.188 (13.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0856
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.204 (15.1 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.205
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.202 (15 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.265
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.182 (13.5 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.17
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.211 (15.6 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.366
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.185 (13.7 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.175
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.208 (15.4 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.247
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.212 (15.7 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.273
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.212 (15.7 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.294
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.196 (14.6 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.287
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.202 (14.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.283
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.23 (17 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.273
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.213 (15.8 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.354
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.217 (16.1 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.25
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.207 (15.3 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.347
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.176 (13 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.228
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.191 (14.2 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.16
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.202 (15 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.357
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.186 (13.8 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.35
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.204 (15.1 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.233
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.214 (15.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.193
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.219 (16.2 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.229
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.214 (15.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.305
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.217 (16.1 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.277
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.196 (14.6 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.301
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.208 (15.4 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.219
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.207 (15.3 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.223
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.194 (14.4 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.287
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.225 (16.7 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.212
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.201 (14.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.388
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.247 (18.3 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.463
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.214 (15.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.348
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.197 (14.6 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.268
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.217 (16.1 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.336
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.187 (13.8 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.268
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.216 (16 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.298
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.197 (14.6 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.315
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.216 (16 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.235
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.237 (17.6 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.224
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.216 (16 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.226
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.232 (17.2 s)
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.26
- **A** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.203 (15.1 s)
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b120: logged c_a differs from the audit's recomputation (0) — logged values: [1.4606212565991588]
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b120: cached u_opt is NOT attained at the cached x_opt under the audit's U (diff 6.15e-02)
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b120: logged optimum is beaten: u_opt(log) = -0.271428692 < -0.0218526135 found by audit optimiser (corner) (gap 0.25 = 9.26 s); every regret of this task is too small by that amount
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b120: a design logged by bope seed 0 has U = -0.0218526135 above the cached optimum -0.271428692
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b120: a design logged by bope seed 1 has U = -0.0218526135 above the cached optimum -0.271428692
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b120: a design logged by bope seed 10 has U = -0.0218526135 above the cached optimum -0.271428692
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b120: a design logged by bope seed 11 has U = -0.0218526135 above the cached optimum -0.271428692
- **A** RE33/chebyshev/bump/lam=1/native/err=0.3/b120: a design logged by bope seed 12 has U = -0.0218526135 above the cached optimum -0.271428692
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.605
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.355 (13.2 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.361
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.182 (6.75 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.292
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.21 (7.8 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.248
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.195 (7.24 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.301
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.212 (7.87 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.272
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.176 (6.54 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.281
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.224 (8.32 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.318
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.178 (6.61 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.207
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.215 (7.96 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.43
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.235 (8.73 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.209
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.212 (7.88 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.348
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.186 (6.89 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.234
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.218 (8.1 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.336
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.201 (7.46 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.214
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.217 (8.05 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.303
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.205 (7.6 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.265
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.21 (7.81 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.186
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.216 (8.02 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.274
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.17 (6.31 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.115
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.24 (8.91 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.26
- **A** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.174 (6.47 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.191
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.205 (7.6 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.153
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.203 (7.54 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.392
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.142 (5.28 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.169
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.205 (7.6 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.203
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.234 (8.67 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.127
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.2 (7.43 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.196
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.13 (4.82 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.18
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.161 (5.96 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.258
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.168 (6.24 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.337
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0874 (3.24 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.397
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.151 (5.61 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.233
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.144 (5.34 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.409
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.159 (5.91 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.245
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.184 (6.81 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.185
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.191 (7.09 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.156
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.214 (7.94 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.251
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.191 (7.1 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.347
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.21 (7.78 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.232
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.188 (6.95 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.106
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.204 (7.57 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.266
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.218 (8.09 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.265
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.169 (6.27 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.232
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.204 (7.57 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.279
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.202 (7.5 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.33
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.182 (6.74 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.247
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.213 (7.91 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.273
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.21 (7.78 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.146
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.214 (7.95 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.315
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.147 (5.46 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.347
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.22 (8.16 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.273
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.199 (7.37 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.354
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.217 (8.05 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.25
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.218 (8.07 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.277
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.176 (6.52 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.34
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.159 (5.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.167
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.202 (7.48 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.257
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.211 (7.82 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.35
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.197 (7.32 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.233
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.169 (6.26 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.196
- **A** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.219 (8.12 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.175
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.19 (7.05 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.292
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.21 (7.8 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.277
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.202 (7.49 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.301
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.164 (6.07 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.219
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.219 (8.13 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.283
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.23 (8.51 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.287
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.225 (8.33 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.207
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.197 (7.3 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.388
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.201 (7.47 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.463
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.214 (7.93 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.348
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.186 (6.89 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.268
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.219 (8.1 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.336
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.193 (7.14 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.328
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.213 (7.9 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.298
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.202 (7.49 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.315
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.18 (6.67 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.129
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.237 (8.79 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.224
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.225 (8.33 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.181
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.232 (8.6 s)
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.26
- **A** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.174 (6.47 s)
- **A** RE33/chebyshev/bump/lam=1/native/err=0.4/b120: logged c_a differs from the audit's recomputation (0) — logged values: [1.4606212565991588]
- **A** RE33/chebyshev/bump/lam=1/native/err=0.4/b120: cached u_opt is NOT attained at the cached x_opt under the audit's U (diff 6.15e-02)
- **A** RE33/chebyshev/bump/lam=1/native/err=0.4/b120: logged optimum is beaten: u_opt(log) = -0.271428692 < -0.0218526135 found by audit optimiser (corner) (gap 0.25 = 4 s); every regret of this task is too small by that amount
- **A** RE33/chebyshev/bump/lam=1/native/err=0.4/b120: a design logged by bope seed 0 has U = -0.0218526135 above the cached optimum -0.271428692
- **A** RE33/chebyshev/bump/lam=1/native/err=0.4/b120: a design logged by bope seed 1 has U = -0.0218526135 above the cached optimum -0.271428692
- **A** RE33/chebyshev/bump/lam=1/native/err=0.4/b120: a design logged by bope seed 10 has U = -0.0218526135 above the cached optimum -0.271428692
- **A** RE33/chebyshev/bump/lam=1/native/err=0.4/b120: a design logged by bope seed 11 has U = -0.0218526135 above the cached optimum -0.271428692
- **A** RE33/chebyshev/bump/lam=1/native/err=0.4/b120: a design logged by bope seed 12 has U = -0.0218526135 above the cached optimum -0.271428692
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (5.13 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.605
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.355 (5.69 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (5.13 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (5.13 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (5.13 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (5.13 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (5.13 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (5.13 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (5.13 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (5.13 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (5.13 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (5.13 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (5.13 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (5.13 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (5.13 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (5.13 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.592
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.342 (5.48 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (5.13 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (5.13 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (5.13 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.361
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.205 (3.28 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.305
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.196 (3.14 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.248
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.2 (3.2 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.439
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.189 (3.03 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.356
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.155 (2.49 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.222
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.235 (3.77 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.318
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.219 (3.51 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.167
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.191 (3.07 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.228
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.234 (3.74 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.424
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.212 (3.4 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.348
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.15 (2.4 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.297
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.224 (3.59 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.336
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.111 (1.78 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.261
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.178 (2.85 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.494
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.244 (3.91 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.354
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.181 (2.91 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.149
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.218 (3.48 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.212
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.213 (3.41 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.325
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.155 (2.48 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.344
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.227 (3.64 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.191
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.198 (3.18 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.153
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.186 (2.97 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.392
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.182 (2.91 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.206
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.2 (3.21 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.23
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.243 (3.89 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.358
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.249 (4 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.217
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.197 (3.15 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.209
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.174 (2.79 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.315
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.141 (2.27 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.337
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0874 (1.4 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.105
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.222 (3.55 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.235
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.2 (3.21 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.395
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.145 (2.33 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.368
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.215 (3.44 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.261
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.191 (3.06 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.154
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.232 (3.71 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.251
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.185 (2.96 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.244
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.188 (3.01 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.309
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.16 (2.56 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.397
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.204 (3.27 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.204
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.19 (3.05 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.362
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.166 (2.65 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.341
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.22 (3.52 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.217
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.16 (2.56 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.221
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.243 (3.89 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.247
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.23 (3.68 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.301
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.187 (3 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.317
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.243 (3.89 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.408
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.172 (2.75 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.213
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.237 (3.8 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.273
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.204 (3.26 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.288
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.206 (3.3 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.227
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.198 (3.16 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.253
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.24 (3.85 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.337
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.168 (2.69 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.298
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.157 (2.52 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.237
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.199 (3.19 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.297
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.197 (3.16 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.233
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.207 (3.31 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.23
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.219 (3.51 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.175
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.19 (3.05 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.305
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.196 (3.14 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.288
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.217 (3.48 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.439
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.189 (3.03 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.241
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.229 (3.67 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.251
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.197 (3.16 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.287
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.225 (3.6 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.167
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.198 (3.17 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.404
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.175 (2.81 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.3
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.176 (2.82 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.348
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.15 (2.4 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.268
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.219 (3.5 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.336
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.147 (2.35 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.328
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.186 (2.97 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.233
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.203 (3.26 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.266
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.237 (3.8 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.23
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.24 (3.84 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.224
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.216 (3.46 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.355
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.216 (3.46 s)
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.369
- **A** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.215 (3.45 s)
- **A** RE37/chebyshev/bump/lam=1/native/err=0.2/b120: logged c_a differs from the audit's recomputation (0) — logged values: [1.1150251489674992]
- **A** RE37/chebyshev/bump/lam=1/native/err=0.2/b120: cached u_opt is NOT attained at the cached x_opt under the audit's U (diff 2.60e-02)
- **A** RE37/chebyshev/bump/lam=1/native/err=0.2/b120: logged optimum is beaten: u_opt(log) = -0.224723497 < -0.189986679 found by audit optimiser (lbfgs) (gap 0.0347 = 4.12 s); every regret of this task is too small by that amount
- **A** RE37/chebyshev/bump/lam=1/native/err=0.2/b120: a design logged by bope seed 0 has U = -0.190033089 above the cached optimum -0.224723497
- **A** RE37/chebyshev/bump/lam=1/native/err=0.2/b120: a design logged by bope seed 1 has U = -0.189996698 above the cached optimum -0.224723497
- **A** RE37/chebyshev/bump/lam=1/native/err=0.2/b120: a design logged by bope seed 10 has U = -0.190105352 above the cached optimum -0.224723497
- **A** RE37/chebyshev/bump/lam=1/native/err=0.2/b120: a design logged by bope seed 11 has U = -0.1900033 above the cached optimum -0.224723497
- **A** RE37/chebyshev/bump/lam=1/native/err=0.2/b120: a design logged by bope seed 12 has U = -0.191870973 above the cached optimum -0.224723497
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.197
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.162 (19.3 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.182
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.147 (17.4 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.198
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.164 (19.4 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.189
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.154 (18.3 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.19
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.155 (18.4 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.188
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.154 (18.2 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.196
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.162 (19.2 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.198
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.163 (19.3 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.178
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.143 (17 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.189
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.154 (18.2 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.188
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.153 (18.1 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.192
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.157 (18.6 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.189
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.154 (18.2 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.19
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.155 (18.4 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.192
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.157 (18.6 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.188
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.154 (18.2 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.187
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.152 (18.1 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.188
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.153 (18.1 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.195
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.16 (19 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.189
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.155 (18.4 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.13
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0954 (11.3 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0918
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0571 (6.77 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.147
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.112 (13.3 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.0873
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0525 (6.23 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.108
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0732 (8.68 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.056
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0212 (2.52 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.105
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0701 (8.31 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.0776
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0429 (5.09 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.0679
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0332 (3.94 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.114
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0796 (9.44 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.0541
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0194 (2.3 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.0623
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0276 (3.27 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.0907
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0559 (6.64 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.0635
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0288 (3.42 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.0633
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0286 (3.39 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.0534
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0187 (2.21 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0959
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0612 (7.26 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.0954
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0607 (7.2 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.11
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.075 (8.9 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0548
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0201 (2.38 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.0389
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.00757 (0.898 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0628
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0281 (3.33 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.0962
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0615 (7.29 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.0544
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0197 (2.34 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.142
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.107 (12.7 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.1
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0653 (7.75 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.0798
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0451 (5.35 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.117
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.082 (9.73 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.0586
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0239 (2.84 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.123
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0885 (10.5 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.065
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0303 (3.59 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.0427
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0129 (1.53 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.0777
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.043 (5.1 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.108
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0733 (8.69 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.0596
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0249 (2.95 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.0562
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0215 (2.55 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0844
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0497 (5.89 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.101
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0662 (7.85 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.0544
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0196 (2.33 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0716
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0368 (4.37 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.0523
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0193 (2.29 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0877
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.053 (6.28 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.113
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0781 (9.26 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.0778
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0431 (5.11 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.0703
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0356 (4.22 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.0818
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.047 (5.58 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.0724
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0377 (4.47 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.0793
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0446 (5.29 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.0702
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0355 (4.21 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.0665
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0317 (3.76 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.0687
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0339 (4.02 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.0845
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0498 (5.91 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.0382
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0218 (2.59 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.0599
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0252 (2.99 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.0643
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0295 (3.5 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.112
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0777 (9.21 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0705
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0357 (4.24 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.106
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0713 (8.46 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.113
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0785 (9.31 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0681
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0334 (3.96 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.0729
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0382 (4.53 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0918
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0571 (6.77 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.0889
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0542 (6.43 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.0376
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0215 (2.55 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.108
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0732 (8.68 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.0685
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0338 (4.01 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.0801
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0453 (5.38 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.132
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0969 (11.5 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.0908
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.056 (6.65 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.073
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0383 (4.54 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.0658
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.031 (3.68 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.0623
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0276 (3.27 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.0514
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0166 (1.97 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.0547
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.02 (2.37 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.0628
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0281 (3.33 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.0534
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0187 (2.21 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0843
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0495 (5.88 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.0627
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0279 (3.31 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.11
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.075 (8.9 s)
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0695
- **A** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0347 (4.12 s)
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b120: logged c_a differs from the audit's recomputation (0) — logged values: [1.1150251489674992]
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b120: cached u_opt is NOT attained at the cached x_opt under the audit's U (diff 2.60e-02)
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b120: logged optimum is beaten: u_opt(log) = -0.224723497 < -0.189986679 found by audit optimiser (lbfgs) (gap 0.0347 = 2.11 s); every regret of this task is too small by that amount
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b120: a design logged by bope seed 0 has U = -0.190153061 above the cached optimum -0.224723497
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b120: a design logged by bope seed 1 has U = -0.190313895 above the cached optimum -0.224723497
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b120: a design logged by bope seed 10 has U = -0.190105352 above the cached optimum -0.224723497
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b120: a design logged by bope seed 11 has U = -0.189994899 above the cached optimum -0.224723497
- **A** RE37/chebyshev/bump/lam=1/native/err=0.3/b120: a design logged by bope seed 12 has U = -0.18999876 above the cached optimum -0.224723497
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.257
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.223 (13.5 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.179
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.144 (8.79 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.198
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.164 (9.94 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.189
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.154 (9.39 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.2
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.166 (10.1 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.188
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.153 (9.31 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.196
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.162 (9.83 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.198
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.163 (9.9 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.179
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.144 (8.77 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.185
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.151 (9.15 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.17
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.135 (8.21 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.18
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.145 (8.84 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.189
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.154 (9.35 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.19
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.155 (9.43 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.192
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.157 (9.55 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.194
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.159 (9.68 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.187
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.152 (9.27 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.187
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.153 (9.28 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.187
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.153 (9.27 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.188
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.153 (9.29 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.13
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0954 (5.8 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0918
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0571 (3.47 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.147
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.112 (6.8 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.0873
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0525 (3.19 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.0516
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0217 (1.32 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.056
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.03 (1.82 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.105
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0701 (4.26 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.0776
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0429 (2.61 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.0817
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.047 (2.86 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.114
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0796 (4.84 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.0596
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0249 (1.51 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.0623
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0276 (1.68 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.0907
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0559 (3.4 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.0635
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0288 (1.75 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.0633
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0286 (1.74 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.0534
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0187 (1.13 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0959
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0612 (3.72 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.0954
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0607 (3.69 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.11
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.075 (4.56 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0522
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.02 (1.22 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.0389
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.00706 (0.43 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0646
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0299 (1.82 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.0962
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0615 (3.74 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.0544
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0197 (1.2 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.142
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.107 (6.5 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.16
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.125 (7.61 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.0798
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0451 (2.74 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.117
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.082 (4.99 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.0653
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0305 (1.86 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.123
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0885 (5.38 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.065
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0303 (1.84 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.0427
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0129 (0.784 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.0759
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0411 (2.5 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.108
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0733 (4.46 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.0758
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0411 (2.5 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.0562
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0215 (1.31 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0844
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0497 (3.02 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.101
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0662 (4.03 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.0691
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0344 (2.09 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0796
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0449 (2.73 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.055
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0203 (1.23 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0645
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0298 (1.81 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.113
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0781 (4.75 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.0778
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0431 (2.62 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.0703
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0356 (2.16 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.0764
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0417 (2.54 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.0724
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0377 (2.29 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.1
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0656 (3.99 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.0702
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0355 (2.16 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.0665
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0317 (1.93 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.0687
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0339 (2.06 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.103
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0681 (4.14 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.115
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0805 (4.89 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.0599
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0252 (1.53 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.0508
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0161 (0.979 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.112
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0777 (4.72 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0705
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0357 (2.17 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.0854
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0507 (3.08 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.113
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0785 (4.77 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0681
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0334 (2.03 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.0729
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0382 (2.32 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0918
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0571 (3.47 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.0889
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0542 (3.3 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.0387
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0215 (1.31 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.0811
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0464 (2.82 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.0685
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0338 (2.05 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.0801
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0453 (2.76 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.132
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0969 (5.89 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.0908
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.056 (3.41 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.073
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0383 (2.33 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.0658
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.031 (1.89 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.0623
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0276 (1.68 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.0514
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0166 (1.01 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.0547
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.02 (1.22 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.079
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0443 (2.69 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.0534
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0187 (1.13 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0843
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0495 (3.01 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.0627
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0279 (1.7 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.11
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.075 (4.56 s)
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0695
- **A** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0347 (2.11 s)
- **A** RE37/chebyshev/bump/lam=1/native/err=0.4/b120: logged c_a differs from the audit's recomputation (0) — logged values: [1.1150251489674992]
- **A** RE37/chebyshev/bump/lam=1/native/err=0.4/b120: cached u_opt is NOT attained at the cached x_opt under the audit's U (diff 2.60e-02)
- **A** RE37/chebyshev/bump/lam=1/native/err=0.4/b120: logged optimum is beaten: u_opt(log) = -0.224723497 < -0.189986679 found by audit optimiser (lbfgs) (gap 0.0347 = 0.928 s); every regret of this task is too small by that amount
- **A** RE37/chebyshev/bump/lam=1/native/err=0.4/b120: a design logged by bope seed 0 has U = -0.190108354 above the cached optimum -0.224723497
- **A** RE37/chebyshev/bump/lam=1/native/err=0.4/b120: a design logged by bope seed 1 has U = -0.190145178 above the cached optimum -0.224723497
- **A** RE37/chebyshev/bump/lam=1/native/err=0.4/b120: a design logged by bope seed 10 has U = -0.189990834 above the cached optimum -0.224723497
- **A** RE37/chebyshev/bump/lam=1/native/err=0.4/b120: a design logged by bope seed 11 has U = -0.189994899 above the cached optimum -0.224723497
- **A** RE37/chebyshev/bump/lam=1/native/err=0.4/b120: a design logged by bope seed 12 has U = -0.190001125 above the cached optimum -0.224723497
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.257
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.223 (5.95 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.191
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.157 (4.19 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.189
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.154 (4.12 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.189
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.154 (4.13 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.2
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.166 (4.42 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.188
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.153 (4.09 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.188
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.153 (4.1 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.268
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.233 (6.24 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.19
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.155 (4.13 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.191
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.157 (4.18 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.187
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.152 (4.07 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.19
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.156 (4.15 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.18
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.146 (3.89 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.191
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.156 (4.17 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.192
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.157 (4.19 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.2
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.165 (4.41 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.209
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.175 (4.66 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.191
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.156 (4.17 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.189
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.154 (4.12 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.252
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.218 (5.81 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.13
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0954 (2.55 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0918
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0571 (1.52 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.147
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.112 (2.99 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.148
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.113 (3.01 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.0549
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0238 (0.636 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.0686
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0338 (0.904 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.105
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0701 (1.87 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.0776
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0429 (1.15 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.2
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.166 (4.42 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.114
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0796 (2.13 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.0596
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0249 (0.664 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.0809
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0462 (1.23 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.0907
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0559 (1.49 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.08
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0453 (1.21 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.0633
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0286 (0.764 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.0477
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0129 (0.345 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0959
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0612 (1.63 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.0795
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0447 (1.19 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.11
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.075 (2 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0522
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0175 (0.467 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.0767
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.042 (1.12 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0806
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0459 (1.23 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.0701
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0353 (0.943 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.0544
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0197 (0.526 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.142
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.107 (2.86 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.16
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.125 (3.34 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.0621
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0274 (0.731 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.117
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.082 (2.19 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.185
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.15 (4.01 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.123
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0885 (2.37 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.065
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0303 (0.809 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.0756
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0409 (1.09 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.0759
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0411 (1.1 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.108
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0733 (1.96 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.0818
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0471 (1.26 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.148
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.113 (3.03 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0844
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0497 (1.33 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.101
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0662 (1.77 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.0766
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0419 (1.12 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0853
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0506 (1.35 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.0759
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0411 (1.1 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0755
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0407 (1.09 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.113
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0781 (2.09 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.0778
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0431 (1.15 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.0703
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0356 (0.95 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.1
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0656 (1.75 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.0724
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0377 (1.01 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.0924
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0576 (1.54 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.0593
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0286 (0.764 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.0665
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0317 (0.848 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.0829
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0481 (1.29 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.103
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0681 (1.82 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.115
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0805 (2.15 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.1
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0656 (1.75 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.0574
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0227 (0.607 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.112
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0777 (2.07 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0705
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0357 (0.954 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.0854
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0507 (1.35 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.113
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0785 (2.1 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0681
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0334 (0.891 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.0739
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0392 (1.05 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0918
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0571 (1.52 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.0889
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0542 (1.45 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.048
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0233 (0.622 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.101
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0665 (1.78 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.0639
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0292 (0.78 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.0607
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0279 (0.747 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.132
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0969 (2.59 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.0908
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.056 (1.5 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.073
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0383 (1.02 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.0814
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0466 (1.25 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.0809
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0462 (1.23 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.136
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.102 (2.71 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.0781
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0434 (1.16 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.136
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.102 (2.72 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.0477
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0129 (0.345 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0843
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0495 (1.32 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.11
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0749 (2 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.11
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.075 (2 s)
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0635
- **A** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0287 (0.768 s)
- **B** RE33/chebyshev/bump/lam=1/native/err=0.2/b120: ours_v2_beta1 [D] n = 2290: labels not calibrated to the stated model (obs 0.520 vs exp 0.483, z = +4.9, p = 9.6e-07); noise scale inconsistent with s: fitted 1/s multiplier 0.05 (LR p = 0.0e+00)
- **B** RE33/chebyshev/bump/lam=1/native/err=0.2/b120: pbo_eubo [D] n = 2400: noise scale inconsistent with s: fitted 1/s multiplier 0.11 (LR p = 0.0e+00)
- **B** RE33/chebyshev/bump/lam=1/native/err=0.2/b120: pbo_v2_beta1 [D] n = 2400: noise scale inconsistent with s: fitted 1/s multiplier 0.04 (LR p = 0.0e+00)
- **B** RE33/chebyshev/bump/lam=1/native/err=0.2/b120: sim_design_composite_v2_beta1 [D] n = 2400: noise scale inconsistent with s: fitted 1/s multiplier 0.03 (LR p = 0.0e+00)
- **B** RE33/chebyshev/bump/lam=1/native/err=0.3/b120: ours_v2_beta1 [D] n = 2337: labels not calibrated to the stated model (obs 0.519 vs exp 0.469, z = +6.0, p = 2.1e-09); noise scale inconsistent with s: fitted 1/s multiplier 0.08 (LR p = 0.0e+00)
- **B** RE33/chebyshev/bump/lam=1/native/err=0.3/b120: pbo_eubo [D] n = 2400: noise scale inconsistent with s: fitted 1/s multiplier 0.26 (LR p = 3.7e-221)
- **B** RE33/chebyshev/bump/lam=1/native/err=0.3/b120: pbo_v2_beta1 [D] n = 2400: noise scale inconsistent with s: fitted 1/s multiplier 0.07 (LR p = 0.0e+00)
- **B** RE33/chebyshev/bump/lam=1/native/err=0.3/b120: sim_design_composite_v2_beta1 [D] n = 2400: noise scale inconsistent with s: fitted 1/s multiplier 0.06 (LR p = 0.0e+00)
- **B** RE33/chebyshev/bump/lam=1/native/err=0.4/b120: ours_v2_beta1 [D] n = 2349: noise scale inconsistent with s: fitted 1/s multiplier 0.18 (LR p = 4.5e-118)
- **B** RE33/chebyshev/bump/lam=1/native/err=0.4/b120: pbo_eubo [D] n = 2400: noise scale inconsistent with s: fitted 1/s multiplier 0.40 (LR p = 2.7e-65)
- **B** RE33/chebyshev/bump/lam=1/native/err=0.4/b120: pbo_v2_beta1 [D] n = 2400: labels not calibrated to the stated model (obs 0.520 vs exp 0.482, z = +4.4, p = 1.2e-05); noise scale inconsistent with s: fitted 1/s multiplier 0.14 (LR p = 3.0e-206)
- **B** RE33/chebyshev/bump/lam=1/native/err=0.4/b120: sim_design_composite_v2_beta1 [D] n = 2400: calibration borderline (z = +3.4, Bonferroni p = 0.029); noise scale inconsistent with s: fitted 1/s multiplier 0.19 (LR p = 5.0e-130)
- **B** RE37/chebyshev/bump/lam=1/native/err=0.2/b120: ours_v2_beta1 [D] n = 2338: calibration borderline (z = +3.3, Bonferroni p = 0.030); noise scale inconsistent with s: fitted 1/s multiplier 0.17 (LR p = 8.4e-225)
- **B** RE37/chebyshev/bump/lam=1/native/err=0.2/b120: pbo_eubo [D] n = 2400: noise scale inconsistent with s: fitted 1/s multiplier 0.45 (LR p = 9.1e-25)
- **B** RE37/chebyshev/bump/lam=1/native/err=0.2/b120: pbo_v2_beta1 [D] n = 2400: noise scale inconsistent with s: fitted 1/s multiplier 0.19 (LR p = 3.1e-213)
- **B** RE37/chebyshev/bump/lam=1/native/err=0.2/b120: sim_design_composite_v2_beta1 [D] n = 2400: noise scale inconsistent with s: fitted 1/s multiplier 0.18 (LR p = 1.1e-207)
- **B** RE37/chebyshev/bump/lam=1/native/err=0.3/b120: ours_v2_beta1 [D] n = 2328: calibration borderline (z = +3.7, Bonferroni p = 0.008); noise scale inconsistent with s: fitted 1/s multiplier 0.32 (LR p = 3.7e-73)
- **B** RE37/chebyshev/bump/lam=1/native/err=0.3/b120: pbo_v2_beta1 [D] n = 2400: noise scale inconsistent with s: fitted 1/s multiplier 0.36 (LR p = 1.3e-59)
- **B** RE37/chebyshev/bump/lam=1/native/err=0.3/b120: sim_design_composite_v2_beta1 [D] n = 2400: noise scale inconsistent with s: fitted 1/s multiplier 0.27 (LR p = 1.1e-108)
- **B** RE37/chebyshev/bump/lam=1/native/err=0.4/b120: ours_v2_beta1 [D] n = 2339: noise scale inconsistent with s: fitted 1/s multiplier 0.67 (LR p = 8.8e-07)
- **B** RE37/chebyshev/bump/lam=1/native/err=0.4/b120: pbo_v2_beta1 [D] n = 2400: noise scale inconsistent with s: fitted 1/s multiplier 0.62 (LR p = 1.1e-11)
- **B** RE37/chebyshev/bump/lam=1/native/err=0.4/b120: sim_design_composite_v2_beta1 [D] n = 2400: noise scale inconsistent with s: fitted 1/s multiplier 0.65 (LR p = 5.3e-10)
- **B** all D-comparisons pooled (n = 57181): z = +12.45, p = 1.48e-35

## A. Ground truth (U, regret, optimum, reference levels) — FAIL

- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.2/b120: logged c_a differs from the audit's recomputation (0)
  - logged values: [1.4606212565991588]
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.2/b120: cached u_opt is NOT attained at the cached x_opt under the audit's U (diff 6.15e-02)
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.2/b120: logged optimum is beaten: u_opt(log) = -0.271428692 < -0.0218526135 found by audit optimiser (corner) (gap 0.25 = 18.5 s); every regret of this task is too small by that amount
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.2/b120: a design logged by bope seed 0 has U = -0.0218526135 above the cached optimum -0.271428692
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.2/b120: a design logged by bope seed 1 has U = -0.0218526135 above the cached optimum -0.271428692
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.2/b120: a design logged by bope seed 10 has U = -0.0218526135 above the cached optimum -0.271428692
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.2/b120: a design logged by bope seed 11 has U = -0.0218526135 above the cached optimum -0.271428692
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.2/b120: a design logged by bope seed 12 has U = -0.0218526135 above the cached optimum -0.271428692
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (23.7 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.605
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.355 (26.3 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (23.7 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (23.7 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (23.7 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (23.7 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (23.7 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (23.7 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (23.7 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (23.7 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (23.7 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (23.7 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (23.7 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (23.7 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (23.7 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (23.7 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (23.7 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (23.7 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (23.7 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__bope__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (23.7 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.193
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.192 (14.2 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.305
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.217 (16.1 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.248
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.192 (14.3 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.301
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.208 (15.4 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.272
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.185 (13.7 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.191
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.212 (15.7 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.318
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.195 (14.5 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.212
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.201 (14.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.43
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.235 (17.4 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.209
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.217 (16.1 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.348
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.197 (14.6 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.234
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.218 (16.2 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.336
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.186 (13.8 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.268
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.216 (16 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.303
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.199 (14.7 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.265
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.208 (15.4 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.186
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.216 (16 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.274
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.198 (14.7 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.0514
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.228 (16.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.26
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__ours_v2_beta1__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.203 (15.1 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.191
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.205 (15.2 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.29
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.201 (14.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.145
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.182 (13.5 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.178
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.185 (13.7 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.203
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.226 (16.7 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.424
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.191 (14.2 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.196
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.165 (12.2 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.18
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.198 (14.6 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.216
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.169 (12.5 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.337
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.221 (16.4 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.255
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.194 (14.4 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.233
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.197 (14.6 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.409
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.217 (16.1 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.178
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.196 (14.5 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.194
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.2 (14.8 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.154
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.214 (15.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0867
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.192 (14.2 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.347
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.201 (14.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.231
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.188 (13.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0856
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_eubo__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.204 (15.1 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.205
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.202 (15 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.265
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.182 (13.5 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.17
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.211 (15.6 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.366
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.185 (13.7 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.175
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.208 (15.4 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.247
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.212 (15.7 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.273
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.212 (15.7 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.294
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.196 (14.6 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.287
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.202 (14.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.283
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.23 (17 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.273
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.213 (15.8 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.354
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.217 (16.1 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.25
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.207 (15.3 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.347
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.176 (13 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.228
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.191 (14.2 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.16
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.202 (15 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.357
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.186 (13.8 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.35
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.204 (15.1 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.233
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.214 (15.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.193
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__pbo_v2_beta1__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.219 (16.2 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.229
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.214 (15.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.305
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.217 (16.1 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.277
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.196 (14.6 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.301
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.208 (15.4 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.219
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.207 (15.3 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.223
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.194 (14.4 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.287
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.225 (16.7 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.212
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.201 (14.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.388
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.247 (18.3 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.463
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.214 (15.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.348
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.197 (14.6 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.268
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.217 (16.1 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.336
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.187 (13.8 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.268
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.216 (16 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.298
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.197 (14.6 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.315
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.216 (16 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.235
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.237 (17.6 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.224
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.216 (16 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.226
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.232 (17.2 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.26
- **FAIL** RE33_chebyshev_bump_lam1_dnat_18abaa__sim_design_composite_v2_beta1__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.203 (15.1 s)
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b120: logged c_a differs from the audit's recomputation (0)
  - logged values: [1.4606212565991588]
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b120: cached u_opt is NOT attained at the cached x_opt under the audit's U (diff 6.15e-02)
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b120: logged optimum is beaten: u_opt(log) = -0.271428692 < -0.0218526135 found by audit optimiser (corner) (gap 0.25 = 9.26 s); every regret of this task is too small by that amount
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b120: a design logged by bope seed 0 has U = -0.0218526135 above the cached optimum -0.271428692
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b120: a design logged by bope seed 1 has U = -0.0218526135 above the cached optimum -0.271428692
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b120: a design logged by bope seed 10 has U = -0.0218526135 above the cached optimum -0.271428692
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b120: a design logged by bope seed 11 has U = -0.0218526135 above the cached optimum -0.271428692
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b120: a design logged by bope seed 12 has U = -0.0218526135 above the cached optimum -0.271428692
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.605
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.355 (13.2 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__bope__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (11.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.361
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.182 (6.75 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.292
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.21 (7.8 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.248
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.195 (7.24 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.301
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.212 (7.87 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.272
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.176 (6.54 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.281
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.224 (8.32 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.318
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.178 (6.61 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.207
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.215 (7.96 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.43
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.235 (8.73 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.209
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.212 (7.88 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.348
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.186 (6.89 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.234
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.218 (8.1 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.336
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.201 (7.46 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.214
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.217 (8.05 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.303
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.205 (7.6 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.265
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.21 (7.81 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.186
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.216 (8.02 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.274
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.17 (6.31 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.115
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.24 (8.91 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.26
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__ours_v2_beta1__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.174 (6.47 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.191
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.205 (7.6 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.153
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.203 (7.54 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.392
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.142 (5.28 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.169
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.205 (7.6 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.203
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.234 (8.67 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.127
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.2 (7.43 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.196
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.13 (4.82 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.18
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.161 (5.96 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.258
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.168 (6.24 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.337
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0874 (3.24 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.397
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.151 (5.61 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.233
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.144 (5.34 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.409
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.159 (5.91 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.245
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.184 (6.81 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.185
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.191 (7.09 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.156
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.214 (7.94 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.251
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.191 (7.1 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.347
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.21 (7.78 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.232
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.188 (6.95 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.106
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_eubo__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.204 (7.57 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.266
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.218 (8.09 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.265
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.169 (6.27 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.232
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.204 (7.57 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.279
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.202 (7.5 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.33
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.182 (6.74 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.247
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.213 (7.91 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.273
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.21 (7.78 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.146
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.214 (7.95 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.315
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.147 (5.46 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.347
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.22 (8.16 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.273
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.199 (7.37 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.354
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.217 (8.05 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.25
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.218 (8.07 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.277
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.176 (6.52 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.34
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.159 (5.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.167
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.202 (7.48 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.257
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.211 (7.82 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.35
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.197 (7.32 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.233
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.169 (6.26 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.196
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.219 (8.12 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.175
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.19 (7.05 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.292
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.21 (7.8 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.277
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.202 (7.49 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.301
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.164 (6.07 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.219
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.219 (8.13 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.283
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.23 (8.51 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.287
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.225 (8.33 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.207
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.197 (7.3 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.388
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.201 (7.47 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.463
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.214 (7.93 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.348
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.186 (6.89 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.268
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.219 (8.1 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.336
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.193 (7.14 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.328
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.213 (7.9 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.298
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.202 (7.49 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.315
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.18 (6.67 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.129
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.237 (8.79 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.224
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.225 (8.33 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.181
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.232 (8.6 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.26
- **FAIL** RE33_chebyshev_bump_lam1_dnat_078313__sim_design_composite_v2_beta1__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.174 (6.47 s)
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.4/b120: logged c_a differs from the audit's recomputation (0)
  - logged values: [1.4606212565991588]
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.4/b120: cached u_opt is NOT attained at the cached x_opt under the audit's U (diff 6.15e-02)
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.4/b120: logged optimum is beaten: u_opt(log) = -0.271428692 < -0.0218526135 found by audit optimiser (corner) (gap 0.25 = 4 s); every regret of this task is too small by that amount
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.4/b120: a design logged by bope seed 0 has U = -0.0218526135 above the cached optimum -0.271428692
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.4/b120: a design logged by bope seed 1 has U = -0.0218526135 above the cached optimum -0.271428692
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.4/b120: a design logged by bope seed 10 has U = -0.0218526135 above the cached optimum -0.271428692
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.4/b120: a design logged by bope seed 11 has U = -0.0218526135 above the cached optimum -0.271428692
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.4/b120: a design logged by bope seed 12 has U = -0.0218526135 above the cached optimum -0.271428692
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (5.13 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.605
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.355 (5.69 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (5.13 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (5.13 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (5.13 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (5.13 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (5.13 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (5.13 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (5.13 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (5.13 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (5.13 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (5.13 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (5.13 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (5.13 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (5.13 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (5.13 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.592
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.342 (5.48 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (5.13 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (5.13 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.57
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__bope__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.32 (5.13 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.361
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.205 (3.28 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.305
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.196 (3.14 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.248
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.2 (3.2 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.439
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.189 (3.03 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.356
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.155 (2.49 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.222
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.235 (3.77 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.318
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.219 (3.51 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.167
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.191 (3.07 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.228
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.234 (3.74 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.424
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.212 (3.4 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.348
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.15 (2.4 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.297
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.224 (3.59 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.336
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.111 (1.78 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.261
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.178 (2.85 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.494
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.244 (3.91 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.354
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.181 (2.91 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.149
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.218 (3.48 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.212
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.213 (3.41 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.325
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.155 (2.48 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.344
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__ours_v2_beta1__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.227 (3.64 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.191
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.198 (3.18 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.153
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.186 (2.97 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.392
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.182 (2.91 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.206
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.2 (3.21 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.23
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.243 (3.89 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.358
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.249 (4 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.217
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.197 (3.15 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.209
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.174 (2.79 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.315
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.141 (2.27 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.337
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0874 (1.4 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.105
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.222 (3.55 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.235
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.2 (3.21 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.395
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.145 (2.33 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.368
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.215 (3.44 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.261
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.191 (3.06 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.154
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.232 (3.71 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.251
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.185 (2.96 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.244
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.188 (3.01 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.309
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.16 (2.56 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.397
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_eubo__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.204 (3.27 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.204
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.19 (3.05 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.362
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.166 (2.65 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.341
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.22 (3.52 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.217
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.16 (2.56 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.221
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.243 (3.89 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.247
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.23 (3.68 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.301
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.187 (3 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.317
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.243 (3.89 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.408
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.172 (2.75 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.213
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.237 (3.8 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.273
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.204 (3.26 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.288
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.206 (3.3 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.227
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.198 (3.16 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.253
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.24 (3.85 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.337
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.168 (2.69 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.298
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.157 (2.52 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.237
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.199 (3.19 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.297
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.197 (3.16 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.233
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.207 (3.31 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.23
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__pbo_v2_beta1__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.219 (3.51 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.175
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.19 (3.05 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.305
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.196 (3.14 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.288
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.217 (3.48 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.439
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.189 (3.03 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.241
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.229 (3.67 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.251
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.197 (3.16 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.287
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.225 (3.6 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.167
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.198 (3.17 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.404
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.175 (2.81 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.3
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.176 (2.82 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.348
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.15 (2.4 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.268
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.219 (3.5 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.336
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.147 (2.35 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.328
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.186 (2.97 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.233
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.203 (3.26 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.266
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.237 (3.8 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.23
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.24 (3.84 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.224
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.216 (3.46 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.355
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.216 (3.46 s)
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.369
- **FAIL** RE33_chebyshev_bump_lam1_dnat_dd08b2__sim_design_composite_v2_beta1__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.215 (3.45 s)
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.2/b120: logged c_a differs from the audit's recomputation (0)
  - logged values: [1.1150251489674992]
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.2/b120: cached u_opt is NOT attained at the cached x_opt under the audit's U (diff 2.60e-02)
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.2/b120: logged optimum is beaten: u_opt(log) = -0.224723497 < -0.189986679 found by audit optimiser (lbfgs) (gap 0.0347 = 4.12 s); every regret of this task is too small by that amount
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.2/b120: a design logged by bope seed 0 has U = -0.190033089 above the cached optimum -0.224723497
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.2/b120: a design logged by bope seed 1 has U = -0.189996698 above the cached optimum -0.224723497
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.2/b120: a design logged by bope seed 10 has U = -0.190105352 above the cached optimum -0.224723497
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.2/b120: a design logged by bope seed 11 has U = -0.1900033 above the cached optimum -0.224723497
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.2/b120: a design logged by bope seed 12 has U = -0.191870973 above the cached optimum -0.224723497
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.197
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.162 (19.3 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.182
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.147 (17.4 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.198
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.164 (19.4 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.189
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.154 (18.3 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.19
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.155 (18.4 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.188
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.154 (18.2 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.196
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.162 (19.2 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.198
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.163 (19.3 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.178
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.143 (17 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.189
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.154 (18.2 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.188
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.153 (18.1 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.192
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.157 (18.6 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.189
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.154 (18.2 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.19
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.155 (18.4 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.192
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.157 (18.6 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.188
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.154 (18.2 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.187
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.152 (18.1 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.188
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.153 (18.1 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.195
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.16 (19 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.189
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__bope__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.155 (18.4 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.13
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0954 (11.3 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0918
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0571 (6.77 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.147
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.112 (13.3 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.0873
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0525 (6.23 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.108
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0732 (8.68 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.056
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0212 (2.52 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.105
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0701 (8.31 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.0776
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0429 (5.09 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.0679
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0332 (3.94 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.114
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0796 (9.44 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.0541
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0194 (2.3 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.0623
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0276 (3.27 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.0907
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0559 (6.64 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.0635
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0288 (3.42 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.0633
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0286 (3.39 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.0534
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0187 (2.21 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0959
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0612 (7.26 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.0954
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0607 (7.2 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.11
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.075 (8.9 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0548
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__ours_v2_beta1__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0201 (2.38 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.0389
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.00757 (0.898 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0628
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0281 (3.33 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.0962
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0615 (7.29 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.0544
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0197 (2.34 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.142
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.107 (12.7 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.1
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0653 (7.75 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.0798
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0451 (5.35 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.117
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.082 (9.73 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.0586
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0239 (2.84 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.123
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0885 (10.5 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.065
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0303 (3.59 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.0427
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0129 (1.53 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.0777
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.043 (5.1 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.108
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0733 (8.69 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.0596
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0249 (2.95 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.0562
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0215 (2.55 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0844
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0497 (5.89 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.101
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0662 (7.85 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.0544
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0196 (2.33 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0716
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_eubo__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0368 (4.37 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.0523
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0193 (2.29 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0877
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.053 (6.28 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.113
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0781 (9.26 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.0778
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0431 (5.11 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.0703
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0356 (4.22 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.0818
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.047 (5.58 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.0724
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0377 (4.47 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.0793
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0446 (5.29 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.0702
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0355 (4.21 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.0665
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0317 (3.76 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.0687
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0339 (4.02 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.0845
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0498 (5.91 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.0382
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0218 (2.59 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.0599
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0252 (2.99 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.0643
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0295 (3.5 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.112
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0777 (9.21 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0705
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0357 (4.24 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.106
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0713 (8.46 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.113
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0785 (9.31 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0681
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__pbo_v2_beta1__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0334 (3.96 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.0729
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0382 (4.53 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0918
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0571 (6.77 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.0889
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0542 (6.43 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.0376
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0215 (2.55 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.108
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0732 (8.68 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.0685
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0338 (4.01 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.0801
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0453 (5.38 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.132
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0969 (11.5 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.0908
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.056 (6.65 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.073
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0383 (4.54 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.0658
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.031 (3.68 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.0623
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0276 (3.27 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.0514
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0166 (1.97 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.0547
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.02 (2.37 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.0628
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0281 (3.33 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.0534
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0187 (2.21 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0843
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0495 (5.88 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.0627
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0279 (3.31 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.11
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.075 (8.9 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0695
- **FAIL** RE37_chebyshev_bump_lam1_dnat_84cb4b__sim_design_composite_v2_beta1__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0347 (4.12 s)
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b120: logged c_a differs from the audit's recomputation (0)
  - logged values: [1.1150251489674992]
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b120: cached u_opt is NOT attained at the cached x_opt under the audit's U (diff 2.60e-02)
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b120: logged optimum is beaten: u_opt(log) = -0.224723497 < -0.189986679 found by audit optimiser (lbfgs) (gap 0.0347 = 2.11 s); every regret of this task is too small by that amount
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b120: a design logged by bope seed 0 has U = -0.190153061 above the cached optimum -0.224723497
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b120: a design logged by bope seed 1 has U = -0.190313895 above the cached optimum -0.224723497
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b120: a design logged by bope seed 10 has U = -0.190105352 above the cached optimum -0.224723497
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b120: a design logged by bope seed 11 has U = -0.189994899 above the cached optimum -0.224723497
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b120: a design logged by bope seed 12 has U = -0.18999876 above the cached optimum -0.224723497
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.257
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.223 (13.5 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.179
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.144 (8.79 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.198
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.164 (9.94 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.189
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.154 (9.39 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.2
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.166 (10.1 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.188
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.153 (9.31 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.196
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.162 (9.83 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.198
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.163 (9.9 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.179
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.144 (8.77 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.185
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.151 (9.15 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.17
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.135 (8.21 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.18
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.145 (8.84 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.189
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.154 (9.35 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.19
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.155 (9.43 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.192
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.157 (9.55 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.194
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.159 (9.68 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.187
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.152 (9.27 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.187
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.153 (9.28 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.187
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.153 (9.27 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.188
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__bope__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.153 (9.29 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.13
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0954 (5.8 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0918
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0571 (3.47 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.147
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.112 (6.8 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.0873
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0525 (3.19 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.0516
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0217 (1.32 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.056
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.03 (1.82 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.105
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0701 (4.26 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.0776
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0429 (2.61 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.0817
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.047 (2.86 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.114
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0796 (4.84 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.0596
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0249 (1.51 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.0623
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0276 (1.68 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.0907
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0559 (3.4 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.0635
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0288 (1.75 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.0633
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0286 (1.74 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.0534
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0187 (1.13 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0959
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0612 (3.72 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.0954
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0607 (3.69 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.11
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.075 (4.56 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0522
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__ours_v2_beta1__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.02 (1.22 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.0389
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.00706 (0.43 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0646
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0299 (1.82 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.0962
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0615 (3.74 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.0544
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0197 (1.2 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.142
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.107 (6.5 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.16
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.125 (7.61 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.0798
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0451 (2.74 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.117
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.082 (4.99 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.0653
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0305 (1.86 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.123
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0885 (5.38 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.065
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0303 (1.84 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.0427
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0129 (0.784 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.0759
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0411 (2.5 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.108
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0733 (4.46 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.0758
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0411 (2.5 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.0562
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0215 (1.31 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0844
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0497 (3.02 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.101
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0662 (4.03 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.0691
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0344 (2.09 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0796
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_eubo__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0449 (2.73 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.055
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0203 (1.23 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0645
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0298 (1.81 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.113
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0781 (4.75 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.0778
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0431 (2.62 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.0703
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0356 (2.16 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.0764
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0417 (2.54 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.0724
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0377 (2.29 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.1
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0656 (3.99 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.0702
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0355 (2.16 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.0665
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0317 (1.93 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.0687
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0339 (2.06 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.103
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0681 (4.14 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.115
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0805 (4.89 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.0599
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0252 (1.53 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.0508
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0161 (0.979 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.112
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0777 (4.72 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0705
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0357 (2.17 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.0854
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0507 (3.08 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.113
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0785 (4.77 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0681
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0334 (2.03 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.0729
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0382 (2.32 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0918
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0571 (3.47 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.0889
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0542 (3.3 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.0387
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0215 (1.31 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.0811
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0464 (2.82 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.0685
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0338 (2.05 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.0801
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0453 (2.76 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.132
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0969 (5.89 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.0908
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.056 (3.41 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.073
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0383 (2.33 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.0658
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.031 (1.89 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.0623
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0276 (1.68 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.0514
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0166 (1.01 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.0547
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.02 (1.22 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.079
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0443 (2.69 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.0534
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0187 (1.13 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0843
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0495 (3.01 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.0627
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0279 (1.7 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.11
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.075 (4.56 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0695
- **FAIL** RE37_chebyshev_bump_lam1_dnat_c26987__sim_design_composite_v2_beta1__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0347 (2.11 s)
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.4/b120: logged c_a differs from the audit's recomputation (0)
  - logged values: [1.1150251489674992]
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.4/b120: cached u_opt is NOT attained at the cached x_opt under the audit's U (diff 2.60e-02)
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.4/b120: logged optimum is beaten: u_opt(log) = -0.224723497 < -0.189986679 found by audit optimiser (lbfgs) (gap 0.0347 = 0.928 s); every regret of this task is too small by that amount
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.4/b120: a design logged by bope seed 0 has U = -0.190108354 above the cached optimum -0.224723497
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.4/b120: a design logged by bope seed 1 has U = -0.190145178 above the cached optimum -0.224723497
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.4/b120: a design logged by bope seed 10 has U = -0.189990834 above the cached optimum -0.224723497
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.4/b120: a design logged by bope seed 11 has U = -0.189994899 above the cached optimum -0.224723497
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.4/b120: a design logged by bope seed 12 has U = -0.190001125 above the cached optimum -0.224723497
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.257
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.223 (5.95 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.191
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.157 (4.19 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.189
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.154 (4.12 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.189
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.154 (4.13 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.2
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.166 (4.42 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.188
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.153 (4.09 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.188
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.153 (4.1 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.268
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.233 (6.24 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.19
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.155 (4.13 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.191
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.157 (4.18 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.187
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.152 (4.07 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.19
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.156 (4.15 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.18
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.146 (3.89 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.191
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.156 (4.17 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.192
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.157 (4.19 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.2
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.165 (4.41 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.209
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.175 (4.66 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.191
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.156 (4.17 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.189
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.154 (4.12 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.252
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__bope__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.218 (5.81 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.13
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0954 (2.55 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0918
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0571 (1.52 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.147
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.112 (2.99 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.148
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.113 (3.01 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.0549
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0238 (0.636 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.0686
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0338 (0.904 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.105
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0701 (1.87 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.0776
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0429 (1.15 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.2
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.166 (4.42 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.114
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0796 (2.13 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.0596
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0249 (0.664 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.0809
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0462 (1.23 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.0907
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0559 (1.49 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.08
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0453 (1.21 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.0633
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0286 (0.764 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.0477
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0129 (0.345 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0959
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0612 (1.63 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.0795
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0447 (1.19 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.11
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.075 (2 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0522
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__ours_v2_beta1__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0175 (0.467 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.0767
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.042 (1.12 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0806
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0459 (1.23 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.0701
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0353 (0.943 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.0544
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0197 (0.526 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.142
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.107 (2.86 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.16
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.125 (3.34 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.0621
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0274 (0.731 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.117
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.082 (2.19 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.185
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.15 (4.01 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.123
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0885 (2.37 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.065
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0303 (0.809 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.0756
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0409 (1.09 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.0759
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0411 (1.1 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.108
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0733 (1.96 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.0818
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0471 (1.26 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.148
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.113 (3.03 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0844
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0497 (1.33 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.101
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0662 (1.77 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.0766
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0419 (1.12 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0853
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_eubo__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0506 (1.35 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.0759
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0411 (1.1 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0755
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0407 (1.09 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.113
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0781 (2.09 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.0778
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0431 (1.15 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.0703
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0356 (0.95 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.1
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0656 (1.75 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.0724
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0377 (1.01 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.0924
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0576 (1.54 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.0593
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.0286 (0.764 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.0665
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0317 (0.848 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.0829
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0481 (1.29 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.103
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0681 (1.82 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.115
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.0805 (2.15 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.1
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0656 (1.75 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.0574
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.0227 (0.607 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.112
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0777 (2.07 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0705
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0357 (0.954 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.0854
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0507 (1.35 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.113
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.0785 (2.1 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0681
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__pbo_v2_beta1__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0334 (0.891 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s0.json: logged U_rec differs from the audit's U at x_rec by up to 0.0739
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.0392 (1.05 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s1.json: logged U_rec differs from the audit's U at x_rec by up to 0.0918
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.0571 (1.52 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s10.json: logged U_rec differs from the audit's U at x_rec by up to 0.0889
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s10.json: logged regret differs from (audit optimum − audit U) by up to 0.0542 (1.45 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s11.json: logged U_rec differs from the audit's U at x_rec by up to 0.048
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s11.json: logged regret differs from (audit optimum − audit U) by up to 0.0233 (0.622 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s12.json: logged U_rec differs from the audit's U at x_rec by up to 0.101
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s12.json: logged regret differs from (audit optimum − audit U) by up to 0.0665 (1.78 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s13.json: logged U_rec differs from the audit's U at x_rec by up to 0.0639
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s13.json: logged regret differs from (audit optimum − audit U) by up to 0.0292 (0.78 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s14.json: logged U_rec differs from the audit's U at x_rec by up to 0.0607
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s14.json: logged regret differs from (audit optimum − audit U) by up to 0.0279 (0.747 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s15.json: logged U_rec differs from the audit's U at x_rec by up to 0.132
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s15.json: logged regret differs from (audit optimum − audit U) by up to 0.0969 (2.59 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s16.json: logged U_rec differs from the audit's U at x_rec by up to 0.0908
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s16.json: logged regret differs from (audit optimum − audit U) by up to 0.056 (1.5 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s17.json: logged U_rec differs from the audit's U at x_rec by up to 0.073
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s17.json: logged regret differs from (audit optimum − audit U) by up to 0.0383 (1.02 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s18.json: logged U_rec differs from the audit's U at x_rec by up to 0.0814
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s18.json: logged regret differs from (audit optimum − audit U) by up to 0.0466 (1.25 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s19.json: logged U_rec differs from the audit's U at x_rec by up to 0.0809
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s19.json: logged regret differs from (audit optimum − audit U) by up to 0.0462 (1.23 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s2.json: logged U_rec differs from the audit's U at x_rec by up to 0.136
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.102 (2.71 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s3.json: logged U_rec differs from the audit's U at x_rec by up to 0.0781
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.0434 (1.16 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s4.json: logged U_rec differs from the audit's U at x_rec by up to 0.136
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.102 (2.72 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s5.json: logged U_rec differs from the audit's U at x_rec by up to 0.0477
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.0129 (0.345 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s6.json: logged U_rec differs from the audit's U at x_rec by up to 0.0843
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.0495 (1.32 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s7.json: logged U_rec differs from the audit's U at x_rec by up to 0.11
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.0749 (2 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s8.json: logged U_rec differs from the audit's U at x_rec by up to 0.11
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.075 (2 s)
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s9.json: logged U_rec differs from the audit's U at x_rec by up to 0.0635
- **FAIL** RE37_chebyshev_bump_lam1_dnat_01ca7d__sim_design_composite_v2_beta1__b120__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.0287 (0.768 s)
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.2/b120: no BOPE floor — argmax of g∘h has regret 0.00 s under U; this task cannot separate methods that learn a from BOPE
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.2/b120: boundary optimum — 4/4 coordinates of x* on a bound; best cube corner has regret 0.0 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.2/b120: 5 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0000, centre 0.2091, BOPE floor 0.0000)
  - bope (0.0011, n = 20): best corner; ours_v2_beta1 (0.1904, n = 20): best corner, best of 258 random, BOPE floor; pbo_eubo (0.1896, n = 20): best corner, best of 240 random, BOPE floor; pbo_v2_beta1 (0.1911, n = 20): best corner, best of 240 random, BOPE floor; sim_design_composite_v2_beta1 (0.1912, n = 20): best corner, best of 267 random, BOPE floor
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.3/b120: no BOPE floor — argmax of g∘h has regret 0.00 s under U; this task cannot separate methods that learn a from BOPE
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.3/b120: boundary optimum — 4/4 coordinates of x* on a bound; best cube corner has regret 0.0 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.3/b120: 5 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0000, centre 0.2091, BOPE floor 0.0000)
  - bope (0.0011, n = 20): best corner; ours_v2_beta1 (0.1948, n = 20): best corner, best of 260 random, BOPE floor; pbo_eubo (0.1767, n = 20): best corner, best of 240 random, BOPE floor; pbo_v2_beta1 (0.1861, n = 20): best corner, best of 240 random, BOPE floor; sim_design_composite_v2_beta1 (0.1902, n = 20): best corner, best of 266 random, BOPE floor
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.4/b120: no BOPE floor — argmax of g∘h has regret 0.00 s under U; this task cannot separate methods that learn a from BOPE
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.4/b120: boundary optimum — 4/4 coordinates of x* on a bound; best cube corner has regret 0.0 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.4/b120: 5 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0000, centre 0.2091, BOPE floor 0.0000)
  - bope (8.6e-05, n = 20): best corner; ours_v2_beta1 (0.1982, n = 20): best corner, best of 263 random, BOPE floor; pbo_eubo (0.2004, n = 20): best corner, best of 240 random, BOPE floor; pbo_v2_beta1 (0.1834, n = 20): best corner, best of 240 random, BOPE floor; sim_design_composite_v2_beta1 (0.1955, n = 20): best corner, best of 262 random, BOPE floor
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.2/b120: no BOPE floor — argmax of g∘h has regret 0.00 s under U; this task cannot separate methods that learn a from BOPE
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.2/b120: boundary optimum — 2/4 coordinates of x* on a bound; best cube corner has regret 3.5 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.2/b120: near-deterministic human — sd(U)/s = 9.1, range(U)/s = 50, random pairs answered against the true order 4.2 % of the time; latent variance 83 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.2/b120: 4 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0295, centre 0.0985, BOPE floor 0.0000)
  - ours_v2_beta1 (0.0118, n = 20): BOPE floor; pbo_eubo (0.0103, n = 20): BOPE floor; pbo_v2_beta1 (0.0091, n = 20): BOPE floor; sim_design_composite_v2_beta1 (0.0111, n = 20): BOPE floor
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b120: no BOPE floor — argmax of g∘h has regret 0.00 s under U; this task cannot separate methods that learn a from BOPE
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b120: boundary optimum — 2/4 coordinates of x* on a bound; best cube corner has regret 1.8 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b120: 4 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0295, centre 0.0985, BOPE floor 0.0000)
  - ours_v2_beta1 (0.0111, n = 20): BOPE floor; pbo_eubo (0.0129, n = 20): best of 240 random, BOPE floor; pbo_v2_beta1 (0.0108, n = 20): BOPE floor; sim_design_composite_v2_beta1 (0.0136, n = 20): best of 272 random, BOPE floor
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.4/b120: no BOPE floor — argmax of g∘h has regret 0.00 s under U; this task cannot separate methods that learn a from BOPE
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.4/b120: boundary optimum — 2/4 coordinates of x* on a bound; best cube corner has regret 0.8 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.4/b120: 4 method(s) do not beat a trivial reference level in mean final regret (best corner 0.0295, centre 0.0985, BOPE floor 0.0000)
  - ours_v2_beta1 (0.0160, n = 20): best of 268 random, BOPE floor; pbo_eubo (0.0224, n = 20): best of 240 random, BOPE floor; pbo_v2_beta1 (0.0139, n = 20): best of 240 random, BOPE floor; sim_design_composite_v2_beta1 (0.0133, n = 20): best of 271 random, BOPE floor
- **NA** normalisation ranges (lo, hi), the lift matrix and the cached x_opt are not in the logs; ranges were read from the config file given to the audit
- **INFO** recomputed: U at 14400 recommendations (max |diff| 6.1e-01), 14400 regrets (max 3.6e-01), 15261 simulation outputs (max 0.0e+00), 0 oracle values (max 0.0e+00)
- **PASS** RE33: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00)
- **PASS** RE37: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00)
- **PASS** RE33/chebyshev/bump/lam=1/native/err=0.2/b120: logged noise_scale_s equals the audit's recomputation (0.01348979829)
- **PASS** RE33/chebyshev/bump/lam=1/native/err=0.2/b120: logged std_g equals the audit's recomputation (0.1003787061)
- **PASS** RE33/chebyshev/bump/lam=1/native/err=0.3/b120: logged noise_scale_s equals the audit's recomputation (0.02696442769)
- **PASS** RE33/chebyshev/bump/lam=1/native/err=0.3/b120: logged std_g equals the audit's recomputation (0.1003787061)
- **PASS** RE33/chebyshev/bump/lam=1/native/err=0.4/b120: logged noise_scale_s equals the audit's recomputation (0.06242547591)
- **PASS** RE33/chebyshev/bump/lam=1/native/err=0.4/b120: logged std_g equals the audit's recomputation (0.1003787061)
- **PASS** RE37/chebyshev/bump/lam=1/native/err=0.2/b120: logged noise_scale_s equals the audit's recomputation (0.008429630845)
- **PASS** RE37/chebyshev/bump/lam=1/native/err=0.2/b120: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/bump/lam=1/native/err=0.3/b120: logged noise_scale_s equals the audit's recomputation (0.01644472828)
- **PASS** RE37/chebyshev/bump/lam=1/native/err=0.3/b120: logged std_g equals the audit's recomputation (0.07662820271)
- **PASS** RE37/chebyshev/bump/lam=1/native/err=0.4/b120: logged noise_scale_s equals the audit's recomputation (0.03743917998)
- **PASS** RE37/chebyshev/bump/lam=1/native/err=0.4/b120: logged std_g equals the audit's recomputation (0.07662820271)

**Reference levels per task (regret in U units and in noise scales s; all from the audit's own optimum)**

| task | s | sd(U)/s | BT error, random pairs | x* coords on bound | BOPE floor | best corner | centre |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=1/native/err=0.2/b120 | 0.01349 | 7.4 | 5.2 % | 4/4 | 0.0000 (0.0 s) | 0.0000 (0.0 s) | 0.2091 (16 s) |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b120 | 0.02696 | 3.7 | 10.1 % | 4/4 | 0.0000 (0.0 s) | 0.0000 (0.0 s) | 0.2091 (8 s) |
| RE33/chebyshev/bump/lam=1/native/err=0.4/b120 | 0.06243 | 1.6 | 20.3 % | 4/4 | 0.0000 (0.0 s) | 0.0000 (0.0 s) | 0.2091 (3 s) |
| RE37/chebyshev/bump/lam=1/native/err=0.2/b120 | 0.00843 | 9.1 | 4.2 % | 2/4 | 0.0000 (0.0 s) | 0.0295 (3.5 s) | 0.0985 (12 s) |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b120 | 0.01644 | 4.7 | 8.1 % | 2/4 | 0.0000 (0.0 s) | 0.0295 (1.8 s) | 0.0985 (6 s) |
| RE37/chebyshev/bump/lam=1/native/err=0.4/b120 | 0.03744 | 2.1 | 16.7 % | 2/4 | 0.0000 (0.0 s) | 0.0295 (0.8 s) | 0.0985 (3 s) |

**Methods against the reference levels (design count N = N_S + 2 N_D; 'seeds below' = seeds whose final regret is below the level)**

| task | method | seeds | mean final regret | N | E[best of N random] | seeds below best corner | seeds below BOPE floor | levels NOT beaten in mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=1/native/err=0.2/b120 | bope | 20 | 0.0011 | 70 | 0.0671 | 0/20 | 0/20 | best corner |
| RE33/chebyshev/bump/lam=1/native/err=0.2/b120 | ours_v2_beta1 | 20 | 0.1904 | 258 | 0.0475 | 0/20 | 0/20 | best corner, best of 258 random, BOPE floor |
| RE33/chebyshev/bump/lam=1/native/err=0.2/b120 | pbo_eubo | 20 | 0.1896 | 240 | 0.0484 | 0/20 | 0/20 | best corner, best of 240 random, BOPE floor |
| RE33/chebyshev/bump/lam=1/native/err=0.2/b120 | pbo_v2_beta1 | 20 | 0.1911 | 240 | 0.0484 | 0/20 | 0/20 | best corner, best of 240 random, BOPE floor |
| RE33/chebyshev/bump/lam=1/native/err=0.2/b120 | sim_design_composite_v2_beta1 | 20 | 0.1912 | 267 | 0.0471 | 0/20 | 0/20 | best corner, best of 267 random, BOPE floor |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b120 | bope | 20 | 0.0011 | 70 | 0.0671 | 0/20 | 0/20 | best corner |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b120 | ours_v2_beta1 | 20 | 0.1948 | 260 | 0.0474 | 0/20 | 0/20 | best corner, best of 260 random, BOPE floor |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b120 | pbo_eubo | 20 | 0.1767 | 240 | 0.0484 | 0/20 | 0/20 | best corner, best of 240 random, BOPE floor |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b120 | pbo_v2_beta1 | 20 | 0.1861 | 240 | 0.0484 | 0/20 | 0/20 | best corner, best of 240 random, BOPE floor |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b120 | sim_design_composite_v2_beta1 | 20 | 0.1902 | 266 | 0.0472 | 0/20 | 0/20 | best corner, best of 266 random, BOPE floor |
| RE33/chebyshev/bump/lam=1/native/err=0.4/b120 | bope | 20 | 8.6e-05 | 70 | 0.0671 | 0/20 | 0/20 | best corner |
| RE33/chebyshev/bump/lam=1/native/err=0.4/b120 | ours_v2_beta1 | 20 | 0.1982 | 263 | 0.0473 | 0/20 | 0/20 | best corner, best of 263 random, BOPE floor |
| RE33/chebyshev/bump/lam=1/native/err=0.4/b120 | pbo_eubo | 20 | 0.2004 | 240 | 0.0484 | 0/20 | 0/20 | best corner, best of 240 random, BOPE floor |
| RE33/chebyshev/bump/lam=1/native/err=0.4/b120 | pbo_v2_beta1 | 20 | 0.1834 | 240 | 0.0484 | 0/20 | 0/20 | best corner, best of 240 random, BOPE floor |
| RE33/chebyshev/bump/lam=1/native/err=0.4/b120 | sim_design_composite_v2_beta1 | 20 | 0.1955 | 262 | 0.0473 | 0/20 | 0/20 | best corner, best of 262 random, BOPE floor |
| RE37/chebyshev/bump/lam=1/native/err=0.2/b120 | bope | 20 | 0.0010 | 70 | 0.0208 | 20/20 | 0/20 | – |
| RE37/chebyshev/bump/lam=1/native/err=0.2/b120 | ours_v2_beta1 | 20 | 0.0118 | 263 | 0.0121 | 20/20 | 0/20 | BOPE floor |
| RE37/chebyshev/bump/lam=1/native/err=0.2/b120 | pbo_eubo | 20 | 0.0103 | 240 | 0.0125 | 20/20 | 0/20 | BOPE floor |
| RE37/chebyshev/bump/lam=1/native/err=0.2/b120 | pbo_v2_beta1 | 20 | 0.0091 | 240 | 0.0125 | 20/20 | 0/20 | BOPE floor |
| RE37/chebyshev/bump/lam=1/native/err=0.2/b120 | sim_design_composite_v2_beta1 | 20 | 0.0111 | 271 | 0.0119 | 20/20 | 0/20 | BOPE floor |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b120 | bope | 20 | 0.0017 | 70 | 0.0208 | 20/20 | 0/20 | – |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b120 | ours_v2_beta1 | 20 | 0.0111 | 260 | 0.0121 | 20/20 | 0/20 | BOPE floor |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b120 | pbo_eubo | 20 | 0.0129 | 240 | 0.0125 | 20/20 | 0/20 | best of 240 random, BOPE floor |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b120 | pbo_v2_beta1 | 20 | 0.0108 | 240 | 0.0125 | 20/20 | 0/20 | BOPE floor |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b120 | sim_design_composite_v2_beta1 | 20 | 0.0136 | 272 | 0.0119 | 18/20 | 0/20 | best of 272 random, BOPE floor |
| RE37/chebyshev/bump/lam=1/native/err=0.4/b120 | bope | 20 | 0.0063 | 70 | 0.0208 | 19/20 | 0/20 | – |
| RE37/chebyshev/bump/lam=1/native/err=0.4/b120 | ours_v2_beta1 | 20 | 0.0160 | 268 | 0.0120 | 18/20 | 0/20 | best of 268 random, BOPE floor |
| RE37/chebyshev/bump/lam=1/native/err=0.4/b120 | pbo_eubo | 20 | 0.0224 | 240 | 0.0125 | 15/20 | 0/20 | best of 240 random, BOPE floor |
| RE37/chebyshev/bump/lam=1/native/err=0.4/b120 | pbo_v2_beta1 | 20 | 0.0139 | 240 | 0.0125 | 19/20 | 0/20 | best of 240 random, BOPE floor |
| RE37/chebyshev/bump/lam=1/native/err=0.4/b120 | sim_design_composite_v2_beta1 | 20 | 0.0133 | 271 | 0.0119 | 20/20 | 0/20 | best of 271 random, BOPE floor |

## B. Simulated human (calibration, orientation, dependence, query quality) — FAIL

- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.2/b120: ours_v2_beta1 [D] n = 2290: labels not calibrated to the stated model (obs 0.520 vs exp 0.483, z = +4.9, p = 9.6e-07); noise scale inconsistent with s: fitted 1/s multiplier 0.05 (LR p = 0.0e+00)
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.2/b120: pbo_eubo [D] n = 2400: noise scale inconsistent with s: fitted 1/s multiplier 0.11 (LR p = 0.0e+00)
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.2/b120: pbo_v2_beta1 [D] n = 2400: noise scale inconsistent with s: fitted 1/s multiplier 0.04 (LR p = 0.0e+00)
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.2/b120: sim_design_composite_v2_beta1 [D] n = 2400: noise scale inconsistent with s: fitted 1/s multiplier 0.03 (LR p = 0.0e+00)
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b120: ours_v2_beta1 [D] n = 2337: labels not calibrated to the stated model (obs 0.519 vs exp 0.469, z = +6.0, p = 2.1e-09); noise scale inconsistent with s: fitted 1/s multiplier 0.08 (LR p = 0.0e+00)
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b120: pbo_eubo [D] n = 2400: noise scale inconsistent with s: fitted 1/s multiplier 0.26 (LR p = 3.7e-221)
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b120: pbo_v2_beta1 [D] n = 2400: noise scale inconsistent with s: fitted 1/s multiplier 0.07 (LR p = 0.0e+00)
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.3/b120: sim_design_composite_v2_beta1 [D] n = 2400: noise scale inconsistent with s: fitted 1/s multiplier 0.06 (LR p = 0.0e+00)
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.4/b120: ours_v2_beta1 [D] n = 2349: noise scale inconsistent with s: fitted 1/s multiplier 0.18 (LR p = 4.5e-118)
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.4/b120: pbo_eubo [D] n = 2400: noise scale inconsistent with s: fitted 1/s multiplier 0.40 (LR p = 2.7e-65)
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.4/b120: pbo_v2_beta1 [D] n = 2400: labels not calibrated to the stated model (obs 0.520 vs exp 0.482, z = +4.4, p = 1.2e-05); noise scale inconsistent with s: fitted 1/s multiplier 0.14 (LR p = 3.0e-206)
- **FAIL** RE33/chebyshev/bump/lam=1/native/err=0.4/b120: sim_design_composite_v2_beta1 [D] n = 2400: calibration borderline (z = +3.4, Bonferroni p = 0.029); noise scale inconsistent with s: fitted 1/s multiplier 0.19 (LR p = 5.0e-130)
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.2/b120: ours_v2_beta1 [D] n = 2338: calibration borderline (z = +3.3, Bonferroni p = 0.030); noise scale inconsistent with s: fitted 1/s multiplier 0.17 (LR p = 8.4e-225)
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.2/b120: pbo_eubo [D] n = 2400: noise scale inconsistent with s: fitted 1/s multiplier 0.45 (LR p = 9.1e-25)
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.2/b120: pbo_v2_beta1 [D] n = 2400: noise scale inconsistent with s: fitted 1/s multiplier 0.19 (LR p = 3.1e-213)
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.2/b120: sim_design_composite_v2_beta1 [D] n = 2400: noise scale inconsistent with s: fitted 1/s multiplier 0.18 (LR p = 1.1e-207)
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b120: ours_v2_beta1 [D] n = 2328: calibration borderline (z = +3.7, Bonferroni p = 0.008); noise scale inconsistent with s: fitted 1/s multiplier 0.32 (LR p = 3.7e-73)
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b120: pbo_v2_beta1 [D] n = 2400: noise scale inconsistent with s: fitted 1/s multiplier 0.36 (LR p = 1.3e-59)
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.3/b120: sim_design_composite_v2_beta1 [D] n = 2400: noise scale inconsistent with s: fitted 1/s multiplier 0.27 (LR p = 1.1e-108)
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.4/b120: ours_v2_beta1 [D] n = 2339: noise scale inconsistent with s: fitted 1/s multiplier 0.67 (LR p = 8.8e-07)
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.4/b120: pbo_v2_beta1 [D] n = 2400: noise scale inconsistent with s: fitted 1/s multiplier 0.62 (LR p = 1.1e-11)
- **FAIL** RE37/chebyshev/bump/lam=1/native/err=0.4/b120: sim_design_composite_v2_beta1 [D] n = 2400: noise scale inconsistent with s: fitted 1/s multiplier 0.65 (LR p = 5.3e-10)
- **FAIL** all D-comparisons pooled (n = 57181): z = +12.45, p = 1.48e-35
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.2/b120: ours_v2_beta1 [D] 20 % of pairs repeat an earlier pair of the same run
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.2/b120: ours_v2_beta1 [O] 37 % of pairs repeat an earlier pair of the same run
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.2/b120: sim_design_composite_v2_beta1 [D] 22 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.2/b120: sim_design_composite_v2_beta1 [D] 23 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b120: pbo_eubo [D] n = 2400: noise scale borderline: fitted multiplier 0.78 (LR p = 6.6e-04)
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b120: sim_design_composite_v2_beta1 [D] 21 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.4/b120: ours_v2_beta1 [D] 20 % of pairs repeat an earlier pair of the same run
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.2/b120: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 97 % (median |gap| 34.3 s); ours_v2_beta1 [O] 90 % (median |gap| 10.5 s); pbo_eubo [D] 54 % (median |gap| 3.7 s)
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.3/b120: for 2 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 89 % (median |gap| 17.0 s); ours_v2_beta1 [O] 52 % (median |gap| 3.6 s)
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.4/b120: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 68 % (median |gap| 6.4 s)
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.2/b120: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 90 % (median |gap| 28.6 s); ours_v2_beta1 [O] 89 % (median |gap| 19.6 s); pbo_eubo [D] 78 % (median |gap| 22.4 s)
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b120: for 3 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 83 % (median |gap| 14.4 s); ours_v2_beta1 [O] 90 % (median |gap| 10.1 s); pbo_eubo [D] 64 % (median |gap| 9.4 s)
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.4/b120: for 2 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - bope [O] 59 % (median |gap| 4.6 s); pbo_eubo [D] 53 % (median |gap| 3.7 s)
- PASS × 14 (e.g. RE33/chebyshev/bump/lam=1/native/err=0.2/b120: bope [O] n = 2400: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.25, agreement 0.994 vs expected 0.995, scale multiplier 0.96))
- **PASS** all O-comparisons pooled (n = 14819): z = +1.20, p = 0.228

**Simulated human: calibration, orientation, dependence (per task, method, query type)**

| task | method | type | n | observed P(first) | expected | z | agreement with true order (obs / exp) | fitted 1/s multiplier | dependence on a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=1/native/err=0.2/b120 | bope | O | 2400 | 0.507 | 0.506 | +0.25 (MC) | 0.994 / 0.995 | 0.96 (p=0.75) | weight of a: 10.00 (should be 0; LR p = 1; logL(g) − logL(g + a) = +0.0) |
| RE33/chebyshev/bump/lam=1/native/err=0.2/b120 | ours_v2_beta1 | D | 2290 | 0.520 | 0.483 | +4.90 (z) | 0.531 / 0.811 | 0.05 (p=0) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE33/chebyshev/bump/lam=1/native/err=0.2/b120 | ours_v2_beta1 | O | 110 | 0.418 | 0.421 | -0.25 (MC) | 0.964 / 0.977 | 0.73 (p=0.44) | weight of a: 10.00 (should be 0; LR p = 1; logL(g) − logL(g + a) = +0.0) |
| RE33/chebyshev/bump/lam=1/native/err=0.2/b120 | pbo_eubo | D | 2400 | 0.504 | 0.497 | +1.18 (z) | 0.621 / 0.885 | 0.11 (p=0) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE33/chebyshev/bump/lam=1/native/err=0.2/b120 | pbo_v2_beta1 | D | 2400 | 0.515 | 0.499 | +2.42 (z) | 0.528 / 0.853 | 0.04 (p=0) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE33/chebyshev/bump/lam=1/native/err=0.2/b120 | sim_design_composite_v2_beta1 | D | 2400 | 0.507 | 0.491 | +2.31 (z) | 0.504 / 0.825 | 0.03 (p=0) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b120 | bope | O | 2400 | 0.502 | 0.499 | +0.95 (z) | 0.980 / 0.977 | 1.17 (p=0.12) | weight of a: 10.00 (should be 0; LR p = 1; logL(g) − logL(g + a) = +0.0) |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b120 | ours_v2_beta1 | D | 2337 | 0.519 | 0.469 | +5.99 (z) | 0.531 / 0.738 | 0.08 (p=0) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b120 | ours_v2_beta1 | O | 63 | 0.476 | 0.448 | +0.69 (MC) | 0.794 / 0.826 | 0.82 (p=0.61) | weight of a: 10.00 (should be 0; LR p = 1; logL(g) − logL(g + a) = +0.0) |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b120 | pbo_eubo | D | 2400 | 0.507 | 0.501 | +0.91 (z) | 0.660 / 0.817 | 0.26 (p=3.7e-221) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b120 | pbo_v2_beta1 | D | 2400 | 0.505 | 0.482 | +3.12 (z) | 0.529 / 0.799 | 0.07 (p=0) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b120 | sim_design_composite_v2_beta1 | D | 2400 | 0.506 | 0.490 | +1.98 (z) | 0.523 / 0.754 | 0.06 (p=0) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE33/chebyshev/bump/lam=1/native/err=0.4/b120 | bope | O | 2400 | 0.504 | 0.506 | -0.35 (z) | 0.913 / 0.898 | 1.09 (p=0.23) | weight of a: 10.00 (should be 0; LR p = 1; logL(g) − logL(g + a) = +0.0) |
| RE33/chebyshev/bump/lam=1/native/err=0.4/b120 | ours_v2_beta1 | D | 2349 | 0.514 | 0.492 | +2.39 (z) | 0.536 / 0.660 | 0.18 (p=4.5e-118) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE33/chebyshev/bump/lam=1/native/err=0.4/b120 | ours_v2_beta1 | O | 51 | 0.431 | 0.420 | +0.24 (MC) | 0.843 / 0.823 | 0.85 (p=0.58) | weight of a: 10.00 (should be 0; LR p = 1; logL(g) − logL(g + a) = +0.0) |
| RE33/chebyshev/bump/lam=1/native/err=0.4/b120 | pbo_eubo | D | 2400 | 0.522 | 0.502 | +2.33 (z) | 0.586 / 0.705 | 0.40 (p=2.7e-65) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE33/chebyshev/bump/lam=1/native/err=0.4/b120 | pbo_v2_beta1 | D | 2400 | 0.520 | 0.482 | +4.37 (z) | 0.538 / 0.710 | 0.14 (p=3e-206) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE33/chebyshev/bump/lam=1/native/err=0.4/b120 | sim_design_composite_v2_beta1 | D | 2400 | 0.509 | 0.478 | +3.35 (z) | 0.534 / 0.668 | 0.19 (p=5e-130) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE37/chebyshev/bump/lam=1/native/err=0.2/b120 | bope | O | 2400 | 0.501 | 0.502 | -0.28 (z) | 0.967 / 0.969 | 1.03 (p=0.83) | weight of a: 10.00 (should be 0; LR p = 1; logL(g) − logL(g + a) = +0.0) |
| RE37/chebyshev/bump/lam=1/native/err=0.2/b120 | ours_v2_beta1 | D | 2338 | 0.530 | 0.501 | +3.35 (z) | 0.580 / 0.723 | 0.17 (p=8.4e-225) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE37/chebyshev/bump/lam=1/native/err=0.2/b120 | ours_v2_beta1 | O | 62 | 0.516 | 0.511 | +0.35 (MC) | 0.984 / 0.980 | 1.68 (p=0.43) | weight of a: 10.00 (should be 0; LR p = 1; logL(g) − logL(g + a) = +0.0) |
| RE37/chebyshev/bump/lam=1/native/err=0.2/b120 | pbo_eubo | D | 2400 | 0.514 | 0.513 | +0.10 (z) | 0.913 / 0.934 | 0.45 (p=9.1e-25) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE37/chebyshev/bump/lam=1/native/err=0.2/b120 | pbo_v2_beta1 | D | 2400 | 0.517 | 0.507 | +1.27 (z) | 0.613 / 0.723 | 0.19 (p=3.1e-213) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE37/chebyshev/bump/lam=1/native/err=0.2/b120 | sim_design_composite_v2_beta1 | D | 2400 | 0.524 | 0.503 | +2.60 (z) | 0.596 / 0.732 | 0.18 (p=1.1e-207) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b120 | bope | O | 2400 | 0.498 | 0.496 | +0.58 (z) | 0.945 / 0.943 | 1.06 (p=0.59) | weight of a: 10.00 (should be 0; LR p = 1; logL(g) − logL(g + a) = +0.0) |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b120 | ours_v2_beta1 | D | 2328 | 0.527 | 0.494 | +3.68 (z) | 0.589 / 0.679 | 0.32 (p=3.7e-73) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b120 | ours_v2_beta1 | O | 72 | 0.542 | 0.537 | +0.29 (MC) | 1.000 / 0.968 | 20.00 (p=0.026) | weight of a: 10.00 (should be 0; LR p = 1; logL(g) − logL(g + a) = +0.0) |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b120 | pbo_eubo | D | 2400 | 0.519 | 0.509 | +1.82 (z) | 0.862 / 0.875 | 0.78 (p=0.00066) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b120 | pbo_v2_beta1 | D | 2400 | 0.532 | 0.503 | +3.17 (z) | 0.603 / 0.675 | 0.36 (p=1.3e-59) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b120 | sim_design_composite_v2_beta1 | D | 2400 | 0.514 | 0.500 | +1.70 (z) | 0.620 / 0.701 | 0.27 (p=1.1e-108) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE37/chebyshev/bump/lam=1/native/err=0.4/b120 | bope | O | 2400 | 0.512 | 0.506 | +1.06 (z) | 0.860 / 0.854 | 1.00 (p=0.98) | weight of a: 10.00 (should be 0; LR p = 1; logL(g) − logL(g + a) = +0.0) |
| RE37/chebyshev/bump/lam=1/native/err=0.4/b120 | ours_v2_beta1 | D | 2339 | 0.516 | 0.495 | +2.19 (z) | 0.587 / 0.609 | 0.67 (p=8.8e-07) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE37/chebyshev/bump/lam=1/native/err=0.4/b120 | ours_v2_beta1 | O | 61 | 0.590 | 0.508 | +1.88 (MC) | 0.754 / 0.801 | 0.88 (p=0.67) | weight of a: 10.00 (should be 0; LR p = 1; logL(g) − logL(g + a) = +0.0) |
| RE37/chebyshev/bump/lam=1/native/err=0.4/b120 | pbo_eubo | D | 2400 | 0.500 | 0.503 | -0.46 (z) | 0.827 / 0.825 | 1.18 (p=0.012) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE37/chebyshev/bump/lam=1/native/err=0.4/b120 | pbo_v2_beta1 | D | 2400 | 0.528 | 0.510 | +1.86 (z) | 0.595 / 0.631 | 0.62 (p=1.1e-11) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |
| RE37/chebyshev/bump/lam=1/native/err=0.4/b120 | sim_design_composite_v2_beta1 | D | 2400 | 0.517 | 0.490 | +2.84 (z) | 0.590 / 0.640 | 0.65 (p=5.3e-10) | weight of a: 10.00 (should be 1; LR p = 1; logL(U) − logL(g∘h only) = +0.0) |

**Query quality**

| task | method | type | n | foregone (|gap| > 3 s) | median |gap| / s | near-duplicate | repeated pair | comparison designs on a cube vertex |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=1/native/err=0.2/b120 | bope | O | 2400 | 97 % | 34.3 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump/lam=1/native/err=0.2/b120 | ours_v2_beta1 | D | 2290 | 34 % | 1.6 | 0.0 % | 20 % | 0 % |
| RE33/chebyshev/bump/lam=1/native/err=0.2/b120 | ours_v2_beta1 | O | 110 | 90 % | 10.5 | 0.0 % | 37 % | – |
| RE33/chebyshev/bump/lam=1/native/err=0.2/b120 | pbo_eubo | D | 2400 | 54 % | 3.7 | 0.0 % | 0 % | 10 % |
| RE33/chebyshev/bump/lam=1/native/err=0.2/b120 | pbo_v2_beta1 | D | 2400 | 42 % | 2.3 | 0.0 % | 13 % | 0 % |
| RE33/chebyshev/bump/lam=1/native/err=0.2/b120 | sim_design_composite_v2_beta1 | D | 2400 | 36 % | 1.9 | 0.0 % | 22 % | 0 % |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b120 | bope | O | 2400 | 89 % | 17.0 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b120 | ours_v2_beta1 | D | 2337 | 21 % | 0.8 | 0.0 % | 17 % | 0 % |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b120 | ours_v2_beta1 | O | 63 | 52 % | 3.6 | 0.0 % | 11 % | – |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b120 | pbo_eubo | D | 2400 | 39 % | 1.7 | 0.0 % | 0 % | 5 % |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b120 | pbo_v2_beta1 | D | 2400 | 28 % | 1.4 | 0.0 % | 10 % | 0 % |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b120 | sim_design_composite_v2_beta1 | D | 2400 | 24 % | 1.0 | 0.0 % | 18 % | 0 % |
| RE33/chebyshev/bump/lam=1/native/err=0.4/b120 | bope | O | 2400 | 68 % | 6.4 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump/lam=1/native/err=0.4/b120 | ours_v2_beta1 | D | 2349 | 9 % | 0.4 | 0.0 % | 15 % | 0 % |
| RE33/chebyshev/bump/lam=1/native/err=0.4/b120 | ours_v2_beta1 | O | 51 | 45 % | 2.4 | 0.0 % | 0 % | – |
| RE33/chebyshev/bump/lam=1/native/err=0.4/b120 | pbo_eubo | D | 2400 | 14 % | 0.6 | 0.0 % | 0 % | 4 % |
| RE33/chebyshev/bump/lam=1/native/err=0.4/b120 | pbo_v2_beta1 | D | 2400 | 13 % | 0.7 | 0.0 % | 13 % | 0 % |
| RE33/chebyshev/bump/lam=1/native/err=0.4/b120 | sim_design_composite_v2_beta1 | D | 2400 | 9 % | 0.4 | 0.0 % | 14 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.2/b120 | bope | O | 2400 | 90 % | 28.6 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump/lam=1/native/err=0.2/b120 | ours_v2_beta1 | D | 2338 | 21 % | 0.6 | 0.0 % | 20 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.2/b120 | ours_v2_beta1 | O | 62 | 89 % | 19.6 | 0.0 % | 13 % | – |
| RE37/chebyshev/bump/lam=1/native/err=0.2/b120 | pbo_eubo | D | 2400 | 78 % | 22.4 | 0.0 % | 0 % | 15 % |
| RE37/chebyshev/bump/lam=1/native/err=0.2/b120 | pbo_v2_beta1 | D | 2400 | 23 % | 0.6 | 0.0 % | 14 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.2/b120 | sim_design_composite_v2_beta1 | D | 2400 | 23 % | 0.7 | 0.0 % | 23 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b120 | bope | O | 2400 | 83 % | 14.4 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b120 | ours_v2_beta1 | D | 2328 | 12 % | 0.4 | 0.0 % | 16 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b120 | ours_v2_beta1 | O | 72 | 90 % | 10.1 | 0.0 % | 6 % | – |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b120 | pbo_eubo | D | 2400 | 64 % | 9.4 | 0.0 % | 0 % | 15 % |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b120 | pbo_v2_beta1 | D | 2400 | 14 % | 0.4 | 0.0 % | 16 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b120 | sim_design_composite_v2_beta1 | D | 2400 | 21 % | 0.5 | 0.0 % | 21 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.4/b120 | bope | O | 2400 | 59 % | 4.6 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump/lam=1/native/err=0.4/b120 | ours_v2_beta1 | D | 2339 | 6 % | 0.2 | 0.0 % | 20 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.4/b120 | ours_v2_beta1 | O | 61 | 44 % | 2.2 | 0.0 % | 0 % | – |
| RE37/chebyshev/bump/lam=1/native/err=0.4/b120 | pbo_eubo | D | 2400 | 53 % | 3.7 | 0.0 % | 0 % | 14 % |
| RE37/chebyshev/bump/lam=1/native/err=0.4/b120 | pbo_v2_beta1 | D | 2400 | 7 % | 0.3 | 0.0 % | 14 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.4/b120 | sim_design_composite_v2_beta1 | D | 2400 | 10 % | 0.3 | 0.0 % | 19 % | 0 % |

**Binned reliability, all O-comparisons in the directory**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 5792 | 0.001 | 0.001 | +0.79 |
| [0.02, 0.10) | 306 | 0.052 | 0.036 | -1.24 |
| [0.10, 0.30) | 454 | 0.211 | 0.214 | +0.15 |
| [0.30, 0.50) | 841 | 0.407 | 0.396 | -0.67 |
| [0.50, 0.70) | 840 | 0.592 | 0.627 | +2.12 |
| [0.70, 0.90) | 433 | 0.792 | 0.824 | +1.67 |
| [0.90, 0.98) | 287 | 0.948 | 0.937 | -0.83 |
| [0.98, 1.00) | 5866 | 0.999 | 0.999 | -0.17 |

**Binned reliability, all D-comparisons in the directory**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 6904 | 0.003 | 0.175 | +282.53 |
| [0.02, 0.10) | 2619 | 0.055 | 0.381 | +73.60 |
| [0.10, 0.30) | 5445 | 0.205 | 0.470 | +48.92 |
| [0.30, 0.50) | 13885 | 0.425 | 0.505 | +19.25 |
| [0.50, 0.70) | 13923 | 0.575 | 0.539 | -8.63 |
| [0.70, 0.90) | 5317 | 0.795 | 0.582 | -38.87 |
| [0.90, 0.98) | 2545 | 0.944 | 0.632 | -69.07 |
| [0.98, 1.00) | 6543 | 0.997 | 0.843 | -246.72 |

## C. Information access and budgets — WARN

- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.2/b120: simulation counts differ across simulator-based methods (mean N_S: {'bope': '70.0', 'ours_v2_beta1': '28.9', 'sim_design_composite_v2_beta1': '26.9'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.3/b120: simulation counts differ across simulator-based methods (mean N_S: {'bope': '70.0', 'ours_v2_beta1': '26.6', 'sim_design_composite_v2_beta1': '26.4'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.4/b120: simulation counts differ across simulator-based methods (mean N_S: {'bope': '70.0', 'ours_v2_beta1': '27.9', 'sim_design_composite_v2_beta1': '21.9'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.2/b120: simulation counts differ across simulator-based methods (mean N_S: {'bope': '70.0', 'ours_v2_beta1': '29.4', 'sim_design_composite_v2_beta1': '30.7'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b120: simulation counts differ across simulator-based methods (mean N_S: {'bope': '70.0', 'ours_v2_beta1': '27.5', 'sim_design_composite_v2_beta1': '31.7'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.4/b120: simulation counts differ across simulator-based methods (mean N_S: {'bope': '70.0', 'ours_v2_beta1': '33.6', 'sim_design_composite_v2_beta1': '31.4'}); a regret comparison at equal human budget is not at equal simulation budget
- **NA** λ-invariance of methods without design comparisons: no such method was run independently at two values of λ in this directory
- **PASS** per-run information access, counts and budgets: 0 violation(s) in 600 runs
- **PASS** initial designs identical across methods (and λ) for the same problem/dimension/seed: 40/40 (problem, seed) cells consistent

**Query counts per task and method (mean [min–max] over seeds)**

| task | method | runs | N_S | N_O | N_D |
| --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=1/native/err=0.2/b120 | bope | 20 | 70.0 [70–70] | 120.0 [120–120] | 0.0 [0–0] |
| RE33/chebyshev/bump/lam=1/native/err=0.2/b120 | ours_v2_beta1 | 20 | 28.9 [17–70] | 5.5 [0–74] | 114.5 [46–120] |
| RE33/chebyshev/bump/lam=1/native/err=0.2/b120 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 120.0 [120–120] |
| RE33/chebyshev/bump/lam=1/native/err=0.2/b120 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 120.0 [120–120] |
| RE33/chebyshev/bump/lam=1/native/err=0.2/b120 | sim_design_composite_v2_beta1 | 20 | 26.9 [15–70] | 0.0 [0–0] | 120.0 [120–120] |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b120 | bope | 20 | 70.0 [70–70] | 120.0 [120–120] | 0.0 [0–0] |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b120 | ours_v2_beta1 | 20 | 26.6 [15–39] | 3.1 [0–16] | 116.8 [104–120] |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b120 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 120.0 [120–120] |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b120 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 120.0 [120–120] |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b120 | sim_design_composite_v2_beta1 | 20 | 26.4 [13–70] | 0.0 [0–0] | 120.0 [120–120] |
| RE33/chebyshev/bump/lam=1/native/err=0.4/b120 | bope | 20 | 70.0 [70–70] | 120.0 [120–120] | 0.0 [0–0] |
| RE33/chebyshev/bump/lam=1/native/err=0.4/b120 | ours_v2_beta1 | 20 | 27.9 [16–70] | 2.5 [0–9] | 117.5 [111–120] |
| RE33/chebyshev/bump/lam=1/native/err=0.4/b120 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 120.0 [120–120] |
| RE33/chebyshev/bump/lam=1/native/err=0.4/b120 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 120.0 [120–120] |
| RE33/chebyshev/bump/lam=1/native/err=0.4/b120 | sim_design_composite_v2_beta1 | 20 | 21.9 [13–29] | 0.0 [0–0] | 120.0 [120–120] |
| RE37/chebyshev/bump/lam=1/native/err=0.2/b120 | bope | 20 | 70.0 [70–70] | 120.0 [120–120] | 0.0 [0–0] |
| RE37/chebyshev/bump/lam=1/native/err=0.2/b120 | ours_v2_beta1 | 20 | 29.4 [18–70] | 3.1 [0–16] | 116.9 [104–120] |
| RE37/chebyshev/bump/lam=1/native/err=0.2/b120 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 120.0 [120–120] |
| RE37/chebyshev/bump/lam=1/native/err=0.2/b120 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 120.0 [120–120] |
| RE37/chebyshev/bump/lam=1/native/err=0.2/b120 | sim_design_composite_v2_beta1 | 20 | 30.7 [17–70] | 0.0 [0–0] | 120.0 [120–120] |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b120 | bope | 20 | 70.0 [70–70] | 120.0 [120–120] | 0.0 [0–0] |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b120 | ours_v2_beta1 | 20 | 27.5 [17–70] | 3.6 [0–26] | 116.4 [94–120] |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b120 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 120.0 [120–120] |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b120 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 120.0 [120–120] |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b120 | sim_design_composite_v2_beta1 | 20 | 31.7 [20–70] | 0.0 [0–0] | 120.0 [120–120] |
| RE37/chebyshev/bump/lam=1/native/err=0.4/b120 | bope | 20 | 70.0 [70–70] | 120.0 [120–120] | 0.0 [0–0] |
| RE37/chebyshev/bump/lam=1/native/err=0.4/b120 | ours_v2_beta1 | 20 | 33.6 [18–70] | 3.0 [0–12] | 117.0 [108–120] |
| RE37/chebyshev/bump/lam=1/native/err=0.4/b120 | pbo_eubo | 20 | 0.0 [0–0] | 0.0 [0–0] | 120.0 [120–120] |
| RE37/chebyshev/bump/lam=1/native/err=0.4/b120 | pbo_v2_beta1 | 20 | 0.0 [0–0] | 0.0 [0–0] | 120.0 [120–120] |
| RE37/chebyshev/bump/lam=1/native/err=0.4/b120 | sim_design_composite_v2_beta1 | 20 | 31.4 [17–70] | 0.0 [0–0] | 120.0 [120–120] |

## D. Completeness, balance, mixtures — WARN

- **WARN** mixed engines in one directory: {'pilot': ['bope', 'pbo_eubo'], 'v2': ['ours_v2_beta1', 'pbo_v2_beta1', 'sim_design_composite_v2_beta1']}
- **WARN** run options vary within the directory: {'target_err': ['0.2', '0.3', '0.4']}
- **WARN** RE33/chebyshev/bump: 3 different noise scales s in one directory ([0.013489798294254464, 0.02696442768630616, 0.062425475908011736]): regret/s is not comparable across them
- **WARN** RE37/chebyshev/bump: 3 different noise scales s in one directory ([0.008429630845142462, 0.016444728277104706, 0.037439179984751304]): regret/s is not comparable across them
- **NA** no task list given (--tasks): cells or whole methods/problems that never produced a log cannot be detected, only imbalance among what is present
- **NA** code version (commit/hash of pmpbo) is not in the logs: mixed code versions can only be inferred from schema/engine/config differences. Log files were written over 26 min
- **PASS** 600/600 logs have the full checkpoint sequence
- **PASS** RE33/chebyshev/bump/lam=1/native/err=0.2/b120: 5 methods, identical seed set (20 seeds) for all
- **PASS** RE33/chebyshev/bump/lam=1/native/err=0.3/b120: 5 methods, identical seed set (20 seeds) for all
- **PASS** RE33/chebyshev/bump/lam=1/native/err=0.4/b120: 5 methods, identical seed set (20 seeds) for all
- **PASS** RE37/chebyshev/bump/lam=1/native/err=0.2/b120: 5 methods, identical seed set (20 seeds) for all
- **PASS** RE37/chebyshev/bump/lam=1/native/err=0.3/b120: 5 methods, identical seed set (20 seeds) for all
- **PASS** RE37/chebyshev/bump/lam=1/native/err=0.4/b120: 5 methods, identical seed set (20 seeds) for all
- **PASS** library versions: 1 distinct set(s)
- **PASS** one thread count (1) for all runs

**Seeds present per task and method**

| task | method | n | seeds | missing vs union |
| --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=1/native/err=0.2/b120 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump/lam=1/native/err=0.2/b120 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump/lam=1/native/err=0.2/b120 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump/lam=1/native/err=0.2/b120 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump/lam=1/native/err=0.2/b120 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b120 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b120 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b120 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b120 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b120 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump/lam=1/native/err=0.4/b120 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump/lam=1/native/err=0.4/b120 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump/lam=1/native/err=0.4/b120 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump/lam=1/native/err=0.4/b120 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE33/chebyshev/bump/lam=1/native/err=0.4/b120 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump/lam=1/native/err=0.2/b120 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump/lam=1/native/err=0.2/b120 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump/lam=1/native/err=0.2/b120 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump/lam=1/native/err=0.2/b120 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump/lam=1/native/err=0.2/b120 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b120 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b120 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b120 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b120 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b120 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump/lam=1/native/err=0.4/b120 | bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump/lam=1/native/err=0.4/b120 | ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump/lam=1/native/err=0.4/b120 | pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump/lam=1/native/err=0.4/b120 | pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |
| RE37/chebyshev/bump/lam=1/native/err=0.4/b120 | sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | – |

## E. Model health — WARN

- **WARN** pbo_eubo: fit exceptions 1, other fit events {'map_failed': 1}
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.2/b120: amplitude shrinkage at the final checkpoint for 4 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.18; ours_v2_beta1: slope_gh = 0.24; pbo_v2_beta1: slope_U = 0.39; sim_design_composite_v2_beta1: slope_gh = 0.19, slope_a = 0.45
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.3/b120: amplitude shrinkage at the final checkpoint for 2 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.35; sim_design_composite_v2_beta1: slope_gh = 0.44
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.4/b120: amplitude shrinkage at the final checkpoint for 1 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - sim_design_composite_v2_beta1: slope_gh = 0.50
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.2/b120: amplitude shrinkage at the final checkpoint for 4 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.16; ours_v2_beta1: slope_U = 0.27, slope_gh = 0.18, slope_a = 0.32; pbo_v2_beta1: slope_U = 0.18; sim_design_composite_v2_beta1: slope_U = 0.31, slope_gh = 0.22, slope_a = 0.38
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b120: amplitude shrinkage at the final checkpoint for 4 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - bope: slope_gh = 0.31; ours_v2_beta1: slope_U = 0.43, slope_gh = 0.33; pbo_v2_beta1: slope_U = 0.32; sim_design_composite_v2_beta1: slope_gh = 0.32
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.2/b120: bope — recommendation frozen (bit-identical) over the second half of the run in 95 % of runs
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.3/b120: bope — recommendation frozen (bit-identical) over the second half of the run in 90 % of runs
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.4/b120: bope — recommendation frozen (bit-identical) over the second half of the run in 80 % of runs
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.2/b120: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 4/20 seeds and identical recommendations at every checkpoint in 4/20 — the two settings do not differ in effect
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.3/b120: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 2/20 seeds and identical recommendations at every checkpoint in 2/20 — the two settings do not differ in effect
- **WARN** RE33/chebyshev/bump/lam=1/native/err=0.4/b120: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 2/20 seeds and identical recommendations at every checkpoint in 2/20 — the two settings do not differ in effect
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.2/b120: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 3/20 seeds and identical recommendations at every checkpoint in 3/20 — the two settings do not differ in effect
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.3/b120: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 4/20 seeds and identical recommendations at every checkpoint in 4/20 — the two settings do not differ in effect
- **WARN** RE37/chebyshev/bump/lam=1/native/err=0.4/b120: ours_v2_beta1 and sim_design_composite_v2_beta1 have identical comparison sequences in 3/20 seeds and identical recommendations at every checkpoint in 3/20 — the two settings do not differ in effect
- **NA** hyperparameter bounds/priors are not logged: pile-up at the directory-wide extreme is used as a proxy for 'at bound'
- **NA** identical-queries-across-λ: only one λ per method in this directory
- **NA** fields absent from the logs that would make model-health checks direct: `hyperparameters` (kernel hyperparameters after every fit, with their bounds/priors); `fit_log` (per-fit convergence flag, iterations, gradient norm); `env` (OMP/MKL thread env, hostname, device)
- **INFO** identical-trajectory test across methods done for every method pair with common seeds
- **PASS** non-finite values: 0 log(s) affected

**Fit status (as logged)**

| method | runs | non-converged fits / run | per human comparison | fit exceptions | other events |
| --- | --- | --- | --- | --- | --- |
| bope | 120 | 0.0 | 0.00 | 0 | – |
| ours_v2_beta1 | 120 | 0.0 | 0.00 | 0 | – |
| pbo_eubo | 120 | 0.0 | 0.00 | 1 | {'map_failed': 1} |
| pbo_v2_beta1 | 120 | 0.0 | 0.00 | 0 | – |
| sim_design_composite_v2_beta1 | 120 | 0.1 | 0.00 | 0 | – |

**Logged hyperparameters (checkpoint diagnostics); pile-up = share within 1 % of the directory-wide min / max**

| hyperparameter | method | n values | min | median | max | at min | at max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ls_a | ours_v2_beta1 | 11520 | 0.051 | 0.591 | 3.624 | 0 % | 0 % |
| ls_a | pbo_v2_beta1 | 11520 | 0.073 | 0.577 | 7.571 | 0 % | 0 % |
| ls_a | sim_design_composite_v2_beta1 | 11520 | 0.060 | 0.589 | 5.731 | 0 % | 0 % |
| rho | ours_v2_beta1 | 2880 | 0.200 | 1.400 | 37.267 | 0 % | 0 % |
| rho | sim_design_composite_v2_beta1 | 2880 | 0.200 | 1.429 | 58.281 | 0 % | 0 % |
| s2 | ours_v2_beta1 | 2880 | 1.398 | 15.965 | 995.519 | 0 % | 0 % |
| s2 | pbo_v2_beta1 | 2880 | 1.875 | 15.355 | 1000.000 | 0 % | 0 % |
| s2 | sim_design_composite_v2_beta1 | 2880 | 1.266 | 13.607 | 903.800 | 0 % | 0 % |

**Logged model diagnostics at the final checkpoint (mean over seeds; computed by pmpbo, not re-derived)**

| task | method | slope Û | slope ĝĥ | slope â | corr â | corr Û | corr ĝĥ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=1/native/err=0.2/b120 | bope | – | 0.18 | – | – | 0.14 | 0.75 |
| RE33/chebyshev/bump/lam=1/native/err=0.2/b120 | ours_v2_beta1 | 1.00 | 0.24 | 0.56 | 0.51 | 0.81 | 0.65 |
| RE33/chebyshev/bump/lam=1/native/err=0.2/b120 | pbo_eubo | – | – | – | – | 0.62 | – |
| RE33/chebyshev/bump/lam=1/native/err=0.2/b120 | pbo_v2_beta1 | 0.39 | – | – | – | 0.79 | – |
| RE33/chebyshev/bump/lam=1/native/err=0.2/b120 | sim_design_composite_v2_beta1 | 0.78 | 0.19 | 0.45 | 0.49 | 0.79 | 0.59 |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b120 | bope | – | 0.35 | – | – | 0.16 | 0.75 |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b120 | ours_v2_beta1 | 1.37 | 0.54 | 0.74 | 0.49 | 0.73 | 0.71 |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b120 | pbo_eubo | – | – | – | – | 0.55 | – |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b120 | pbo_v2_beta1 | 0.55 | – | – | – | 0.75 | – |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b120 | sim_design_composite_v2_beta1 | 1.47 | 0.44 | 0.70 | 0.47 | 0.79 | 0.58 |
| RE33/chebyshev/bump/lam=1/native/err=0.4/b120 | bope | – | 0.68 | – | – | 0.18 | 0.78 |
| RE33/chebyshev/bump/lam=1/native/err=0.4/b120 | ours_v2_beta1 | 1.63 | 0.77 | 1.04 | 0.43 | 0.62 | 0.60 |
| RE33/chebyshev/bump/lam=1/native/err=0.4/b120 | pbo_eubo | – | – | – | – | 0.49 | – |
| RE33/chebyshev/bump/lam=1/native/err=0.4/b120 | pbo_v2_beta1 | 1.03 | – | – | – | 0.62 | – |
| RE33/chebyshev/bump/lam=1/native/err=0.4/b120 | sim_design_composite_v2_beta1 | 1.58 | 0.50 | 0.75 | 0.40 | 0.68 | 0.51 |
| RE37/chebyshev/bump/lam=1/native/err=0.2/b120 | bope | – | 0.16 | – | – | 0.63 | 0.73 |
| RE37/chebyshev/bump/lam=1/native/err=0.2/b120 | ours_v2_beta1 | 0.27 | 0.18 | 0.32 | 0.75 | 0.84 | 0.79 |
| RE37/chebyshev/bump/lam=1/native/err=0.2/b120 | pbo_eubo | – | – | – | – | 0.66 | – |
| RE37/chebyshev/bump/lam=1/native/err=0.2/b120 | pbo_v2_beta1 | 0.18 | – | – | – | 0.85 | – |
| RE37/chebyshev/bump/lam=1/native/err=0.2/b120 | sim_design_composite_v2_beta1 | 0.31 | 0.22 | 0.38 | 0.80 | 0.86 | 0.81 |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b120 | bope | – | 0.31 | – | – | 0.62 | 0.73 |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b120 | ours_v2_beta1 | 0.43 | 0.33 | 0.53 | 0.73 | 0.82 | 0.82 |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b120 | pbo_eubo | – | – | – | – | 0.63 | – |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b120 | pbo_v2_beta1 | 0.32 | – | – | – | 0.82 | – |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b120 | sim_design_composite_v2_beta1 | 0.53 | 0.32 | 0.68 | 0.75 | 0.84 | 0.82 |
| RE37/chebyshev/bump/lam=1/native/err=0.4/b120 | bope | – | 0.62 | – | – | 0.67 | 0.78 |
| RE37/chebyshev/bump/lam=1/native/err=0.4/b120 | ours_v2_beta1 | 0.99 | 0.92 | 1.03 | 0.67 | 0.79 | 0.76 |
| RE37/chebyshev/bump/lam=1/native/err=0.4/b120 | pbo_eubo | – | – | – | – | 0.61 | – |
| RE37/chebyshev/bump/lam=1/native/err=0.4/b120 | pbo_v2_beta1 | 0.61 | – | – | – | 0.81 | – |
| RE37/chebyshev/bump/lam=1/native/err=0.4/b120 | sim_design_composite_v2_beta1 | 0.73 | 0.55 | 0.83 | 0.73 | 0.81 | 0.72 |

**Recommendations: cube corners and frozen recommendations**

| task | method | runs | final rec on exact vertex | final-rec coords exactly 0/1 | x* coords on bound | compared designs on vertex | frozen over 2nd half | never changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=1/native/err=0.2/b120 | bope | 20 | 19/20 | 99 % | 4/4 | – | 95 % | 0 % |
| RE33/chebyshev/bump/lam=1/native/err=0.2/b120 | ours_v2_beta1 | 20 | 0/20 | 0 % | 4/4 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump/lam=1/native/err=0.2/b120 | pbo_eubo | 20 | 0/20 | 0 % | 4/4 | 10 % | 0 % | 0 % |
| RE33/chebyshev/bump/lam=1/native/err=0.2/b120 | pbo_v2_beta1 | 20 | 0/20 | 0 % | 4/4 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump/lam=1/native/err=0.2/b120 | sim_design_composite_v2_beta1 | 20 | 0/20 | 0 % | 4/4 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b120 | bope | 20 | 19/20 | 99 % | 4/4 | – | 90 % | 0 % |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b120 | ours_v2_beta1 | 20 | 0/20 | 0 % | 4/4 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b120 | pbo_eubo | 20 | 0/20 | 5 % | 4/4 | 5 % | 0 % | 0 % |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b120 | pbo_v2_beta1 | 20 | 0/20 | 0 % | 4/4 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b120 | sim_design_composite_v2_beta1 | 20 | 0/20 | 0 % | 4/4 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump/lam=1/native/err=0.4/b120 | bope | 20 | 19/20 | 99 % | 4/4 | – | 80 % | 0 % |
| RE33/chebyshev/bump/lam=1/native/err=0.4/b120 | ours_v2_beta1 | 20 | 0/20 | 2 % | 4/4 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump/lam=1/native/err=0.4/b120 | pbo_eubo | 20 | 0/20 | 5 % | 4/4 | 4 % | 0 % | 0 % |
| RE33/chebyshev/bump/lam=1/native/err=0.4/b120 | pbo_v2_beta1 | 20 | 0/20 | 9 % | 4/4 | 0 % | 0 % | 0 % |
| RE33/chebyshev/bump/lam=1/native/err=0.4/b120 | sim_design_composite_v2_beta1 | 20 | 0/20 | 1 % | 4/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.2/b120 | bope | 20 | 0/20 | 59 % | 2/4 | – | 0 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.2/b120 | ours_v2_beta1 | 20 | 0/20 | 20 % | 2/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.2/b120 | pbo_eubo | 20 | 0/20 | 29 % | 2/4 | 15 % | 0 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.2/b120 | pbo_v2_beta1 | 20 | 0/20 | 22 % | 2/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.2/b120 | sim_design_composite_v2_beta1 | 20 | 0/20 | 16 % | 2/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b120 | bope | 20 | 0/20 | 57 % | 2/4 | – | 0 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b120 | ours_v2_beta1 | 20 | 0/20 | 20 % | 2/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b120 | pbo_eubo | 20 | 0/20 | 25 % | 2/4 | 15 % | 0 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b120 | pbo_v2_beta1 | 20 | 0/20 | 21 % | 2/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b120 | sim_design_composite_v2_beta1 | 20 | 0/20 | 21 % | 2/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.4/b120 | bope | 20 | 0/20 | 52 % | 2/4 | – | 0 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.4/b120 | ours_v2_beta1 | 20 | 0/20 | 24 % | 2/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.4/b120 | pbo_eubo | 20 | 0/20 | 22 % | 2/4 | 14 % | 0 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.4/b120 | pbo_v2_beta1 | 20 | 0/20 | 22 % | 2/4 | 0 % | 0 % | 0 % |
| RE37/chebyshev/bump/lam=1/native/err=0.4/b120 | sim_design_composite_v2_beta1 | 20 | 0/20 | 24 % | 2/4 | 0 % | 0 % | 0 % |

**Methods sharing a prefix of identical comparisons (same seed); expected when they share a code path and schedule**

| task | method 1 | method 2 | seeds | mean identical prefix (comparisons) | fully identical | identical recommendations |
| --- | --- | --- | --- | --- | --- | --- |
| RE33/chebyshev/bump/lam=1/native/err=0.2/b120 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 30.7 | 4 | 4 |
| RE33/chebyshev/bump/lam=1/native/err=0.3/b120 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 21.6 | 2 | 2 |
| RE33/chebyshev/bump/lam=1/native/err=0.4/b120 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 20.3 | 2 | 2 |
| RE37/chebyshev/bump/lam=1/native/err=0.2/b120 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 24.4 | 3 | 3 |
| RE37/chebyshev/bump/lam=1/native/err=0.3/b120 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 25.4 | 4 | 4 |
| RE37/chebyshev/bump/lam=1/native/err=0.4/b120 | ours_v2_beta1 | sim_design_composite_v2_beta1 | 20 | 21.8 | 3 | 3 |

## F. Determinism (reruns) — PASS

- **INFO** determinism: 2/2 randomly chosen logs reproduced bit-identically with a snapshot of /pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521 (content hash bdad7f6e3f9c); candidates: 480 of 600 logs
- **PASS** rerun of RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b120__s19.json: 120 queries and 24 checkpoint regrets bit-identical (threads 1)
- **PASS** rerun of RE37_chebyshev_bump_lam1_dnat_c26987__pbo_v2_beta1__b120__s13.json: 120 queries and 24 checkpoint regrets bit-identical (threads 1)

## G. Statistics (independent recomputation) — WARN

- **WARN** 6 different tasks in this directory share λ = 1 (RE33/chebyshev/bump/lam=1/native/err=0.2/b120; RE33/chebyshev/bump/lam=1/native/err=0.3/b120; RE33/chebyshev/bump/lam=1/native/err=0.4/b120; RE37/chebyshev/bump/lam=1/native/err=0.2/b120; RE37/chebyshev/bump/lam=1/native/err=0.3/b120; RE37/chebyshev/bump/lam=1/native/err=0.4/b120): a summary or figure keyed by (λ, method) would overwrite or pool runs of different tasks — check the project's summary with --diff-summary
- **NA** no project summary given (--diff-summary FILE): the audit's tables were not diffed against the project's
- **INFO** statistics written to reports/v2E/v2_E3_noise_stats.csv (one row per task × method × checkpoint, and per method pair)
- **PASS** independent statistics computed per task for 6 task(s); nothing is pooled across tasks; paired differences use the seed intersection

**RE33/chebyshev/bump/lam=1/native/err=0.2/b120 — regret (mean ± SE over seeds), s = 0.01349**

| method | n | seeds | @40 | @80 | final @120 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0011 ± 0.0011 | 0.0011 ± 0.0011 | 0.0011 ± 0.0011 | 0.08 | 0.0000 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.1914 ± 0.0053 | 0.1907 ± 0.0022 | 0.1904 ± 0.0025 | 14.11 | 0.1895 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.1920 ± 0.0071 | 0.1909 ± 0.0041 | 0.1896 ± 0.0039 | 14.05 | 0.1896 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.1889 ± 0.0089 | 0.1899 ± 0.0033 | 0.1911 ± 0.0023 | 14.16 | 0.1908 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.1923 ± 0.0041 | 0.1854 ± 0.0052 | 0.1912 ± 0.0030 | 14.17 | 0.1873 |

**RE33/chebyshev/bump/lam=1/native/err=0.2/b120 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 20 | -0.1893 ± 0.0026 | -14.03 | 20/20 |
| bope − pbo_eubo | 20 | -0.1885 ± 0.0043 | -13.97 | 20/20 |
| bope − pbo_v2_beta1 | 20 | -0.1900 ± 0.0024 | -14.08 | 20/20 |
| bope − sim_design_composite_v2_beta1 | 20 | -0.1901 ± 0.0030 | -14.09 | 20/20 |
| ours_v2_beta1 − pbo_eubo | 20 | +0.0008 ± 0.0054 | +0.06 | 10/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | -0.0007 ± 0.0036 | -0.05 | 9/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0008 ± 0.0035 | -0.06 | 7/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | -0.0015 ± 0.0048 | -0.11 | 10/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | -0.0016 ± 0.0059 | -0.12 | 9/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0001 ± 0.0037 | -0.01 | 11/20 |

**RE33/chebyshev/bump/lam=1/native/err=0.3/b120 — regret (mean ± SE over seeds), s = 0.02696**

| method | n | seeds | @40 | @80 | final @120 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0011 ± 0.0011 | 0.0011 ± 0.0011 | 0.0011 ± 0.0011 | 0.04 | 0.0000 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.1749 ± 0.0074 | 0.1964 ± 0.0053 | 0.1948 ± 0.0042 | 7.22 | 0.1929 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.1748 ± 0.0077 | 0.1743 ± 0.0066 | 0.1767 ± 0.0055 | 6.55 | 0.1784 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.1876 ± 0.0127 | 0.1826 ± 0.0045 | 0.1861 ± 0.0040 | 6.90 | 0.1900 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.1898 ± 0.0071 | 0.1920 ± 0.0035 | 0.1902 ± 0.0034 | 7.05 | 0.1870 |

**RE33/chebyshev/bump/lam=1/native/err=0.3/b120 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 20 | -0.1937 ± 0.0044 | -7.18 | 20/20 |
| bope − pbo_eubo | 20 | -0.1756 ± 0.0060 | -6.51 | 20/20 |
| bope − pbo_v2_beta1 | 20 | -0.1850 ± 0.0048 | -6.86 | 20/20 |
| bope − sim_design_composite_v2_beta1 | 20 | -0.1891 ± 0.0034 | -7.01 | 20/20 |
| ours_v2_beta1 − pbo_eubo | 20 | +0.0181 ± 0.0074 | +0.67 | 7/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | +0.0087 ± 0.0070 | +0.32 | 9/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0046 ± 0.0054 | +0.17 | 9/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | -0.0094 ± 0.0067 | -0.35 | 12/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | -0.0135 ± 0.0059 | -0.50 | 14/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0042 ± 0.0061 | -0.15 | 9/20 |

**RE33/chebyshev/bump/lam=1/native/err=0.4/b120 — regret (mean ± SE over seeds), s = 0.06243**

| method | n | seeds | @40 | @80 | final @120 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0033 ± 0.0023 | 0.0036 ± 0.0025 | 0.0001 ± 0.0001 | 0.00 | 0.0000 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.1933 ± 0.0136 | 0.1978 ± 0.0113 | 0.1982 ± 0.0088 | 3.18 | 0.1884 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.1825 ± 0.0164 | 0.1961 ± 0.0131 | 0.2004 ± 0.0124 | 3.21 | 0.1944 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.1868 ± 0.0133 | 0.1883 ± 0.0087 | 0.1834 ± 0.0121 | 2.94 | 0.1881 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.1993 ± 0.0103 | 0.1901 ± 0.0065 | 0.1955 ± 0.0084 | 3.13 | 0.1910 |

**RE33/chebyshev/bump/lam=1/native/err=0.4/b120 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 20 | -0.1982 ± 0.0088 | -3.17 | 20/20 |
| bope − pbo_eubo | 20 | -0.2003 ± 0.0124 | -3.21 | 20/20 |
| bope − pbo_v2_beta1 | 20 | -0.1833 ± 0.0121 | -2.94 | 20/20 |
| bope − sim_design_composite_v2_beta1 | 20 | -0.1954 ± 0.0083 | -3.13 | 20/20 |
| ours_v2_beta1 − pbo_eubo | 20 | -0.0021 ± 0.0157 | -0.03 | 10/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | +0.0149 ± 0.0180 | +0.24 | 10/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0028 ± 0.0094 | +0.04 | 10/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | +0.0170 ± 0.0176 | +0.27 | 7/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | +0.0049 ± 0.0130 | +0.08 | 10/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0121 ± 0.0166 | -0.19 | 11/20 |

**RE37/chebyshev/bump/lam=1/native/err=0.2/b120 — regret (mean ± SE over seeds), s = 0.00843**

| method | n | seeds | @40 | @80 | final @120 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0019 ± 0.0005 | 0.0013 ± 0.0002 | 0.0010 ± 0.0002 | 0.12 | 0.0009 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0152 ± 0.0022 | 0.0121 ± 0.0013 | 0.0118 ± 0.0013 | 1.40 | 0.0092 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0109 ± 0.0008 | 0.0103 ± 0.0005 | 0.0103 ± 0.0006 | 1.22 | 0.0094 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0132 ± 0.0020 | 0.0091 ± 0.0003 | 0.0091 ± 0.0003 | 1.07 | 0.0089 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0114 ± 0.0009 | 0.0113 ± 0.0009 | 0.0111 ± 0.0009 | 1.31 | 0.0094 |

**RE37/chebyshev/bump/lam=1/native/err=0.2/b120 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 20 | -0.0108 ± 0.0013 | -1.29 | 20/20 |
| bope − pbo_eubo | 20 | -0.0093 ± 0.0006 | -1.11 | 20/20 |
| bope − pbo_v2_beta1 | 20 | -0.0081 ± 0.0004 | -0.96 | 20/20 |
| bope − sim_design_composite_v2_beta1 | 20 | -0.0101 ± 0.0009 | -1.20 | 20/20 |
| ours_v2_beta1 − pbo_eubo | 20 | +0.0015 ± 0.0014 | +0.18 | 9/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | +0.0028 ± 0.0014 | +0.33 | 6/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0008 ± 0.0014 | +0.09 | 9/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | +0.0013 ± 0.0006 | +0.15 | 7/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | -0.0008 ± 0.0011 | -0.09 | 11/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0020 ± 0.0010 | -0.24 | 13/20 |

**RE37/chebyshev/bump/lam=1/native/err=0.3/b120 — regret (mean ± SE over seeds), s = 0.01644**

| method | n | seeds | @40 | @80 | final @120 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0016 ± 0.0004 | 0.0016 ± 0.0003 | 0.0017 ± 0.0004 | 0.10 | 0.0013 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0148 ± 0.0016 | 0.0121 ± 0.0014 | 0.0111 ± 0.0011 | 0.67 | 0.0094 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0125 ± 0.0010 | 0.0137 ± 0.0014 | 0.0129 ± 0.0013 | 0.79 | 0.0101 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0152 ± 0.0015 | 0.0110 ± 0.0007 | 0.0108 ± 0.0010 | 0.65 | 0.0093 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0144 ± 0.0016 | 0.0118 ± 0.0014 | 0.0136 ± 0.0019 | 0.83 | 0.0097 |

**RE37/chebyshev/bump/lam=1/native/err=0.3/b120 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 20 | -0.0094 ± 0.0010 | -0.57 | 20/20 |
| bope − pbo_eubo | 20 | -0.0112 ± 0.0015 | -0.68 | 20/20 |
| bope − pbo_v2_beta1 | 20 | -0.0091 ± 0.0010 | -0.55 | 20/20 |
| bope − sim_design_composite_v2_beta1 | 20 | -0.0120 ± 0.0020 | -0.73 | 20/20 |
| ours_v2_beta1 − pbo_eubo | 20 | -0.0019 ± 0.0019 | -0.11 | 14/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | +0.0003 ± 0.0016 | +0.02 | 8/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0026 ± 0.0023 | -0.16 | 9/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | +0.0022 ± 0.0019 | +0.13 | 8/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | -0.0007 ± 0.0027 | -0.04 | 7/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | -0.0029 ± 0.0019 | -0.18 | 14/20 |

**RE37/chebyshev/bump/lam=1/native/err=0.4/b120 — regret (mean ± SE over seeds), s = 0.03744**

| method | n | seeds | @40 | @80 | final @120 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0096 ± 0.0026 | 0.0069 ± 0.0024 | 0.0063 ± 0.0020 | 0.17 | 0.0028 |
| ours_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0181 ± 0.0016 | 0.0163 ± 0.0020 | 0.0160 ± 0.0018 | 0.43 | 0.0127 |
| pbo_eubo | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0207 ± 0.0028 | 0.0198 ± 0.0031 | 0.0224 ± 0.0036 | 0.60 | 0.0194 |
| pbo_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0221 ± 0.0032 | 0.0167 ± 0.0021 | 0.0139 ± 0.0020 | 0.37 | 0.0101 |
| sim_design_composite_v2_beta1 | 20 | 0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19 | 0.0166 ± 0.0022 | 0.0165 ± 0.0022 | 0.0133 ± 0.0011 | 0.36 | 0.0117 |

**RE37/chebyshev/bump/lam=1/native/err=0.4/b120 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| bope − ours_v2_beta1 | 20 | -0.0097 ± 0.0031 | -0.26 | 17/20 |
| bope − pbo_eubo | 20 | -0.0161 ± 0.0035 | -0.43 | 18/20 |
| bope − pbo_v2_beta1 | 20 | -0.0076 ± 0.0031 | -0.20 | 15/20 |
| bope − sim_design_composite_v2_beta1 | 20 | -0.0070 ± 0.0026 | -0.19 | 15/20 |
| ours_v2_beta1 − pbo_eubo | 20 | -0.0064 ± 0.0041 | -0.17 | 13/20 |
| ours_v2_beta1 − pbo_v2_beta1 | 20 | +0.0021 ± 0.0022 | +0.06 | 5/20 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0027 ± 0.0015 | +0.07 | 6/20 |
| pbo_eubo − pbo_v2_beta1 | 20 | +0.0085 ± 0.0041 | +0.23 | 9/20 |
| pbo_eubo − sim_design_composite_v2_beta1 | 20 | +0.0091 ± 0.0040 | +0.24 | 6/20 |
| pbo_v2_beta1 − sim_design_composite_v2_beta1 | 20 | +0.0006 ± 0.0023 | +0.01 | 15/20 |

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
