# Audit report — /pscratch/sd/i/istewart/prefbo_runs/v5_breadth_knownS

Generated 2026-11-30 19:11 by `audit/audit.py` (audit seed 20261130). Logs: 420 runs, 14 task(s). Code dir: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v5_R3` (snapshot 651fdb824130). Wall time 96 s.

## Verdict: **FAIL + CANNOT AUDIT**

| check | status | FAIL | CANNOT AUDIT | WARN | not checkable |
| --- | --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | FAIL | 74 | 0 | 18 | 0 |
| B. Simulated human (calibration, orientation, dependence, query quality) | WARN | 0 | 0 | 20 | 0 |
| C. Information access and budgets | FAIL | 278 | 12 | 14 | 1 |
| D. Completeness, balance, mixtures | PASS | 0 | 0 | 0 | 1 |
| E. Model health | WARN | 0 | 0 | 14 | 3 |
| F. Determinism (reruns) | PASS | 0 | 0 | 0 | 0 |
| G. Statistics (independent recomputation) | PASS | 0 | 0 | 0 | 1 |
| H. Metamorphic tests on the code | NA | 0 | 0 | 0 | 1 |

## CANNOT AUDIT (harness limitation — these parts are neither PASS nor FAIL)

- **C** CANNOT AUDIT: unknown method.act3=['"staged"'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **C** CANNOT AUDIT: unknown method.chal_raw=['256'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **C** CANNOT AUDIT: unknown method.cont=['true'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **C** CANNOT AUDIT: unknown method.ka_known_S=['true'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **C** CANNOT AUDIT: unknown method.ka_saas=['false'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **C** CANNOT AUDIT: unknown method.max_frac_O=['0.5'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **C** CANNOT AUDIT: unknown method.n_O_fixed=['null'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **C** CANNOT AUDIT: unknown method.n_chal=['16'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **C** CANNOT AUDIT: unknown method.opt_maxiter=['100'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **C** CANNOT AUDIT: unknown method.opt_restarts=['8'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **C** CANNOT AUDIT: unknown method.sim3=['"paced"'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **C** CANNOT AUDIT: unknown method.tau_O=['1.0'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted

## All FAIL findings

- **A** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: logged optimum is beaten: u_opt(log) = 1.32222499 < 1.33422299 found by design in RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s5.json (+ polish) (gap 0.012 = 0.178 s); every regret of this task is too small by that amount
- **A** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: a design logged by ours_v3_knownS seed 3 has U = 1.32682517 above the cached optimum 1.32222499
- **A** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: a design logged by ours_v3_knownS seed 5 has U = 1.33401256 above the cached optimum 1.32222499
- **A** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: a design logged by ours_v3_knownS seed 8 has U = 1.32996913 above the cached optimum 1.32222499
- **A** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: a design logged by ours_v3_knownS seed 9 has U = 1.3291073 above the cached optimum 1.32222499
- **A** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: a design logged by pbo_v3_knownS seed 1 has U = 1.32720998 above the cached optimum 1.32222499
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v3_knownS__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v3_knownS__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v3_knownS__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v3_knownS__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v3_knownS__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v3_knownS__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v3_knownS__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v3_knownS__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v3_knownS__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v3_knownS__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **A** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **A** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: 4 run(s) with regret below −0.0001 s — RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s5.json (-0.00875); RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v3_knownS__b100__s1.json (-0.00498); RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v3_knownS__b100__s8.json (-0.00225); RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s0.json (-0.00755)
- **A** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: reference levels written in the logs (`refs`: BOPE floor 0.67765, best corner 0.26127) DIFFER from the audit's (0.70023, 0.26245)
- **A** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: logged optimum is beaten: u_opt(log) = 0.864105006 < 0.869924866 found by design in RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s1.json (+ polish) (gap 0.00582 = 0.0966 s); every regret of this task is too small by that amount
- **A** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: a design logged by ours_v3_knownS seed 1 has U = 0.869613996 above the cached optimum 0.864105006
- **A** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: a design logged by pbo_v3_knownS seed 0 has U = 0.866547589 above the cached optimum 0.864105006
- **A** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: a design logged by pbo_v3_knownS seed 8 has U = 0.864914047 above the cached optimum 0.864105006
- **A** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: a design logged by sim_design_composite_v3_knownS seed 5 has U = 0.865732451 above the cached optimum 0.864105006
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v3_knownS__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v3_knownS__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v3_knownS__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v3_knownS__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v3_knownS__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v3_knownS__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v3_knownS__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v3_knownS__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v3_knownS__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v3_knownS__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **A** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **A** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: reference levels written in the logs (`refs`: BOPE floor 0.61755, best corner 0.25888) DIFFER from the audit's (0.59915, 0.26191)
- **C** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__ours_v3_knownS__b100__s0.json: 53 simulations, protocol says 60
- **C** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__ours_v3_knownS__b100__s1.json: 55 simulations, protocol says 60
- **C** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__ours_v3_knownS__b100__s2.json: 59 simulations, protocol says 60
- **C** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__ours_v3_knownS__b100__s3.json: 52 simulations, protocol says 60
- **C** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__ours_v3_knownS__b100__s4.json: 54 simulations, protocol says 60
- **C** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__ours_v3_knownS__b100__s5.json: 55 simulations, protocol says 60
- **C** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__ours_v3_knownS__b100__s6.json: 58 simulations, protocol says 60
- **C** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__ours_v3_knownS__b100__s7.json: 56 simulations, protocol says 60
- **C** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__ours_v3_knownS__b100__s8.json: 51 simulations, protocol says 60
- **C** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__ours_v3_knownS__b100__s9.json: 42 simulations, protocol says 60
- **C** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__sim_design_composite_v3_knownS__b100__s0.json: 53 simulations, protocol says 60
- **C** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__sim_design_composite_v3_knownS__b100__s1.json: 47 simulations, protocol says 60
- **C** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__sim_design_composite_v3_knownS__b100__s2.json: 46 simulations, protocol says 60
- **C** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__sim_design_composite_v3_knownS__b100__s3.json: 54 simulations, protocol says 60
- **C** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__sim_design_composite_v3_knownS__b100__s4.json: 50 simulations, protocol says 60
- **C** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__sim_design_composite_v3_knownS__b100__s5.json: 48 simulations, protocol says 60
- **C** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__sim_design_composite_v3_knownS__b100__s6.json: 50 simulations, protocol says 60
- **C** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__sim_design_composite_v3_knownS__b100__s7.json: 51 simulations, protocol says 60
- **C** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__sim_design_composite_v3_knownS__b100__s8.json: 52 simulations, protocol says 60
- **C** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__sim_design_composite_v3_knownS__b100__s9.json: 51 simulations, protocol says 60
- **C** RE33_priority_bump_lam0.728_dnat_ab210b__ours_v3_knownS__b100__s0.json: 55 simulations, protocol says 60
- **C** RE33_priority_bump_lam0.728_dnat_ab210b__ours_v3_knownS__b100__s1.json: 52 simulations, protocol says 60
- **C** RE33_priority_bump_lam0.728_dnat_ab210b__ours_v3_knownS__b100__s2.json: 55 simulations, protocol says 60
- **C** RE33_priority_bump_lam0.728_dnat_ab210b__ours_v3_knownS__b100__s3.json: 51 simulations, protocol says 60
- **C** RE33_priority_bump_lam0.728_dnat_ab210b__ours_v3_knownS__b100__s4.json: 52 simulations, protocol says 60
- **C** RE33_priority_bump_lam0.728_dnat_ab210b__ours_v3_knownS__b100__s5.json: 57 simulations, protocol says 60
- **C** RE33_priority_bump_lam0.728_dnat_ab210b__ours_v3_knownS__b100__s6.json: 55 simulations, protocol says 60
- **C** RE33_priority_bump_lam0.728_dnat_ab210b__ours_v3_knownS__b100__s7.json: 53 simulations, protocol says 60
- **C** RE33_priority_bump_lam0.728_dnat_ab210b__ours_v3_knownS__b100__s8.json: 54 simulations, protocol says 60
- **C** RE33_priority_bump_lam0.728_dnat_ab210b__ours_v3_knownS__b100__s9.json: 55 simulations, protocol says 60
- **C** RE33_priority_bump_lam0.728_dnat_ab210b__sim_design_composite_v3_knownS__b100__s0.json: 54 simulations, protocol says 60
- **C** RE33_priority_bump_lam0.728_dnat_ab210b__sim_design_composite_v3_knownS__b100__s1.json: 45 simulations, protocol says 60
- **C** RE33_priority_bump_lam0.728_dnat_ab210b__sim_design_composite_v3_knownS__b100__s2.json: 51 simulations, protocol says 60
- **C** RE33_priority_bump_lam0.728_dnat_ab210b__sim_design_composite_v3_knownS__b100__s3.json: 52 simulations, protocol says 60
- **C** RE33_priority_bump_lam0.728_dnat_ab210b__sim_design_composite_v3_knownS__b100__s4.json: 41 simulations, protocol says 60
- **C** RE33_priority_bump_lam0.728_dnat_ab210b__sim_design_composite_v3_knownS__b100__s5.json: 52 simulations, protocol says 60
- **C** RE33_priority_bump_lam0.728_dnat_ab210b__sim_design_composite_v3_knownS__b100__s6.json: 50 simulations, protocol says 60
- **C** RE33_priority_bump_lam0.728_dnat_ab210b__sim_design_composite_v3_knownS__b100__s7.json: 48 simulations, protocol says 60
- **C** RE33_priority_bump_lam0.728_dnat_ab210b__sim_design_composite_v3_knownS__b100__s8.json: 55 simulations, protocol says 60
- **C** RE33_priority_bump_lam0.728_dnat_ab210b__sim_design_composite_v3_knownS__b100__s9.json: 55 simulations, protocol says 60
- **C** RE33_target_then_min_bump_lam0.358_dnat_656968__ours_v3_knownS__b100__s0.json: 54 simulations, protocol says 60
- **C** RE33_target_then_min_bump_lam0.358_dnat_656968__ours_v3_knownS__b100__s1.json: 52 simulations, protocol says 60
- **C** RE33_target_then_min_bump_lam0.358_dnat_656968__ours_v3_knownS__b100__s2.json: 57 simulations, protocol says 60
- **C** RE33_target_then_min_bump_lam0.358_dnat_656968__ours_v3_knownS__b100__s3.json: 55 simulations, protocol says 60
- **C** RE33_target_then_min_bump_lam0.358_dnat_656968__ours_v3_knownS__b100__s4.json: 53 simulations, protocol says 60
- **C** RE33_target_then_min_bump_lam0.358_dnat_656968__ours_v3_knownS__b100__s5.json: 52 simulations, protocol says 60
- **C** RE33_target_then_min_bump_lam0.358_dnat_656968__ours_v3_knownS__b100__s6.json: 55 simulations, protocol says 60
- **C** RE33_target_then_min_bump_lam0.358_dnat_656968__ours_v3_knownS__b100__s7.json: 53 simulations, protocol says 60
- **C** RE33_target_then_min_bump_lam0.358_dnat_656968__ours_v3_knownS__b100__s8.json: 56 simulations, protocol says 60
- **C** RE33_target_then_min_bump_lam0.358_dnat_656968__ours_v3_knownS__b100__s9.json: 51 simulations, protocol says 60
- **C** RE33_target_then_min_bump_lam0.358_dnat_656968__sim_design_composite_v3_knownS__b100__s0.json: 46 simulations, protocol says 60
- **C** RE33_target_then_min_bump_lam0.358_dnat_656968__sim_design_composite_v3_knownS__b100__s1.json: 45 simulations, protocol says 60
- **C** RE33_target_then_min_bump_lam0.358_dnat_656968__sim_design_composite_v3_knownS__b100__s2.json: 48 simulations, protocol says 60
- **C** RE33_target_then_min_bump_lam0.358_dnat_656968__sim_design_composite_v3_knownS__b100__s3.json: 50 simulations, protocol says 60
- **C** RE33_target_then_min_bump_lam0.358_dnat_656968__sim_design_composite_v3_knownS__b100__s4.json: 49 simulations, protocol says 60
- **C** RE33_target_then_min_bump_lam0.358_dnat_656968__sim_design_composite_v3_knownS__b100__s5.json: 53 simulations, protocol says 60
- **C** RE33_target_then_min_bump_lam0.358_dnat_656968__sim_design_composite_v3_knownS__b100__s6.json: 52 simulations, protocol says 60
- **C** RE33_target_then_min_bump_lam0.358_dnat_656968__sim_design_composite_v3_knownS__b100__s7.json: 47 simulations, protocol says 60
- **C** RE33_target_then_min_bump_lam0.358_dnat_656968__sim_design_composite_v3_knownS__b100__s8.json: 50 simulations, protocol says 60
- **C** RE33_target_then_min_bump_lam0.358_dnat_656968__sim_design_composite_v3_knownS__b100__s9.json: 51 simulations, protocol says 60
- **C** RE34_priority_bump_lam3.37_dnat_648b7a__ours_v3_knownS__b100__s0.json: 55 simulations, protocol says 62
- **C** RE34_priority_bump_lam3.37_dnat_648b7a__ours_v3_knownS__b100__s1.json: 53 simulations, protocol says 62
- **C** RE34_priority_bump_lam3.37_dnat_648b7a__ours_v3_knownS__b100__s2.json: 50 simulations, protocol says 62
- **C** RE34_priority_bump_lam3.37_dnat_648b7a__ours_v3_knownS__b100__s3.json: 58 simulations, protocol says 62
- **C** RE34_priority_bump_lam3.37_dnat_648b7a__ours_v3_knownS__b100__s4.json: 57 simulations, protocol says 62
- **C** RE34_priority_bump_lam3.37_dnat_648b7a__ours_v3_knownS__b100__s5.json: 56 simulations, protocol says 62
- **C** RE34_priority_bump_lam3.37_dnat_648b7a__ours_v3_knownS__b100__s6.json: 54 simulations, protocol says 62
- **C** RE34_priority_bump_lam3.37_dnat_648b7a__ours_v3_knownS__b100__s7.json: 54 simulations, protocol says 62
- **C** RE34_priority_bump_lam3.37_dnat_648b7a__ours_v3_knownS__b100__s8.json: 54 simulations, protocol says 62
- **C** RE34_priority_bump_lam3.37_dnat_648b7a__ours_v3_knownS__b100__s9.json: 54 simulations, protocol says 62
- **C** RE34_priority_bump_lam3.37_dnat_648b7a__sim_design_composite_v3_knownS__b100__s0.json: 55 simulations, protocol says 62
- **C** RE34_priority_bump_lam3.37_dnat_648b7a__sim_design_composite_v3_knownS__b100__s1.json: 47 simulations, protocol says 62
- **C** RE34_priority_bump_lam3.37_dnat_648b7a__sim_design_composite_v3_knownS__b100__s2.json: 56 simulations, protocol says 62
- **C** RE34_priority_bump_lam3.37_dnat_648b7a__sim_design_composite_v3_knownS__b100__s3.json: 56 simulations, protocol says 62
- **C** RE34_priority_bump_lam3.37_dnat_648b7a__sim_design_composite_v3_knownS__b100__s4.json: 50 simulations, protocol says 62
- **C** RE34_priority_bump_lam3.37_dnat_648b7a__sim_design_composite_v3_knownS__b100__s5.json: 57 simulations, protocol says 62
- **C** RE34_priority_bump_lam3.37_dnat_648b7a__sim_design_composite_v3_knownS__b100__s6.json: 59 simulations, protocol says 62
- **C** RE34_priority_bump_lam3.37_dnat_648b7a__sim_design_composite_v3_knownS__b100__s7.json: 54 simulations, protocol says 62
- **C** RE34_priority_bump_lam3.37_dnat_648b7a__sim_design_composite_v3_knownS__b100__s8.json: 49 simulations, protocol says 62
- **C** RE34_priority_bump_lam3.37_dnat_648b7a__sim_design_composite_v3_knownS__b100__s9.json: 48 simulations, protocol says 62
- **C** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__ours_v3_knownS__b100__s0.json: 55 simulations, protocol says 62
- **C** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__ours_v3_knownS__b100__s1.json: 53 simulations, protocol says 62
- **C** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__ours_v3_knownS__b100__s2.json: 60 simulations, protocol says 62
- **C** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__ours_v3_knownS__b100__s3.json: 52 simulations, protocol says 62
- **C** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__ours_v3_knownS__b100__s4.json: 52 simulations, protocol says 62
- **C** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__ours_v3_knownS__b100__s5.json: 55 simulations, protocol says 62
- **C** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__ours_v3_knownS__b100__s6.json: 59 simulations, protocol says 62
- **C** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__ours_v3_knownS__b100__s7.json: 51 simulations, protocol says 62
- **C** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__ours_v3_knownS__b100__s8.json: 56 simulations, protocol says 62
- **C** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__ours_v3_knownS__b100__s9.json: 56 simulations, protocol says 62
- **C** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__sim_design_composite_v3_knownS__b100__s0.json: 51 simulations, protocol says 62
- **C** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__sim_design_composite_v3_knownS__b100__s1.json: 56 simulations, protocol says 62
- **C** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__sim_design_composite_v3_knownS__b100__s2.json: 58 simulations, protocol says 62
- **C** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__sim_design_composite_v3_knownS__b100__s3.json: 55 simulations, protocol says 62
- **C** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__sim_design_composite_v3_knownS__b100__s4.json: 56 simulations, protocol says 62
- **C** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__sim_design_composite_v3_knownS__b100__s5.json: 55 simulations, protocol says 62
- **C** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__sim_design_composite_v3_knownS__b100__s6.json: 58 simulations, protocol says 62
- **C** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__sim_design_composite_v3_knownS__b100__s7.json: 52 simulations, protocol says 62
- **C** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__sim_design_composite_v3_knownS__b100__s8.json: 53 simulations, protocol says 62
- **C** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__sim_design_composite_v3_knownS__b100__s9.json: 53 simulations, protocol says 62
- **C** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s0.json: 58 simulations, protocol says 66
- **C** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s1.json: 58 simulations, protocol says 66
- **C** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s2.json: 56 simulations, protocol says 66
- **C** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s3.json: 55 simulations, protocol says 66
- **C** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s4.json: 58 simulations, protocol says 66
- **C** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s5.json: 57 simulations, protocol says 66
- **C** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s6.json: 57 simulations, protocol says 66
- **C** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s7.json: 57 simulations, protocol says 66
- **C** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s8.json: 60 simulations, protocol says 66
- **C** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s9.json: 58 simulations, protocol says 66
- **C** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s0.json: 61 simulations, protocol says 66
- **C** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s1.json: 56 simulations, protocol says 66
- **C** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s2.json: 55 simulations, protocol says 66
- **C** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s3.json: 51 simulations, protocol says 66
- **C** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s4.json: 54 simulations, protocol says 66
- **C** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s5.json: 58 simulations, protocol says 66
- **C** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s6.json: 60 simulations, protocol says 66
- **C** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s7.json: 63 simulations, protocol says 66
- **C** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s8.json: 65 simulations, protocol says 66
- **C** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s9.json: 49 simulations, protocol says 66
- **C** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s0.json: 61 simulations, protocol says 66
- **C** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s1.json: 60 simulations, protocol says 66
- **C** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s2.json: 56 simulations, protocol says 66
- **C** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s3.json: 58 simulations, protocol says 66
- **C** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s4.json: 55 simulations, protocol says 66
- **C** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s5.json: 54 simulations, protocol says 66
- **C** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s6.json: 50 simulations, protocol says 66
- **C** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s7.json: 60 simulations, protocol says 66
- **C** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s8.json: 61 simulations, protocol says 66
- **C** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s9.json: 54 simulations, protocol says 66
- **C** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s0.json: 55 simulations, protocol says 66
- **C** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s1.json: 61 simulations, protocol says 66
- **C** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s2.json: 44 simulations, protocol says 66
- **C** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s3.json: 62 simulations, protocol says 66
- **C** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s4.json: 63 simulations, protocol says 66
- **C** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s5.json: 60 simulations, protocol says 66
- **C** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s6.json: 55 simulations, protocol says 66
- **C** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s7.json: 50 simulations, protocol says 66
- **C** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s8.json: 58 simulations, protocol says 66
- **C** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s9.json: 55 simulations, protocol says 66
- **C** RE37_priority_bump_lam2.69_dnat_7806fc__ours_v3_knownS__b100__s0.json: 56 simulations, protocol says 60
- **C** RE37_priority_bump_lam2.69_dnat_7806fc__ours_v3_knownS__b100__s1.json: 49 simulations, protocol says 60
- **C** RE37_priority_bump_lam2.69_dnat_7806fc__ours_v3_knownS__b100__s2.json: 51 simulations, protocol says 60
- **C** RE37_priority_bump_lam2.69_dnat_7806fc__ours_v3_knownS__b100__s3.json: 53 simulations, protocol says 60
- **C** RE37_priority_bump_lam2.69_dnat_7806fc__ours_v3_knownS__b100__s4.json: 47 simulations, protocol says 60
- **C** RE37_priority_bump_lam2.69_dnat_7806fc__ours_v3_knownS__b100__s5.json: 55 simulations, protocol says 60
- **C** RE37_priority_bump_lam2.69_dnat_7806fc__ours_v3_knownS__b100__s6.json: 53 simulations, protocol says 60
- **C** RE37_priority_bump_lam2.69_dnat_7806fc__ours_v3_knownS__b100__s7.json: 59 simulations, protocol says 60
- **C** RE37_priority_bump_lam2.69_dnat_7806fc__ours_v3_knownS__b100__s8.json: 52 simulations, protocol says 60
- **C** RE37_priority_bump_lam2.69_dnat_7806fc__ours_v3_knownS__b100__s9.json: 49 simulations, protocol says 60
- **C** RE37_priority_bump_lam2.69_dnat_7806fc__sim_design_composite_v3_knownS__b100__s0.json: 48 simulations, protocol says 60
- **C** RE37_priority_bump_lam2.69_dnat_7806fc__sim_design_composite_v3_knownS__b100__s1.json: 41 simulations, protocol says 60
- **C** RE37_priority_bump_lam2.69_dnat_7806fc__sim_design_composite_v3_knownS__b100__s2.json: 44 simulations, protocol says 60
- **C** RE37_priority_bump_lam2.69_dnat_7806fc__sim_design_composite_v3_knownS__b100__s3.json: 48 simulations, protocol says 60
- **C** RE37_priority_bump_lam2.69_dnat_7806fc__sim_design_composite_v3_knownS__b100__s4.json: 40 simulations, protocol says 60
- **C** RE37_priority_bump_lam2.69_dnat_7806fc__sim_design_composite_v3_knownS__b100__s5.json: 38 simulations, protocol says 60
- **C** RE37_priority_bump_lam2.69_dnat_7806fc__sim_design_composite_v3_knownS__b100__s6.json: 51 simulations, protocol says 60
- **C** RE37_priority_bump_lam2.69_dnat_7806fc__sim_design_composite_v3_knownS__b100__s7.json: 53 simulations, protocol says 60
- **C** RE37_priority_bump_lam2.69_dnat_7806fc__sim_design_composite_v3_knownS__b100__s8.json: 50 simulations, protocol says 60
- **C** RE37_priority_bump_lam2.69_dnat_7806fc__sim_design_composite_v3_knownS__b100__s9.json: 35 simulations, protocol says 60
- **C** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__ours_v3_knownS__b100__s0.json: 56 simulations, protocol says 60
- **C** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__ours_v3_knownS__b100__s1.json: 52 simulations, protocol says 60
- **C** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__ours_v3_knownS__b100__s2.json: 53 simulations, protocol says 60
- **C** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__ours_v3_knownS__b100__s3.json: 53 simulations, protocol says 60
- **C** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__ours_v3_knownS__b100__s4.json: 54 simulations, protocol says 60
- **C** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__ours_v3_knownS__b100__s5.json: 55 simulations, protocol says 60
- **C** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__ours_v3_knownS__b100__s6.json: 46 simulations, protocol says 60
- **C** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__ours_v3_knownS__b100__s7.json: 39 simulations, protocol says 60
- **C** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__ours_v3_knownS__b100__s8.json: 55 simulations, protocol says 60
- **C** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__ours_v3_knownS__b100__s9.json: 51 simulations, protocol says 60
- **C** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__sim_design_composite_v3_knownS__b100__s0.json: 50 simulations, protocol says 60
- **C** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__sim_design_composite_v3_knownS__b100__s1.json: 47 simulations, protocol says 60
- **C** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__sim_design_composite_v3_knownS__b100__s2.json: 54 simulations, protocol says 60
- **C** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__sim_design_composite_v3_knownS__b100__s3.json: 50 simulations, protocol says 60
- **C** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__sim_design_composite_v3_knownS__b100__s4.json: 50 simulations, protocol says 60
- **C** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__sim_design_composite_v3_knownS__b100__s5.json: 48 simulations, protocol says 60
- **C** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__sim_design_composite_v3_knownS__b100__s6.json: 51 simulations, protocol says 60
- **C** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__sim_design_composite_v3_knownS__b100__s7.json: 44 simulations, protocol says 60
- **C** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__sim_design_composite_v3_knownS__b100__s8.json: 46 simulations, protocol says 60
- **C** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__sim_design_composite_v3_knownS__b100__s9.json: 42 simulations, protocol says 60
- **C** RE41_priority_bump_lam1.5_dnat_72ae58__ours_v3_knownS__b100__s0.json: 62 simulations, protocol says 66
- **C** RE41_priority_bump_lam1.5_dnat_72ae58__ours_v3_knownS__b100__s1.json: 54 simulations, protocol says 66
- **C** RE41_priority_bump_lam1.5_dnat_72ae58__ours_v3_knownS__b100__s2.json: 62 simulations, protocol says 66
- **C** RE41_priority_bump_lam1.5_dnat_72ae58__ours_v3_knownS__b100__s3.json: 64 simulations, protocol says 66
- **C** RE41_priority_bump_lam1.5_dnat_72ae58__ours_v3_knownS__b100__s4.json: 64 simulations, protocol says 66
- **C** RE41_priority_bump_lam1.5_dnat_72ae58__ours_v3_knownS__b100__s5.json: 56 simulations, protocol says 66
- **C** RE41_priority_bump_lam1.5_dnat_72ae58__ours_v3_knownS__b100__s6.json: 60 simulations, protocol says 66
- **C** RE41_priority_bump_lam1.5_dnat_72ae58__ours_v3_knownS__b100__s7.json: 57 simulations, protocol says 66
- **C** RE41_priority_bump_lam1.5_dnat_72ae58__ours_v3_knownS__b100__s8.json: 58 simulations, protocol says 66
- **C** RE41_priority_bump_lam1.5_dnat_72ae58__ours_v3_knownS__b100__s9.json: 59 simulations, protocol says 66
- **C** RE41_priority_bump_lam1.5_dnat_72ae58__sim_design_composite_v3_knownS__b100__s0.json: 54 simulations, protocol says 66
- **C** RE41_priority_bump_lam1.5_dnat_72ae58__sim_design_composite_v3_knownS__b100__s1.json: 57 simulations, protocol says 66
- **C** RE41_priority_bump_lam1.5_dnat_72ae58__sim_design_composite_v3_knownS__b100__s2.json: 53 simulations, protocol says 66
- **C** RE41_priority_bump_lam1.5_dnat_72ae58__sim_design_composite_v3_knownS__b100__s3.json: 61 simulations, protocol says 66
- **C** RE41_priority_bump_lam1.5_dnat_72ae58__sim_design_composite_v3_knownS__b100__s4.json: 57 simulations, protocol says 66
- **C** RE41_priority_bump_lam1.5_dnat_72ae58__sim_design_composite_v3_knownS__b100__s5.json: 61 simulations, protocol says 66
- **C** RE41_priority_bump_lam1.5_dnat_72ae58__sim_design_composite_v3_knownS__b100__s6.json: 56 simulations, protocol says 66
- **C** RE41_priority_bump_lam1.5_dnat_72ae58__sim_design_composite_v3_knownS__b100__s7.json: 62 simulations, protocol says 66
- **C** RE41_priority_bump_lam1.5_dnat_72ae58__sim_design_composite_v3_knownS__b100__s8.json: 59 simulations, protocol says 66
- **C** RE41_priority_bump_lam1.5_dnat_72ae58__sim_design_composite_v3_knownS__b100__s9.json: 54 simulations, protocol says 66
- **C** RE41_target_then_min_bump_lam0.956_dnat_c5a644__ours_v3_knownS__b100__s0.json: 60 simulations, protocol says 66
- **C** RE41_target_then_min_bump_lam0.956_dnat_c5a644__ours_v3_knownS__b100__s1.json: 56 simulations, protocol says 66
- **C** RE41_target_then_min_bump_lam0.956_dnat_c5a644__ours_v3_knownS__b100__s2.json: 58 simulations, protocol says 66
- **C** RE41_target_then_min_bump_lam0.956_dnat_c5a644__ours_v3_knownS__b100__s3.json: 57 simulations, protocol says 66
- **C** RE41_target_then_min_bump_lam0.956_dnat_c5a644__ours_v3_knownS__b100__s4.json: 54 simulations, protocol says 66
- **C** RE41_target_then_min_bump_lam0.956_dnat_c5a644__ours_v3_knownS__b100__s5.json: 57 simulations, protocol says 66
- **C** RE41_target_then_min_bump_lam0.956_dnat_c5a644__ours_v3_knownS__b100__s6.json: 60 simulations, protocol says 66
- **C** RE41_target_then_min_bump_lam0.956_dnat_c5a644__ours_v3_knownS__b100__s7.json: 53 simulations, protocol says 66
- **C** RE41_target_then_min_bump_lam0.956_dnat_c5a644__ours_v3_knownS__b100__s8.json: 60 simulations, protocol says 66
- **C** RE41_target_then_min_bump_lam0.956_dnat_c5a644__ours_v3_knownS__b100__s9.json: 52 simulations, protocol says 66
- **C** RE41_target_then_min_bump_lam0.956_dnat_c5a644__sim_design_composite_v3_knownS__b100__s0.json: 59 simulations, protocol says 66
- **C** RE41_target_then_min_bump_lam0.956_dnat_c5a644__sim_design_composite_v3_knownS__b100__s1.json: 59 simulations, protocol says 66
- **C** RE41_target_then_min_bump_lam0.956_dnat_c5a644__sim_design_composite_v3_knownS__b100__s2.json: 57 simulations, protocol says 66
- **C** RE41_target_then_min_bump_lam0.956_dnat_c5a644__sim_design_composite_v3_knownS__b100__s3.json: 59 simulations, protocol says 66
- **C** RE41_target_then_min_bump_lam0.956_dnat_c5a644__sim_design_composite_v3_knownS__b100__s4.json: 56 simulations, protocol says 66
- **C** RE41_target_then_min_bump_lam0.956_dnat_c5a644__sim_design_composite_v3_knownS__b100__s5.json: 56 simulations, protocol says 66
- **C** RE41_target_then_min_bump_lam0.956_dnat_c5a644__sim_design_composite_v3_knownS__b100__s6.json: 56 simulations, protocol says 66
- **C** RE41_target_then_min_bump_lam0.956_dnat_c5a644__sim_design_composite_v3_knownS__b100__s7.json: 56 simulations, protocol says 66
- **C** RE41_target_then_min_bump_lam0.956_dnat_c5a644__sim_design_composite_v3_knownS__b100__s8.json: 56 simulations, protocol says 66
- **C** RE41_target_then_min_bump_lam0.956_dnat_c5a644__sim_design_composite_v3_knownS__b100__s9.json: 55 simulations, protocol says 66
- **C** RE42_priority_bump_lam2.95_dnat_7dc533__ours_v3_knownS__b100__s0.json: 59 simulations, protocol says 64
- **C** RE42_priority_bump_lam2.95_dnat_7dc533__ours_v3_knownS__b100__s1.json: 54 simulations, protocol says 64
- **C** RE42_priority_bump_lam2.95_dnat_7dc533__ours_v3_knownS__b100__s2.json: 56 simulations, protocol says 64
- **C** RE42_priority_bump_lam2.95_dnat_7dc533__ours_v3_knownS__b100__s3.json: 52 simulations, protocol says 64
- **C** RE42_priority_bump_lam2.95_dnat_7dc533__ours_v3_knownS__b100__s4.json: 49 simulations, protocol says 64
- **C** RE42_priority_bump_lam2.95_dnat_7dc533__ours_v3_knownS__b100__s5.json: 52 simulations, protocol says 64
- **C** RE42_priority_bump_lam2.95_dnat_7dc533__ours_v3_knownS__b100__s6.json: 61 simulations, protocol says 64
- **C** RE42_priority_bump_lam2.95_dnat_7dc533__ours_v3_knownS__b100__s7.json: 60 simulations, protocol says 64
- **C** RE42_priority_bump_lam2.95_dnat_7dc533__ours_v3_knownS__b100__s8.json: 46 simulations, protocol says 64
- **C** RE42_priority_bump_lam2.95_dnat_7dc533__ours_v3_knownS__b100__s9.json: 56 simulations, protocol says 64
- **C** RE42_priority_bump_lam2.95_dnat_7dc533__sim_design_composite_v3_knownS__b100__s0.json: 49 simulations, protocol says 64
- **C** RE42_priority_bump_lam2.95_dnat_7dc533__sim_design_composite_v3_knownS__b100__s1.json: 58 simulations, protocol says 64
- **C** RE42_priority_bump_lam2.95_dnat_7dc533__sim_design_composite_v3_knownS__b100__s2.json: 53 simulations, protocol says 64
- **C** RE42_priority_bump_lam2.95_dnat_7dc533__sim_design_composite_v3_knownS__b100__s3.json: 56 simulations, protocol says 64
- **C** RE42_priority_bump_lam2.95_dnat_7dc533__sim_design_composite_v3_knownS__b100__s4.json: 52 simulations, protocol says 64
- **C** RE42_priority_bump_lam2.95_dnat_7dc533__sim_design_composite_v3_knownS__b100__s5.json: 60 simulations, protocol says 64
- **C** RE42_priority_bump_lam2.95_dnat_7dc533__sim_design_composite_v3_knownS__b100__s6.json: 54 simulations, protocol says 64
- **C** RE42_priority_bump_lam2.95_dnat_7dc533__sim_design_composite_v3_knownS__b100__s7.json: 58 simulations, protocol says 64
- **C** RE42_priority_bump_lam2.95_dnat_7dc533__sim_design_composite_v3_knownS__b100__s8.json: 56 simulations, protocol says 64
- **C** RE42_priority_bump_lam2.95_dnat_7dc533__sim_design_composite_v3_knownS__b100__s9.json: 58 simulations, protocol says 64
- **C** RE61_priority_bump_lam2.38_dnat_2e97c5__ours_v3_knownS__b100__s0.json: 57 simulations, protocol says 58
- **C** RE61_priority_bump_lam2.38_dnat_2e97c5__ours_v3_knownS__b100__s1.json: 53 simulations, protocol says 58
- **C** RE61_priority_bump_lam2.38_dnat_2e97c5__ours_v3_knownS__b100__s2.json: 51 simulations, protocol says 58
- **C** RE61_priority_bump_lam2.38_dnat_2e97c5__ours_v3_knownS__b100__s3.json: 56 simulations, protocol says 58
- **C** RE61_priority_bump_lam2.38_dnat_2e97c5__ours_v3_knownS__b100__s4.json: 51 simulations, protocol says 58
- **C** RE61_priority_bump_lam2.38_dnat_2e97c5__ours_v3_knownS__b100__s5.json: 53 simulations, protocol says 58
- **C** RE61_priority_bump_lam2.38_dnat_2e97c5__ours_v3_knownS__b100__s6.json: 52 simulations, protocol says 58
- **C** RE61_priority_bump_lam2.38_dnat_2e97c5__ours_v3_knownS__b100__s7.json: 56 simulations, protocol says 58
- **C** RE61_priority_bump_lam2.38_dnat_2e97c5__ours_v3_knownS__b100__s8.json: 57 simulations, protocol says 58
- **C** RE61_priority_bump_lam2.38_dnat_2e97c5__ours_v3_knownS__b100__s9.json: 51 simulations, protocol says 58
- **C** RE61_priority_bump_lam2.38_dnat_2e97c5__sim_design_composite_v3_knownS__b100__s0.json: 49 simulations, protocol says 58
- **C** RE61_priority_bump_lam2.38_dnat_2e97c5__sim_design_composite_v3_knownS__b100__s1.json: 46 simulations, protocol says 58
- **C** RE61_priority_bump_lam2.38_dnat_2e97c5__sim_design_composite_v3_knownS__b100__s2.json: 44 simulations, protocol says 58
- **C** RE61_priority_bump_lam2.38_dnat_2e97c5__sim_design_composite_v3_knownS__b100__s3.json: 57 simulations, protocol says 58
- **C** RE61_priority_bump_lam2.38_dnat_2e97c5__sim_design_composite_v3_knownS__b100__s4.json: 45 simulations, protocol says 58
- **C** RE61_priority_bump_lam2.38_dnat_2e97c5__sim_design_composite_v3_knownS__b100__s5.json: 53 simulations, protocol says 58
- **C** RE61_priority_bump_lam2.38_dnat_2e97c5__sim_design_composite_v3_knownS__b100__s6.json: 51 simulations, protocol says 58
- **C** RE61_priority_bump_lam2.38_dnat_2e97c5__sim_design_composite_v3_knownS__b100__s7.json: 56 simulations, protocol says 58
- **C** RE61_priority_bump_lam2.38_dnat_2e97c5__sim_design_composite_v3_knownS__b100__s8.json: 43 simulations, protocol says 58
- **C** RE61_priority_bump_lam2.38_dnat_2e97c5__sim_design_composite_v3_knownS__b100__s9.json: 49 simulations, protocol says 58
- **C** RE61_target_then_min_bump_lam1.15_dnat_73f5ac__ours_v3_knownS__b100__s0.json: 54 simulations, protocol says 58
- **C** RE61_target_then_min_bump_lam1.15_dnat_73f5ac__ours_v3_knownS__b100__s3.json: 54 simulations, protocol says 58
- **C** RE61_target_then_min_bump_lam1.15_dnat_73f5ac__ours_v3_knownS__b100__s4.json: 56 simulations, protocol says 58
- **C** RE61_target_then_min_bump_lam1.15_dnat_73f5ac__ours_v3_knownS__b100__s6.json: 52 simulations, protocol says 58
- **C** RE61_target_then_min_bump_lam1.15_dnat_73f5ac__ours_v3_knownS__b100__s7.json: 57 simulations, protocol says 58
- **C** RE61_target_then_min_bump_lam1.15_dnat_73f5ac__ours_v3_knownS__b100__s8.json: 57 simulations, protocol says 58
- **C** RE61_target_then_min_bump_lam1.15_dnat_73f5ac__ours_v3_knownS__b100__s9.json: 55 simulations, protocol says 58
- **C** RE61_target_then_min_bump_lam1.15_dnat_73f5ac__sim_design_composite_v3_knownS__b100__s0.json: 39 simulations, protocol says 58
- **C** RE61_target_then_min_bump_lam1.15_dnat_73f5ac__sim_design_composite_v3_knownS__b100__s1.json: 49 simulations, protocol says 58
- **C** RE61_target_then_min_bump_lam1.15_dnat_73f5ac__sim_design_composite_v3_knownS__b100__s2.json: 40 simulations, protocol says 58
- **C** RE61_target_then_min_bump_lam1.15_dnat_73f5ac__sim_design_composite_v3_knownS__b100__s3.json: 38 simulations, protocol says 58
- **C** RE61_target_then_min_bump_lam1.15_dnat_73f5ac__sim_design_composite_v3_knownS__b100__s4.json: 51 simulations, protocol says 58
- **C** RE61_target_then_min_bump_lam1.15_dnat_73f5ac__sim_design_composite_v3_knownS__b100__s5.json: 47 simulations, protocol says 58
- **C** RE61_target_then_min_bump_lam1.15_dnat_73f5ac__sim_design_composite_v3_knownS__b100__s6.json: 51 simulations, protocol says 58
- **C** RE61_target_then_min_bump_lam1.15_dnat_73f5ac__sim_design_composite_v3_knownS__b100__s7.json: 40 simulations, protocol says 58
- **C** RE61_target_then_min_bump_lam1.15_dnat_73f5ac__sim_design_composite_v3_knownS__b100__s8.json: 53 simulations, protocol says 58
- **C** RE61_target_then_min_bump_lam1.15_dnat_73f5ac__sim_design_composite_v3_knownS__b100__s9.json: 52 simulations, protocol says 58
- **C** per-run information access, counts and budgets: 277 violation(s) in 420 runs {'sims': 277}

## A. Ground truth (U, regret, optimum, reference levels) — FAIL

- **FAIL** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: logged optimum is beaten: u_opt(log) = 1.32222499 < 1.33422299 found by design in RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s5.json (+ polish) (gap 0.012 = 0.178 s); every regret of this task is too small by that amount
- **FAIL** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: a design logged by ours_v3_knownS seed 3 has U = 1.32682517 above the cached optimum 1.32222499
- **FAIL** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: a design logged by ours_v3_knownS seed 5 has U = 1.33401256 above the cached optimum 1.32222499
- **FAIL** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: a design logged by ours_v3_knownS seed 8 has U = 1.32996913 above the cached optimum 1.32222499
- **FAIL** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: a design logged by ours_v3_knownS seed 9 has U = 1.3291073 above the cached optimum 1.32222499
- **FAIL** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: a design logged by pbo_v3_knownS seed 1 has U = 1.32720998 above the cached optimum 1.32222499
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v3_knownS__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v3_knownS__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v3_knownS__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v3_knownS__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v3_knownS__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v3_knownS__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v3_knownS__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v3_knownS__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v3_knownS__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v3_knownS__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.012 (0.178 s)
- **FAIL** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: 4 run(s) with regret below −0.0001 s
  - RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s5.json (-0.00875); RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v3_knownS__b100__s1.json (-0.00498); RE35_priority_bump_lam0.964_dnat_40bff6__pbo_v3_knownS__b100__s8.json (-0.00225); RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s0.json (-0.00755)
- **FAIL** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: reference levels written in the logs (`refs`: BOPE floor 0.67765, best corner 0.26127) DIFFER from the audit's (0.70023, 0.26245)
- **FAIL** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: logged optimum is beaten: u_opt(log) = 0.864105006 < 0.869924866 found by design in RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s1.json (+ polish) (gap 0.00582 = 0.0966 s); every regret of this task is too small by that amount
- **FAIL** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: a design logged by ours_v3_knownS seed 1 has U = 0.869613996 above the cached optimum 0.864105006
- **FAIL** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: a design logged by pbo_v3_knownS seed 0 has U = 0.866547589 above the cached optimum 0.864105006
- **FAIL** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: a design logged by pbo_v3_knownS seed 8 has U = 0.864914047 above the cached optimum 0.864105006
- **FAIL** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: a design logged by sim_design_composite_v3_knownS seed 5 has U = 0.865732451 above the cached optimum 0.864105006
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v3_knownS__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v3_knownS__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v3_knownS__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v3_knownS__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v3_knownS__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v3_knownS__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v3_knownS__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v3_knownS__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v3_knownS__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__pbo_v3_knownS__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s0.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s1.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s2.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s3.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s4.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s5.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s6.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s7.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s8.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s9.json: logged regret differs from (audit optimum − audit U) by up to 0.00582 (0.0966 s)
- **FAIL** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: reference levels written in the logs (`refs`: BOPE floor 0.61755, best corner 0.25888) DIFFER from the audit's (0.59915, 0.26191)
- **WARN** RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100: 2 method(s) do not beat a trivial reference level in mean final regret (best corner 0.6102, centre 0.1065, BOPE floor 0.7508)
  - ours_v3_knownS (0.0329, n = 10): best of 231 random; pbo_v3_knownS (0.0434, n = 10): best of 200 random
- **WARN** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: boundary optimum — 0/7 coordinates of x* on a bound; best cube corner has regret 3.9 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: near-deterministic human — sd(U)/s = 8.3, range(U)/s = 45, random pairs answered against the true order 4.7 % of the time; latent variance 70 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100: boundary optimum — 4/7 coordinates of x* on a bound; best cube corner has regret 5.1 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 1.2513, centre 0.7386, BOPE floor 1.6249)
  - ours_v3_knownS (0.1121, n = 10): best of 209 random
- **WARN** RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100: near-deterministic human — sd(U)/s = 16.3, range(U)/s = 93, random pairs answered against the true order 2.5 % of the time; latent variance 266 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100: 1 method(s) do not beat a trivial reference level in mean final regret (best corner 0.6432, centre 0.7628, BOPE floor 0.6414)
  - ours_v3_knownS (0.0435, n = 10): best of 228 random
- **WARN** RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100: boundary optimum — 3/6 coordinates of x* on a bound; best cube corner has regret 6.4 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100: near-deterministic human — sd(U)/s = 12.2, range(U)/s = 77, random pairs answered against the true order 3.3 % of the time; latent variance 149 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: boundary optimum — 0/7 coordinates of x* on a bound; best cube corner has regret 4.3 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: near-deterministic human — sd(U)/s = 16.3, range(U)/s = 84, random pairs answered against the true order 2.9 % of the time; latent variance 265 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100: trivial design nearly optimal — the cube centre has regret 0.44 s (< 1 s): a method can score well on this task without learning anything
- **WARN** RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100: 2 method(s) do not beat a trivial reference level in mean final regret (best corner 0.6601, centre 0.0307, BOPE floor 0.6942)
  - ours_v3_knownS (0.0501, n = 10): centre, best of 227 random; pbo_v3_knownS (0.0327, n = 10): centre, best of 200 random
- **WARN** RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100: boundary optimum — 2/5 coordinates of x* on a bound; best cube corner has regret 4.2 s. A method that parks on corners looks good without learning; compare every method with the best-corner line
- **WARN** RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100: near-deterministic human — sd(U)/s = 11.3, range(U)/s = 54, random pairs answered against the true order 3.4 % of the time; latent variance 129 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100: near-deterministic human — sd(U)/s = 14.3, range(U)/s = 90, random pairs answered against the true order 2.9 % of the time; latent variance 204 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100: near-deterministic human — sd(U)/s = 13.4, range(U)/s = 112, random pairs answered against the true order 3.0 % of the time; latent variance 180 must be representable by every preference model (check output-scale priors/bounds)
- **WARN** RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100: near-deterministic human — sd(U)/s = 20.2, range(U)/s = 109, random pairs answered against the true order 2.0 % of the time; latent variance 407 must be representable by every preference model (check output-scale priors/bounds)
- **INFO** recomputed: U at 4200 recommendations (max |diff| 3.7e-13), 4200 regrets (max 1.2e-02), 14980 simulation outputs (max 1.4e-15), 0 oracle values (max 0.0e+00)
- PASS × 158 (e.g. RE21: normalisation ranges in the config equal the audit's re-estimate from the stated rule (max rel. dev 0.0e+00))

**Reference levels per task (regret in U units and in noise scales s; all from the audit's own optimum)**

| task | s | sd(U)/s | BT error, random pairs | x* coords on bound | BOPE floor | best corner | centre |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | 0.07800 | 6.6 | 6.0 % | 1/4 | 0.7810 (10.0 s) | 0.4351 (5.6 s) | 0.5151 (7 s) |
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
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | 0.06797 | 20.2 | 2.0 % | 1/4 | 0.6811 (10.0 s) | 1.0898 (16.0 s) | 0.8049 (12 s) |

**Methods against the reference levels (design count N = N_S + 2 N_D; 'seeds below' = seeds whose final regret is below the level)**

| task | method | seeds | mean final regret | N | E[best of N random] | seeds below best corner | seeds below BOPE floor | levels NOT beaten in mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | ours_v3_knownS | 10 | 0.0235 | 239 | 0.0718 | 10/10 | 10/10 | – |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0174 | 200 | 0.0774 | 10/10 | 10/10 | – |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0.0236 | 250 | 0.0704 | 10/10 | 10/10 | – |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | ours_v3_knownS | 10 | 0.0329 | 231 | 0.0305 | 10/10 | 10/10 | best of 231 random |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0434 | 200 | 0.0325 | 10/10 | 10/10 | best of 200 random |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0.0279 | 250 | 0.0294 | 10/10 | 10/10 | – |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | ours_v3_knownS | 10 | 0.0509 | 236 | 0.1047 | 10/10 | 10/10 | – |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0510 | 200 | 0.1100 | 10/10 | 10/10 | – |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0.0616 | 257 | 0.1021 | 10/10 | 10/10 | – |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | ours_v3_knownS | 10 | 0.0899 | 226 | 0.1620 | 10/10 | 10/10 | – |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0517 | 200 | 0.1665 | 10/10 | 10/10 | – |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0.0676 | 257 | 0.1574 | 10/10 | 10/10 | – |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | ours_v3_knownS | 10 | 0.1121 | 209 | 0.0443 | 10/10 | 10/10 | best of 209 random |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0288 | 200 | 0.0456 | 10/10 | 10/10 | – |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0.0284 | 249 | 0.0395 | 10/10 | 10/10 | – |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | ours_v3_knownS | 10 | 0.0435 | 228 | 0.0432 | 10/10 | 10/10 | best of 228 random |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0088 | 200 | 0.0463 | 10/10 | 10/10 | – |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0.0303 | 245 | 0.0416 | 10/10 | 10/10 | – |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | ours_v3_knownS | 10 | 0.1467 | 223 | 0.6119 | 10/10 | 10/10 | – |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0845 | 200 | 0.6311 | 10/10 | 10/10 | – |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0.0322 | 255 | 0.5889 | 10/10 | 10/10 | – |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | ours_v3_knownS | 10 | 0.0439 | 229 | 0.3343 | 10/10 | 10/10 | – |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0314 | 200 | 0.3473 | 10/10 | 10/10 | – |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0.0476 | 253 | 0.3250 | 10/10 | 10/10 | – |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | ours_v3_knownS | 10 | 0.0496 | 232 | 0.0730 | 10/10 | 10/10 | – |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0491 | 200 | 0.0768 | 10/10 | 10/10 | – |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0.0466 | 256 | 0.0706 | 10/10 | 10/10 | – |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | ours_v3_knownS | 10 | 0.0501 | 227 | 0.0220 | 10/10 | 10/10 | centre, best of 227 random |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0327 | 200 | 0.0235 | 10/10 | 10/10 | centre, best of 200 random |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0.0105 | 249 | 0.0210 | 10/10 | 10/10 | – |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | ours_v3_knownS | 10 | 0.0410 | 227 | 0.1894 | 10/10 | 10/10 | – |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0271 | 200 | 0.1971 | 10/10 | 10/10 | – |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0.0600 | 255 | 0.1826 | 10/10 | 10/10 | – |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | ours_v3_knownS | 10 | 0.0872 | 219 | 0.4031 | 10/10 | 10/10 | – |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0732 | 200 | 0.4163 | 10/10 | 10/10 | – |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0.0652 | 257 | 0.3811 | 10/10 | 10/10 | – |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | ours_v3_knownS | 10 | 0.0251 | 202 | 0.1139 | 10/10 | 10/10 | – |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0303 | 200 | 0.1146 | 10/10 | 10/10 | – |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0.0921 | 246 | 0.1002 | 10/10 | 10/10 | – |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | ours_v3_knownS | 10 | 0.0065 | 227 | 0.0897 | 10/10 | 10/10 | – |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0147 | 200 | 0.0954 | 10/10 | 10/10 | – |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0.0110 | 248 | 0.0860 | 10/10 | 10/10 | – |

## B. Simulated human (calibration, orientation, dependence, query quality) — WARN

- **WARN** RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100: pbo_v3_knownS [D] 26 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100: sim_design_composite_v3_knownS [D] 24 % of pairs repeat an earlier pair of the same run
- **WARN** RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100: ours_v3_knownS [D] 28 % of pairs repeat an earlier pair of the same run
- **WARN** RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100: ours_v3_knownS [D] 24 % of pairs repeat an earlier pair of the same run
- **WARN** RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100: pbo_v3_knownS [D] 24 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100: ours_v3_knownS [D] 27 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100: pbo_v3_knownS [D] 23 % of pairs repeat an earlier pair of the same run
- **WARN** RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100: sim_design_composite_v3_knownS [D] 22 % of pairs repeat an earlier pair of the same run
- **WARN** RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v3_knownS [O] 92 % (median |gap| 6.7 s)
- **WARN** RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v3_knownS [O] 79 % (median |gap| 7.2 s)
- **WARN** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v3_knownS [O] 82 % (median |gap| 8.6 s)
- **WARN** RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v3_knownS [O] 55 % (median |gap| 3.8 s)
- **WARN** RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v3_knownS [O] 64 % (median |gap| 5.1 s)
- **WARN** RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v3_knownS [O] 69 % (median |gap| 4.4 s)
- **WARN** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v3_knownS [O] 87 % (median |gap| 11.4 s)
- **WARN** RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v3_knownS [O] 81 % (median |gap| 7.2 s)
- **WARN** RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v3_knownS [O] 73 % (median |gap| 5.6 s)
- **WARN** RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v3_knownS [O] 66 % (median |gap| 5.4 s)
- **WARN** RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v3_knownS [O] 70 % (median |gap| 5.5 s)
- **WARN** RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100: for 1 (method, query type) cell(s) more than half of the asked pairs are foregone conclusions (|gap| > 3 s): the human budget is mostly spent on questions whose answer is known in advance
  - ours_v3_knownS [O] 75 % (median |gap| 7.3 s)
- PASS × 58 (e.g. RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100: ours_v3_knownS [D] n = 926: labels consistent with Bernoulli(sigmoid(gap/s)) (z = +0.25, agreement 0.692 vs expected 0.704, scale multiplier 0.92))
- **PASS** all O-comparisons pooled (n = 2071, 322 independent human draws (seed × comparison index) shared across runs): cluster-robust z = -0.06, p = 0.953 (naive z assuming independent runs: -0.09)
- **PASS** all D-comparisons pooled (n = 39929, 1000 independent human draws (seed × comparison index) shared across runs): cluster-robust z = +0.68, p = 0.494 (naive z assuming independent runs: +3.61)

**Simulated human: calibration, orientation, dependence (per task, method, query type)**

| task | method | type | n | observed P(first) | expected | z | agreement with true order (obs / exp) | fitted 1/s multiplier | dependence on a |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | ours_v3_knownS | D | 926 | 0.511 | 0.507 | +0.25 (z) | 0.692 / 0.704 | 0.92 (p=0.45) | weight of a: 0.94 (should be 1; LR p = 0.19; logL(U) − logL(g∘h only) = +513.0) |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | ours_v3_knownS | O | 74 | 0.703 | 0.689 | +0.90 (MC) | 0.986 / 0.981 | 1.49 (p=0.39) | weight of a: -0.09 (should be 0; LR p = 0.65; logL(g) − logL(g + a) = +155.0) |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 0.523 | 0.513 | +0.77 (z) | 0.675 / 0.697 | 0.92 (p=0.39) | weight of a: 0.98 (should be 1; LR p = 0.68; logL(U) − logL(g∘h only) = +409.6) |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 0.523 | 0.520 | +0.21 (z) | 0.676 / 0.673 | 0.99 (p=0.93) | weight of a: 1.04 (should be 1; LR p = 0.42; logL(U) − logL(g∘h only) = +460.1) |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | ours_v3_knownS | D | 885 | 0.503 | 0.489 | +0.95 (z) | 0.692 / 0.677 | 1.06 (p=0.58) | weight of a: 0.95 (should be 1; LR p = 0.08; logL(U) − logL(g∘h only) = +592.3) |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | ours_v3_knownS | O | 115 | 0.539 | 0.554 | -0.84 (MC) | 0.957 / 0.951 | 1.02 (p=0.95) | weight of a: 0.10 (should be 0; LR p = 0.25; logL(g) − logL(g + a) = +291.5) |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 0.521 | 0.506 | +1.07 (z) | 0.681 / 0.676 | 1.01 (p=0.96) | weight of a: 1.01 (should be 1; LR p = 0.65; logL(U) − logL(g∘h only) = +608.7) |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 0.501 | 0.494 | +0.49 (z) | 0.673 / 0.691 | 0.97 (p=0.71) | weight of a: 0.99 (should be 1; LR p = 0.82; logL(U) − logL(g∘h only) = +686.4) |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | ours_v3_knownS | D | 894 | 0.528 | 0.516 | +0.82 (z) | 0.705 / 0.688 | 1.09 (p=0.41) | weight of a: 0.99 (should be 1; LR p = 0.89; logL(U) − logL(g∘h only) = +253.7) |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | ours_v3_knownS | O | 106 | 0.623 | 0.615 | +0.46 (MC) | 0.962 / 0.954 | 1.05 (p=0.88) | weight of a: 0.06 (should be 0; LR p = 0.43; logL(g) − logL(g + a) = +83.7) |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 0.521 | 0.505 | +1.24 (z) | 0.747 / 0.729 | 1.11 (p=0.28) | weight of a: 1.03 (should be 1; LR p = 0.57; logL(U) − logL(g∘h only) = +364.3) |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 0.510 | 0.501 | +0.64 (z) | 0.694 / 0.697 | 1.17 (p=0.14) | weight of a: 1.02 (should be 1; LR p = 0.66; logL(U) − logL(g∘h only) = +291.2) |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | ours_v3_knownS | D | 830 | 0.527 | 0.517 | +0.61 (z) | 0.686 / 0.683 | 1.03 (p=0.78) | weight of a: 0.94 (should be 1; LR p = 0.3; logL(U) − logL(g∘h only) = +242.9) |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | ours_v3_knownS | O | 170 | 0.612 | 0.604 | +0.37 (MC) | 0.900 / 0.885 | 1.07 (p=0.74) | weight of a: -0.00 (should be 0; LR p = 0.93; logL(g) − logL(g + a) = +249.5) |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 0.540 | 0.522 | +1.41 (z) | 0.723 / 0.721 | 1.10 (p=0.33) | weight of a: 1.00 (should be 1; LR p = 0.97; logL(U) − logL(g∘h only) = +493.6) |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 0.511 | 0.494 | +1.24 (z) | 0.716 / 0.709 | 0.97 (p=0.72) | weight of a: 0.96 (should be 1; LR p = 0.38; logL(U) − logL(g∘h only) = +378.4) |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | ours_v3_knownS | D | 777 | 0.501 | 0.500 | +0.03 (z) | 0.664 / 0.689 | 0.90 (p=0.32) | weight of a: 0.96 (should be 1; LR p = 0.38; logL(U) − logL(g∘h only) = +275.7) |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | ours_v3_knownS | O | 223 | 0.552 | 0.567 | -0.74 (MC) | 0.834 / 0.856 | 0.83 (p=0.19) | weight of a: 0.02 (should be 0; LR p = 0.34; logL(g) − logL(g + a) = +626.9) |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 0.500 | 0.492 | +0.59 (z) | 0.702 / 0.694 | 1.15 (p=0.22) | weight of a: 1.02 (should be 1; LR p = 0.6; logL(U) − logL(g∘h only) = +524.5) |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 0.504 | 0.509 | -0.37 (z) | 0.669 / 0.677 | 1.04 (p=0.7) | weight of a: 1.07 (should be 1; LR p = 0.1; logL(U) − logL(g∘h only) = +471.1) |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | ours_v3_knownS | D | 879 | 0.526 | 0.512 | +0.95 (z) | 0.683 / 0.705 | 1.04 (p=0.7) | weight of a: 1.00 (should be 1; LR p = 0.93; logL(U) − logL(g∘h only) = +279.7) |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | ours_v3_knownS | O | 121 | 0.636 | 0.646 | -0.42 (MC) | 0.950 / 0.916 | 1.19 (p=0.49) | weight of a: -0.00 (should be 0; LR p = 0.9; logL(g) − logL(g + a) = +371.6) |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 0.543 | 0.539 | +0.31 (z) | 0.760 / 0.760 | 0.94 (p=0.59) | weight of a: 0.96 (should be 1; LR p = 0.4; logL(U) − logL(g∘h only) = +412.8) |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 0.516 | 0.514 | +0.12 (z) | 0.739 / 0.738 | 1.06 (p=0.6) | weight of a: 0.98 (should be 1; LR p = 0.69; logL(U) − logL(g∘h only) = +406.9) |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | ours_v3_knownS | D | 841 | 0.486 | 0.475 | +0.80 (z) | 0.738 / 0.731 | 1.05 (p=0.65) | weight of a: 1.01 (should be 1; LR p = 0.88; logL(U) − logL(g∘h only) = +239.2) |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | ours_v3_knownS | O | 159 | 0.503 | 0.518 | -0.60 (MC) | 0.874 / 0.869 | 1.09 (p=0.6) | weight of a: -0.01 (should be 0; LR p = 0.62; logL(g) − logL(g + a) = +519.0) |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 0.522 | 0.514 | +0.67 (z) | 0.741 / 0.742 | 1.00 (p=0.98) | weight of a: 1.11 (should be 1; LR p = 0.073; logL(U) − logL(g∘h only) = +357.6) |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 0.515 | 0.506 | +0.67 (z) | 0.733 / 0.726 | 1.05 (p=0.63) | weight of a: 1.04 (should be 1; LR p = 0.55; logL(U) − logL(g∘h only) = +650.7) |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | ours_v3_knownS | D | 871 | 0.493 | 0.492 | +0.02 (z) | 0.693 / 0.689 | 1.02 (p=0.85) | weight of a: 0.99 (should be 1; LR p = 0.88; logL(U) − logL(g∘h only) = +378.3) |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | ours_v3_knownS | O | 129 | 0.713 | 0.667 | +2.41 (MC) | 0.907 / 0.937 | 0.93 (p=0.71) | weight of a: -0.02 (should be 0; LR p = 0.41; logL(g) − logL(g + a) = +753.4) |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 0.531 | 0.517 | +1.14 (z) | 0.741 / 0.760 | 0.94 (p=0.57) | weight of a: 0.99 (should be 1; LR p = 0.89; logL(U) − logL(g∘h only) = +529.6) |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 0.513 | 0.500 | +1.09 (z) | 0.732 / 0.747 | 0.96 (p=0.71) | weight of a: 1.01 (should be 1; LR p = 0.85; logL(U) − logL(g∘h only) = +476.5) |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | ours_v3_knownS | D | 878 | 0.516 | 0.504 | +0.82 (z) | 0.667 / 0.682 | 0.92 (p=0.48) | weight of a: 1.08 (should be 1; LR p = 0.19; logL(U) − logL(g∘h only) = +236.5) |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | ours_v3_knownS | O | 122 | 0.566 | 0.583 | -1.34 (MC) | 0.984 / 0.975 | 1.26 (p=0.49) | weight of a: -0.05 (should be 0; LR p = 0.67; logL(g) − logL(g + a) = +63.5) |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 0.524 | 0.510 | +1.11 (z) | 0.733 / 0.719 | 1.10 (p=0.36) | weight of a: 1.02 (should be 1; LR p = 0.7; logL(U) − logL(g∘h only) = +275.4) |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 0.520 | 0.508 | +0.88 (z) | 0.705 / 0.709 | 0.92 (p=0.45) | weight of a: 1.03 (should be 1; LR p = 0.64; logL(U) − logL(g∘h only) = +267.2) |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | ours_v3_knownS | D | 865 | 0.513 | 0.499 | +0.95 (z) | 0.704 / 0.689 | 1.03 (p=0.79) | weight of a: 1.01 (should be 1; LR p = 0.58; logL(U) − logL(g∘h only) = +588.6) |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | ours_v3_knownS | O | 135 | 0.504 | 0.499 | +0.30 (MC) | 0.978 / 0.956 | 1.62 (p=0.12) | weight of a: -0.03 (should be 0; LR p = 0.74; logL(g) − logL(g + a) = +219.0) |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 0.489 | 0.490 | -0.08 (z) | 0.725 / 0.724 | 0.92 (p=0.33) | weight of a: 1.01 (should be 1; LR p = 0.61; logL(U) − logL(g∘h only) = +667.4) |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 0.495 | 0.488 | +0.52 (z) | 0.705 / 0.684 | 1.25 (p=0.025) | weight of a: 1.02 (should be 1; LR p = 0.36; logL(U) − logL(g∘h only) = +629.0) |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | ours_v3_knownS | D | 861 | 0.515 | 0.515 | -0.04 (z) | 0.693 / 0.684 | 1.02 (p=0.89) | weight of a: 0.91 (should be 1; LR p = 0.16; logL(U) − logL(g∘h only) = +136.5) |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | ours_v3_knownS | O | 139 | 0.626 | 0.651 | -1.41 (MC) | 0.921 / 0.941 | 0.79 (p=0.23) | weight of a: 0.01 (should be 0; LR p = 0.84; logL(g) − logL(g + a) = +105.6) |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 0.502 | 0.511 | -0.69 (z) | 0.721 / 0.721 | 0.98 (p=0.83) | weight of a: 0.98 (should be 1; LR p = 0.77; logL(U) − logL(g∘h only) = +269.9) |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 0.494 | 0.505 | -0.82 (z) | 0.716 / 0.688 | 1.16 (p=0.16) | weight of a: 0.98 (should be 1; LR p = 0.7; logL(U) − logL(g∘h only) = +188.8) |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | ours_v3_knownS | D | 812 | 0.522 | 0.508 | +0.99 (z) | 0.714 / 0.730 | 0.94 (p=0.61) | weight of a: 1.05 (should be 1; LR p = 0.47; logL(U) − logL(g∘h only) = +253.1) |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | ours_v3_knownS | O | 188 | 0.516 | 0.509 | +0.41 (MC) | 0.904 / 0.916 | 0.95 (p=0.8) | weight of a: 0.04 (should be 0; LR p = 0.023; logL(g) − logL(g + a) = +481.0) |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 0.485 | 0.492 | -0.64 (z) | 0.751 / 0.784 | 0.92 (p=0.37) | weight of a: 0.97 (should be 1; LR p = 0.24; logL(U) − logL(g∘h only) = +638.2) |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 0.501 | 0.500 | +0.07 (z) | 0.735 / 0.742 | 1.16 (p=0.12) | weight of a: 1.01 (should be 1; LR p = 0.61; logL(U) − logL(g∘h only) = +1236.0) |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | ours_v3_knownS | D | 730 | 0.522 | 0.503 | +1.23 (z) | 0.727 / 0.720 | 1.04 (p=0.72) | weight of a: 0.99 (should be 1; LR p = 0.75; logL(U) − logL(g∘h only) = +502.8) |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | ours_v3_knownS | O | 270 | 0.496 | 0.489 | +0.54 (MC) | 0.911 / 0.923 | 0.96 (p=0.82) | weight of a: 0.00 (should be 0; LR p = 1; logL(g) − logL(g + a) = +773.4) |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 0.523 | 0.511 | +0.93 (z) | 0.730 / 0.735 | 1.08 (p=0.52) | weight of a: 0.96 (should be 1; LR p = 0.31; logL(U) − logL(g∘h only) = +449.7) |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 0.524 | 0.509 | +1.19 (z) | 0.753 / 0.748 | 1.02 (p=0.85) | weight of a: 1.03 (should be 1; LR p = 0.46; logL(U) − logL(g∘h only) = +474.2) |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | ours_v3_knownS | D | 880 | 0.514 | 0.513 | +0.03 (z) | 0.762 / 0.749 | 1.33 (p=0.027) | weight of a: 0.95 (should be 1; LR p = 0.26; logL(U) − logL(g∘h only) = +550.2) |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | ours_v3_knownS | O | 120 | 0.525 | 0.525 | +0.00 (MC) | 0.950 / 0.940 | 1.09 (p=0.77) | weight of a: -0.02 (should be 0; LR p = 0.28; logL(g) − logL(g + a) = +502.0) |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 0.508 | 0.495 | +1.18 (z) | 0.777 / 0.783 | 1.13 (p=0.25) | weight of a: 0.99 (should be 1; LR p = 0.83; logL(U) − logL(g∘h only) = +1976.3) |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 0.506 | 0.503 | +0.22 (z) | 0.718 / 0.721 | 0.91 (p=0.36) | weight of a: 0.95 (should be 1; LR p = 0.16; logL(U) − logL(g∘h only) = +762.8) |

**Query quality**

| task | method | type | n | foregone (|gap| > 3 s) | median |gap| / s | near-duplicate | repeated pair | comparison designs on a cube vertex |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | ours_v3_knownS | D | 926 | 20 % | 0.6 | 0.0 % | 19 % | 9 % |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | ours_v3_knownS | O | 74 | 92 % | 6.7 | 0.0 % | 0 % | – |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 18 % | 0.5 | 0.0 % | 12 % | 6 % |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 16 % | 0.3 | 0.0 % | 16 % | 3 % |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | ours_v3_knownS | D | 885 | 15 % | 0.4 | 0.0 % | 9 % | 1 % |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | ours_v3_knownS | O | 115 | 79 % | 7.2 | 0.0 % | 0 % | – |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 15 % | 0.4 | 0.0 % | 15 % | 4 % |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 14 % | 0.5 | 0.0 % | 11 % | 1 % |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | ours_v3_knownS | D | 894 | 15 % | 0.5 | 0.0 % | 15 % | 2 % |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | ours_v3_knownS | O | 106 | 82 % | 8.6 | 0.0 % | 0 % | – |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 24 % | 0.7 | 0.0 % | 9 % | 8 % |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 19 % | 0.5 | 0.0 % | 14 % | 1 % |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | ours_v3_knownS | D | 830 | 14 % | 0.6 | 0.0 % | 20 % | 0 % |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | ours_v3_knownS | O | 170 | 55 % | 3.8 | 0.0 % | 0 % | – |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 23 % | 0.6 | 0.0 % | 8 % | 7 % |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 18 % | 0.6 | 0.0 % | 17 % | 1 % |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | ours_v3_knownS | D | 777 | 14 % | 0.5 | 0.0 % | 8 % | 1 % |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | ours_v3_knownS | O | 223 | 42 % | 2.5 | 0.0 % | 0 % | – |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 21 % | 0.5 | 0.0 % | 15 % | 8 % |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 16 % | 0.4 | 0.0 % | 14 % | 4 % |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | ours_v3_knownS | D | 879 | 21 % | 0.5 | 0.0 % | 15 % | 1 % |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | ours_v3_knownS | O | 121 | 64 % | 5.1 | 0.0 % | 0 % | – |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 35 % | 0.8 | 0.0 % | 26 % | 13 % |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 30 % | 0.6 | 0.0 % | 24 % | 6 % |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | ours_v3_knownS | D | 841 | 28 % | 0.6 | 0.0 % | 28 % | 5 % |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | ours_v3_knownS | O | 159 | 42 % | 2.5 | 0.0 % | 0 % | – |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 28 % | 0.7 | 0.0 % | 16 % | 5 % |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 25 % | 0.6 | 0.0 % | 18 % | 2 % |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | ours_v3_knownS | D | 871 | 22 % | 0.4 | 0.0 % | 24 % | 3 % |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | ours_v3_knownS | O | 129 | 69 % | 4.4 | 0.0 % | 0 % | – |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 34 % | 0.9 | 0.0 % | 19 % | 5 % |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 30 % | 0.8 | 0.0 % | 18 % | 2 % |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | ours_v3_knownS | D | 878 | 15 % | 0.5 | 0.0 % | 11 % | 1 % |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | ours_v3_knownS | O | 122 | 87 % | 11.4 | 0.0 % | 0 % | – |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 22 % | 0.7 | 0.0 % | 9 % | 6 % |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 20 % | 0.6 | 0.0 % | 15 % | 1 % |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | ours_v3_knownS | D | 865 | 16 % | 0.5 | 0.0 % | 10 % | 0 % |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | ours_v3_knownS | O | 135 | 81 % | 7.2 | 0.0 % | 0 % | – |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 20 % | 0.7 | 0.0 % | 6 % | 4 % |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 15 % | 0.4 | 0.0 % | 9 % | 1 % |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | ours_v3_knownS | D | 861 | 16 % | 0.4 | 0.0 % | 17 % | 4 % |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | ours_v3_knownS | O | 139 | 73 % | 5.6 | 0.0 % | 0 % | – |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 21 % | 0.6 | 0.0 % | 11 % | 6 % |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 19 % | 0.4 | 0.0 % | 18 % | 4 % |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | ours_v3_knownS | D | 812 | 27 % | 0.7 | 0.0 % | 20 % | 1 % |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | ours_v3_knownS | O | 188 | 66 % | 5.4 | 0.0 % | 0 % | – |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 34 % | 1.1 | 0.0 % | 9 % | 6 % |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 26 % | 0.9 | 0.0 % | 16 % | 0 % |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | ours_v3_knownS | D | 730 | 22 % | 0.6 | 0.0 % | 9 % | 0 % |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | ours_v3_knownS | O | 270 | 70 % | 5.5 | 0.0 % | 0 % | – |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 32 % | 0.6 | 0.0 % | 24 % | 8 % |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 34 % | 0.7 | 0.0 % | 20 % | 3 % |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | ours_v3_knownS | D | 880 | 35 % | 0.7 | 0.0 % | 27 % | 4 % |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | ours_v3_knownS | O | 120 | 75 % | 7.3 | 0.0 % | 0 % | – |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | pbo_v3_knownS | D | 1000 | 40 % | 1.3 | 0.0 % | 23 % | 13 % |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | sim_design_composite_v3_knownS | D | 1000 | 24 % | 0.6 | 0.0 % | 22 % | 2 % |

**Binned reliability, all O-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 468 | 0.003 | 0.002 | -0.16 |
| [0.02, 0.10) | 165 | 0.053 | 0.042 | -0.61 |
| [0.10, 0.30) | 157 | 0.191 | 0.217 | +0.84 |
| [0.30, 0.50) | 111 | 0.400 | 0.387 | -0.27 |
| [0.50, 0.70) | 99 | 0.603 | 0.646 | +0.89 |
| [0.70, 0.90) | 159 | 0.812 | 0.767 | -1.46 |
| [0.90, 0.98) | 163 | 0.950 | 0.957 | +0.41 |
| [0.98, 1.00) | 749 | 0.997 | 0.997 | -0.02 |

**Binned reliability, all D-comparisons in the directory (z per bin assumes independent runs; runs with the same seed share the human's random numbers)**

| bin of true P(first) | n | mean true P | observed frequency | z |
| --- | --- | --- | --- | --- |
| [0.00, 0.02) | 3774 | 0.002 | 0.002 | +0.09 |
| [0.02, 0.10) | 1273 | 0.056 | 0.044 | -1.85 |
| [0.10, 0.30) | 3034 | 0.212 | 0.193 | -2.63 |
| [0.30, 0.50) | 11675 | 0.425 | 0.445 | +4.35 |
| [0.50, 0.70) | 11703 | 0.574 | 0.589 | +3.18 |
| [0.70, 0.90) | 2960 | 0.789 | 0.782 | -0.87 |
| [0.90, 0.98) | 1223 | 0.946 | 0.934 | -1.83 |
| [0.98, 1.00) | 4287 | 0.998 | 0.999 | +1.47 |

## C. Information access and budgets — FAIL

- **FAIL** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__ours_v3_knownS__b100__s0.json: 53 simulations, protocol says 60
- **FAIL** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__ours_v3_knownS__b100__s1.json: 55 simulations, protocol says 60
- **FAIL** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__ours_v3_knownS__b100__s2.json: 59 simulations, protocol says 60
- **FAIL** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__ours_v3_knownS__b100__s3.json: 52 simulations, protocol says 60
- **FAIL** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__ours_v3_knownS__b100__s4.json: 54 simulations, protocol says 60
- **FAIL** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__ours_v3_knownS__b100__s5.json: 55 simulations, protocol says 60
- **FAIL** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__ours_v3_knownS__b100__s6.json: 58 simulations, protocol says 60
- **FAIL** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__ours_v3_knownS__b100__s7.json: 56 simulations, protocol says 60
- **FAIL** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__ours_v3_knownS__b100__s8.json: 51 simulations, protocol says 60
- **FAIL** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__ours_v3_knownS__b100__s9.json: 42 simulations, protocol says 60
- **FAIL** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__sim_design_composite_v3_knownS__b100__s0.json: 53 simulations, protocol says 60
- **FAIL** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__sim_design_composite_v3_knownS__b100__s1.json: 47 simulations, protocol says 60
- **FAIL** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__sim_design_composite_v3_knownS__b100__s2.json: 46 simulations, protocol says 60
- **FAIL** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__sim_design_composite_v3_knownS__b100__s3.json: 54 simulations, protocol says 60
- **FAIL** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__sim_design_composite_v3_knownS__b100__s4.json: 50 simulations, protocol says 60
- **FAIL** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__sim_design_composite_v3_knownS__b100__s5.json: 48 simulations, protocol says 60
- **FAIL** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__sim_design_composite_v3_knownS__b100__s6.json: 50 simulations, protocol says 60
- **FAIL** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__sim_design_composite_v3_knownS__b100__s7.json: 51 simulations, protocol says 60
- **FAIL** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__sim_design_composite_v3_knownS__b100__s8.json: 52 simulations, protocol says 60
- **FAIL** RE21_chebyshev_bump_lam1.82_dnat_77cfc3__sim_design_composite_v3_knownS__b100__s9.json: 51 simulations, protocol says 60
- **FAIL** RE33_priority_bump_lam0.728_dnat_ab210b__ours_v3_knownS__b100__s0.json: 55 simulations, protocol says 60
- **FAIL** RE33_priority_bump_lam0.728_dnat_ab210b__ours_v3_knownS__b100__s1.json: 52 simulations, protocol says 60
- **FAIL** RE33_priority_bump_lam0.728_dnat_ab210b__ours_v3_knownS__b100__s2.json: 55 simulations, protocol says 60
- **FAIL** RE33_priority_bump_lam0.728_dnat_ab210b__ours_v3_knownS__b100__s3.json: 51 simulations, protocol says 60
- **FAIL** RE33_priority_bump_lam0.728_dnat_ab210b__ours_v3_knownS__b100__s4.json: 52 simulations, protocol says 60
- **FAIL** RE33_priority_bump_lam0.728_dnat_ab210b__ours_v3_knownS__b100__s5.json: 57 simulations, protocol says 60
- **FAIL** RE33_priority_bump_lam0.728_dnat_ab210b__ours_v3_knownS__b100__s6.json: 55 simulations, protocol says 60
- **FAIL** RE33_priority_bump_lam0.728_dnat_ab210b__ours_v3_knownS__b100__s7.json: 53 simulations, protocol says 60
- **FAIL** RE33_priority_bump_lam0.728_dnat_ab210b__ours_v3_knownS__b100__s8.json: 54 simulations, protocol says 60
- **FAIL** RE33_priority_bump_lam0.728_dnat_ab210b__ours_v3_knownS__b100__s9.json: 55 simulations, protocol says 60
- **FAIL** RE33_priority_bump_lam0.728_dnat_ab210b__sim_design_composite_v3_knownS__b100__s0.json: 54 simulations, protocol says 60
- **FAIL** RE33_priority_bump_lam0.728_dnat_ab210b__sim_design_composite_v3_knownS__b100__s1.json: 45 simulations, protocol says 60
- **FAIL** RE33_priority_bump_lam0.728_dnat_ab210b__sim_design_composite_v3_knownS__b100__s2.json: 51 simulations, protocol says 60
- **FAIL** RE33_priority_bump_lam0.728_dnat_ab210b__sim_design_composite_v3_knownS__b100__s3.json: 52 simulations, protocol says 60
- **FAIL** RE33_priority_bump_lam0.728_dnat_ab210b__sim_design_composite_v3_knownS__b100__s4.json: 41 simulations, protocol says 60
- **FAIL** RE33_priority_bump_lam0.728_dnat_ab210b__sim_design_composite_v3_knownS__b100__s5.json: 52 simulations, protocol says 60
- **FAIL** RE33_priority_bump_lam0.728_dnat_ab210b__sim_design_composite_v3_knownS__b100__s6.json: 50 simulations, protocol says 60
- **FAIL** RE33_priority_bump_lam0.728_dnat_ab210b__sim_design_composite_v3_knownS__b100__s7.json: 48 simulations, protocol says 60
- **FAIL** RE33_priority_bump_lam0.728_dnat_ab210b__sim_design_composite_v3_knownS__b100__s8.json: 55 simulations, protocol says 60
- **FAIL** RE33_priority_bump_lam0.728_dnat_ab210b__sim_design_composite_v3_knownS__b100__s9.json: 55 simulations, protocol says 60
- **FAIL** RE33_target_then_min_bump_lam0.358_dnat_656968__ours_v3_knownS__b100__s0.json: 54 simulations, protocol says 60
- **FAIL** RE33_target_then_min_bump_lam0.358_dnat_656968__ours_v3_knownS__b100__s1.json: 52 simulations, protocol says 60
- **FAIL** RE33_target_then_min_bump_lam0.358_dnat_656968__ours_v3_knownS__b100__s2.json: 57 simulations, protocol says 60
- **FAIL** RE33_target_then_min_bump_lam0.358_dnat_656968__ours_v3_knownS__b100__s3.json: 55 simulations, protocol says 60
- **FAIL** RE33_target_then_min_bump_lam0.358_dnat_656968__ours_v3_knownS__b100__s4.json: 53 simulations, protocol says 60
- **FAIL** RE33_target_then_min_bump_lam0.358_dnat_656968__ours_v3_knownS__b100__s5.json: 52 simulations, protocol says 60
- **FAIL** RE33_target_then_min_bump_lam0.358_dnat_656968__ours_v3_knownS__b100__s6.json: 55 simulations, protocol says 60
- **FAIL** RE33_target_then_min_bump_lam0.358_dnat_656968__ours_v3_knownS__b100__s7.json: 53 simulations, protocol says 60
- **FAIL** RE33_target_then_min_bump_lam0.358_dnat_656968__ours_v3_knownS__b100__s8.json: 56 simulations, protocol says 60
- **FAIL** RE33_target_then_min_bump_lam0.358_dnat_656968__ours_v3_knownS__b100__s9.json: 51 simulations, protocol says 60
- **FAIL** RE33_target_then_min_bump_lam0.358_dnat_656968__sim_design_composite_v3_knownS__b100__s0.json: 46 simulations, protocol says 60
- **FAIL** RE33_target_then_min_bump_lam0.358_dnat_656968__sim_design_composite_v3_knownS__b100__s1.json: 45 simulations, protocol says 60
- **FAIL** RE33_target_then_min_bump_lam0.358_dnat_656968__sim_design_composite_v3_knownS__b100__s2.json: 48 simulations, protocol says 60
- **FAIL** RE33_target_then_min_bump_lam0.358_dnat_656968__sim_design_composite_v3_knownS__b100__s3.json: 50 simulations, protocol says 60
- **FAIL** RE33_target_then_min_bump_lam0.358_dnat_656968__sim_design_composite_v3_knownS__b100__s4.json: 49 simulations, protocol says 60
- **FAIL** RE33_target_then_min_bump_lam0.358_dnat_656968__sim_design_composite_v3_knownS__b100__s5.json: 53 simulations, protocol says 60
- **FAIL** RE33_target_then_min_bump_lam0.358_dnat_656968__sim_design_composite_v3_knownS__b100__s6.json: 52 simulations, protocol says 60
- **FAIL** RE33_target_then_min_bump_lam0.358_dnat_656968__sim_design_composite_v3_knownS__b100__s7.json: 47 simulations, protocol says 60
- **FAIL** RE33_target_then_min_bump_lam0.358_dnat_656968__sim_design_composite_v3_knownS__b100__s8.json: 50 simulations, protocol says 60
- **FAIL** RE33_target_then_min_bump_lam0.358_dnat_656968__sim_design_composite_v3_knownS__b100__s9.json: 51 simulations, protocol says 60
- **FAIL** RE34_priority_bump_lam3.37_dnat_648b7a__ours_v3_knownS__b100__s0.json: 55 simulations, protocol says 62
- **FAIL** RE34_priority_bump_lam3.37_dnat_648b7a__ours_v3_knownS__b100__s1.json: 53 simulations, protocol says 62
- **FAIL** RE34_priority_bump_lam3.37_dnat_648b7a__ours_v3_knownS__b100__s2.json: 50 simulations, protocol says 62
- **FAIL** RE34_priority_bump_lam3.37_dnat_648b7a__ours_v3_knownS__b100__s3.json: 58 simulations, protocol says 62
- **FAIL** RE34_priority_bump_lam3.37_dnat_648b7a__ours_v3_knownS__b100__s4.json: 57 simulations, protocol says 62
- **FAIL** RE34_priority_bump_lam3.37_dnat_648b7a__ours_v3_knownS__b100__s5.json: 56 simulations, protocol says 62
- **FAIL** RE34_priority_bump_lam3.37_dnat_648b7a__ours_v3_knownS__b100__s6.json: 54 simulations, protocol says 62
- **FAIL** RE34_priority_bump_lam3.37_dnat_648b7a__ours_v3_knownS__b100__s7.json: 54 simulations, protocol says 62
- **FAIL** RE34_priority_bump_lam3.37_dnat_648b7a__ours_v3_knownS__b100__s8.json: 54 simulations, protocol says 62
- **FAIL** RE34_priority_bump_lam3.37_dnat_648b7a__ours_v3_knownS__b100__s9.json: 54 simulations, protocol says 62
- **FAIL** RE34_priority_bump_lam3.37_dnat_648b7a__sim_design_composite_v3_knownS__b100__s0.json: 55 simulations, protocol says 62
- **FAIL** RE34_priority_bump_lam3.37_dnat_648b7a__sim_design_composite_v3_knownS__b100__s1.json: 47 simulations, protocol says 62
- **FAIL** RE34_priority_bump_lam3.37_dnat_648b7a__sim_design_composite_v3_knownS__b100__s2.json: 56 simulations, protocol says 62
- **FAIL** RE34_priority_bump_lam3.37_dnat_648b7a__sim_design_composite_v3_knownS__b100__s3.json: 56 simulations, protocol says 62
- **FAIL** RE34_priority_bump_lam3.37_dnat_648b7a__sim_design_composite_v3_knownS__b100__s4.json: 50 simulations, protocol says 62
- **FAIL** RE34_priority_bump_lam3.37_dnat_648b7a__sim_design_composite_v3_knownS__b100__s5.json: 57 simulations, protocol says 62
- **FAIL** RE34_priority_bump_lam3.37_dnat_648b7a__sim_design_composite_v3_knownS__b100__s6.json: 59 simulations, protocol says 62
- **FAIL** RE34_priority_bump_lam3.37_dnat_648b7a__sim_design_composite_v3_knownS__b100__s7.json: 54 simulations, protocol says 62
- **FAIL** RE34_priority_bump_lam3.37_dnat_648b7a__sim_design_composite_v3_knownS__b100__s8.json: 49 simulations, protocol says 62
- **FAIL** RE34_priority_bump_lam3.37_dnat_648b7a__sim_design_composite_v3_knownS__b100__s9.json: 48 simulations, protocol says 62
- **FAIL** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__ours_v3_knownS__b100__s0.json: 55 simulations, protocol says 62
- **FAIL** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__ours_v3_knownS__b100__s1.json: 53 simulations, protocol says 62
- **FAIL** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__ours_v3_knownS__b100__s2.json: 60 simulations, protocol says 62
- **FAIL** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__ours_v3_knownS__b100__s3.json: 52 simulations, protocol says 62
- **FAIL** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__ours_v3_knownS__b100__s4.json: 52 simulations, protocol says 62
- **FAIL** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__ours_v3_knownS__b100__s5.json: 55 simulations, protocol says 62
- **FAIL** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__ours_v3_knownS__b100__s6.json: 59 simulations, protocol says 62
- **FAIL** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__ours_v3_knownS__b100__s7.json: 51 simulations, protocol says 62
- **FAIL** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__ours_v3_knownS__b100__s8.json: 56 simulations, protocol says 62
- **FAIL** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__ours_v3_knownS__b100__s9.json: 56 simulations, protocol says 62
- **FAIL** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__sim_design_composite_v3_knownS__b100__s0.json: 51 simulations, protocol says 62
- **FAIL** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__sim_design_composite_v3_knownS__b100__s1.json: 56 simulations, protocol says 62
- **FAIL** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__sim_design_composite_v3_knownS__b100__s2.json: 58 simulations, protocol says 62
- **FAIL** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__sim_design_composite_v3_knownS__b100__s3.json: 55 simulations, protocol says 62
- **FAIL** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__sim_design_composite_v3_knownS__b100__s4.json: 56 simulations, protocol says 62
- **FAIL** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__sim_design_composite_v3_knownS__b100__s5.json: 55 simulations, protocol says 62
- **FAIL** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__sim_design_composite_v3_knownS__b100__s6.json: 58 simulations, protocol says 62
- **FAIL** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__sim_design_composite_v3_knownS__b100__s7.json: 52 simulations, protocol says 62
- **FAIL** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__sim_design_composite_v3_knownS__b100__s8.json: 53 simulations, protocol says 62
- **FAIL** RE34_target_then_min_bump_lam0.419_dnat_ed2ba8__sim_design_composite_v3_knownS__b100__s9.json: 53 simulations, protocol says 62
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s0.json: 58 simulations, protocol says 66
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s1.json: 58 simulations, protocol says 66
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s2.json: 56 simulations, protocol says 66
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s3.json: 55 simulations, protocol says 66
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s4.json: 58 simulations, protocol says 66
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s5.json: 57 simulations, protocol says 66
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s6.json: 57 simulations, protocol says 66
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s7.json: 57 simulations, protocol says 66
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s8.json: 60 simulations, protocol says 66
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__ours_v3_knownS__b100__s9.json: 58 simulations, protocol says 66
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s0.json: 61 simulations, protocol says 66
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s1.json: 56 simulations, protocol says 66
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s2.json: 55 simulations, protocol says 66
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s3.json: 51 simulations, protocol says 66
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s4.json: 54 simulations, protocol says 66
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s5.json: 58 simulations, protocol says 66
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s6.json: 60 simulations, protocol says 66
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s7.json: 63 simulations, protocol says 66
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s8.json: 65 simulations, protocol says 66
- **FAIL** RE35_priority_bump_lam0.964_dnat_40bff6__sim_design_composite_v3_knownS__b100__s9.json: 49 simulations, protocol says 66
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s0.json: 61 simulations, protocol says 66
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s1.json: 60 simulations, protocol says 66
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s2.json: 56 simulations, protocol says 66
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s3.json: 58 simulations, protocol says 66
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s4.json: 55 simulations, protocol says 66
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s5.json: 54 simulations, protocol says 66
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s6.json: 50 simulations, protocol says 66
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s7.json: 60 simulations, protocol says 66
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s8.json: 61 simulations, protocol says 66
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__ours_v3_knownS__b100__s9.json: 54 simulations, protocol says 66
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s0.json: 55 simulations, protocol says 66
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s1.json: 61 simulations, protocol says 66
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s2.json: 44 simulations, protocol says 66
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s3.json: 62 simulations, protocol says 66
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s4.json: 63 simulations, protocol says 66
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s5.json: 60 simulations, protocol says 66
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s6.json: 55 simulations, protocol says 66
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s7.json: 50 simulations, protocol says 66
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s8.json: 58 simulations, protocol says 66
- **FAIL** RE35_target_then_min_bump_lam0.32_dnat_5ce4ee__sim_design_composite_v3_knownS__b100__s9.json: 55 simulations, protocol says 66
- **FAIL** RE37_priority_bump_lam2.69_dnat_7806fc__ours_v3_knownS__b100__s0.json: 56 simulations, protocol says 60
- **FAIL** RE37_priority_bump_lam2.69_dnat_7806fc__ours_v3_knownS__b100__s1.json: 49 simulations, protocol says 60
- **FAIL** RE37_priority_bump_lam2.69_dnat_7806fc__ours_v3_knownS__b100__s2.json: 51 simulations, protocol says 60
- **FAIL** RE37_priority_bump_lam2.69_dnat_7806fc__ours_v3_knownS__b100__s3.json: 53 simulations, protocol says 60
- **FAIL** RE37_priority_bump_lam2.69_dnat_7806fc__ours_v3_knownS__b100__s4.json: 47 simulations, protocol says 60
- **FAIL** RE37_priority_bump_lam2.69_dnat_7806fc__ours_v3_knownS__b100__s5.json: 55 simulations, protocol says 60
- **FAIL** RE37_priority_bump_lam2.69_dnat_7806fc__ours_v3_knownS__b100__s6.json: 53 simulations, protocol says 60
- **FAIL** RE37_priority_bump_lam2.69_dnat_7806fc__ours_v3_knownS__b100__s7.json: 59 simulations, protocol says 60
- **FAIL** RE37_priority_bump_lam2.69_dnat_7806fc__ours_v3_knownS__b100__s8.json: 52 simulations, protocol says 60
- **FAIL** RE37_priority_bump_lam2.69_dnat_7806fc__ours_v3_knownS__b100__s9.json: 49 simulations, protocol says 60
- **FAIL** RE37_priority_bump_lam2.69_dnat_7806fc__sim_design_composite_v3_knownS__b100__s0.json: 48 simulations, protocol says 60
- **FAIL** RE37_priority_bump_lam2.69_dnat_7806fc__sim_design_composite_v3_knownS__b100__s1.json: 41 simulations, protocol says 60
- **FAIL** RE37_priority_bump_lam2.69_dnat_7806fc__sim_design_composite_v3_knownS__b100__s2.json: 44 simulations, protocol says 60
- **FAIL** RE37_priority_bump_lam2.69_dnat_7806fc__sim_design_composite_v3_knownS__b100__s3.json: 48 simulations, protocol says 60
- **FAIL** RE37_priority_bump_lam2.69_dnat_7806fc__sim_design_composite_v3_knownS__b100__s4.json: 40 simulations, protocol says 60
- **FAIL** RE37_priority_bump_lam2.69_dnat_7806fc__sim_design_composite_v3_knownS__b100__s5.json: 38 simulations, protocol says 60
- **FAIL** RE37_priority_bump_lam2.69_dnat_7806fc__sim_design_composite_v3_knownS__b100__s6.json: 51 simulations, protocol says 60
- **FAIL** RE37_priority_bump_lam2.69_dnat_7806fc__sim_design_composite_v3_knownS__b100__s7.json: 53 simulations, protocol says 60
- **FAIL** RE37_priority_bump_lam2.69_dnat_7806fc__sim_design_composite_v3_knownS__b100__s8.json: 50 simulations, protocol says 60
- **FAIL** RE37_priority_bump_lam2.69_dnat_7806fc__sim_design_composite_v3_knownS__b100__s9.json: 35 simulations, protocol says 60
- **FAIL** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__ours_v3_knownS__b100__s0.json: 56 simulations, protocol says 60
- **FAIL** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__ours_v3_knownS__b100__s1.json: 52 simulations, protocol says 60
- **FAIL** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__ours_v3_knownS__b100__s2.json: 53 simulations, protocol says 60
- **FAIL** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__ours_v3_knownS__b100__s3.json: 53 simulations, protocol says 60
- **FAIL** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__ours_v3_knownS__b100__s4.json: 54 simulations, protocol says 60
- **FAIL** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__ours_v3_knownS__b100__s5.json: 55 simulations, protocol says 60
- **FAIL** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__ours_v3_knownS__b100__s6.json: 46 simulations, protocol says 60
- **FAIL** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__ours_v3_knownS__b100__s7.json: 39 simulations, protocol says 60
- **FAIL** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__ours_v3_knownS__b100__s8.json: 55 simulations, protocol says 60
- **FAIL** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__ours_v3_knownS__b100__s9.json: 51 simulations, protocol says 60
- **FAIL** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__sim_design_composite_v3_knownS__b100__s0.json: 50 simulations, protocol says 60
- **FAIL** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__sim_design_composite_v3_knownS__b100__s1.json: 47 simulations, protocol says 60
- **FAIL** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__sim_design_composite_v3_knownS__b100__s2.json: 54 simulations, protocol says 60
- **FAIL** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__sim_design_composite_v3_knownS__b100__s3.json: 50 simulations, protocol says 60
- **FAIL** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__sim_design_composite_v3_knownS__b100__s4.json: 50 simulations, protocol says 60
- **FAIL** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__sim_design_composite_v3_knownS__b100__s5.json: 48 simulations, protocol says 60
- **FAIL** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__sim_design_composite_v3_knownS__b100__s6.json: 51 simulations, protocol says 60
- **FAIL** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__sim_design_composite_v3_knownS__b100__s7.json: 44 simulations, protocol says 60
- **FAIL** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__sim_design_composite_v3_knownS__b100__s8.json: 46 simulations, protocol says 60
- **FAIL** RE37_target_then_min_bump_lam2.04_dnat_4e3bba__sim_design_composite_v3_knownS__b100__s9.json: 42 simulations, protocol says 60
- **FAIL** RE41_priority_bump_lam1.5_dnat_72ae58__ours_v3_knownS__b100__s0.json: 62 simulations, protocol says 66
- **FAIL** RE41_priority_bump_lam1.5_dnat_72ae58__ours_v3_knownS__b100__s1.json: 54 simulations, protocol says 66
- **FAIL** RE41_priority_bump_lam1.5_dnat_72ae58__ours_v3_knownS__b100__s2.json: 62 simulations, protocol says 66
- **FAIL** RE41_priority_bump_lam1.5_dnat_72ae58__ours_v3_knownS__b100__s3.json: 64 simulations, protocol says 66
- **FAIL** RE41_priority_bump_lam1.5_dnat_72ae58__ours_v3_knownS__b100__s4.json: 64 simulations, protocol says 66
- **FAIL** RE41_priority_bump_lam1.5_dnat_72ae58__ours_v3_knownS__b100__s5.json: 56 simulations, protocol says 66
- **FAIL** RE41_priority_bump_lam1.5_dnat_72ae58__ours_v3_knownS__b100__s6.json: 60 simulations, protocol says 66
- **FAIL** RE41_priority_bump_lam1.5_dnat_72ae58__ours_v3_knownS__b100__s7.json: 57 simulations, protocol says 66
- **FAIL** RE41_priority_bump_lam1.5_dnat_72ae58__ours_v3_knownS__b100__s8.json: 58 simulations, protocol says 66
- **FAIL** RE41_priority_bump_lam1.5_dnat_72ae58__ours_v3_knownS__b100__s9.json: 59 simulations, protocol says 66
- **FAIL** RE41_priority_bump_lam1.5_dnat_72ae58__sim_design_composite_v3_knownS__b100__s0.json: 54 simulations, protocol says 66
- **FAIL** RE41_priority_bump_lam1.5_dnat_72ae58__sim_design_composite_v3_knownS__b100__s1.json: 57 simulations, protocol says 66
- **FAIL** RE41_priority_bump_lam1.5_dnat_72ae58__sim_design_composite_v3_knownS__b100__s2.json: 53 simulations, protocol says 66
- **FAIL** RE41_priority_bump_lam1.5_dnat_72ae58__sim_design_composite_v3_knownS__b100__s3.json: 61 simulations, protocol says 66
- **FAIL** RE41_priority_bump_lam1.5_dnat_72ae58__sim_design_composite_v3_knownS__b100__s4.json: 57 simulations, protocol says 66
- **FAIL** RE41_priority_bump_lam1.5_dnat_72ae58__sim_design_composite_v3_knownS__b100__s5.json: 61 simulations, protocol says 66
- **FAIL** RE41_priority_bump_lam1.5_dnat_72ae58__sim_design_composite_v3_knownS__b100__s6.json: 56 simulations, protocol says 66
- **FAIL** RE41_priority_bump_lam1.5_dnat_72ae58__sim_design_composite_v3_knownS__b100__s7.json: 62 simulations, protocol says 66
- **FAIL** RE41_priority_bump_lam1.5_dnat_72ae58__sim_design_composite_v3_knownS__b100__s8.json: 59 simulations, protocol says 66
- **FAIL** RE41_priority_bump_lam1.5_dnat_72ae58__sim_design_composite_v3_knownS__b100__s9.json: 54 simulations, protocol says 66
- **FAIL** RE41_target_then_min_bump_lam0.956_dnat_c5a644__ours_v3_knownS__b100__s0.json: 60 simulations, protocol says 66
- **FAIL** RE41_target_then_min_bump_lam0.956_dnat_c5a644__ours_v3_knownS__b100__s1.json: 56 simulations, protocol says 66
- **FAIL** RE41_target_then_min_bump_lam0.956_dnat_c5a644__ours_v3_knownS__b100__s2.json: 58 simulations, protocol says 66
- **FAIL** RE41_target_then_min_bump_lam0.956_dnat_c5a644__ours_v3_knownS__b100__s3.json: 57 simulations, protocol says 66
- **FAIL** RE41_target_then_min_bump_lam0.956_dnat_c5a644__ours_v3_knownS__b100__s4.json: 54 simulations, protocol says 66
- **FAIL** RE41_target_then_min_bump_lam0.956_dnat_c5a644__ours_v3_knownS__b100__s5.json: 57 simulations, protocol says 66
- **FAIL** RE41_target_then_min_bump_lam0.956_dnat_c5a644__ours_v3_knownS__b100__s6.json: 60 simulations, protocol says 66
- **FAIL** RE41_target_then_min_bump_lam0.956_dnat_c5a644__ours_v3_knownS__b100__s7.json: 53 simulations, protocol says 66
- **FAIL** RE41_target_then_min_bump_lam0.956_dnat_c5a644__ours_v3_knownS__b100__s8.json: 60 simulations, protocol says 66
- **FAIL** RE41_target_then_min_bump_lam0.956_dnat_c5a644__ours_v3_knownS__b100__s9.json: 52 simulations, protocol says 66
- **FAIL** RE41_target_then_min_bump_lam0.956_dnat_c5a644__sim_design_composite_v3_knownS__b100__s0.json: 59 simulations, protocol says 66
- **FAIL** RE41_target_then_min_bump_lam0.956_dnat_c5a644__sim_design_composite_v3_knownS__b100__s1.json: 59 simulations, protocol says 66
- **FAIL** RE41_target_then_min_bump_lam0.956_dnat_c5a644__sim_design_composite_v3_knownS__b100__s2.json: 57 simulations, protocol says 66
- **FAIL** RE41_target_then_min_bump_lam0.956_dnat_c5a644__sim_design_composite_v3_knownS__b100__s3.json: 59 simulations, protocol says 66
- **FAIL** RE41_target_then_min_bump_lam0.956_dnat_c5a644__sim_design_composite_v3_knownS__b100__s4.json: 56 simulations, protocol says 66
- **FAIL** RE41_target_then_min_bump_lam0.956_dnat_c5a644__sim_design_composite_v3_knownS__b100__s5.json: 56 simulations, protocol says 66
- **FAIL** RE41_target_then_min_bump_lam0.956_dnat_c5a644__sim_design_composite_v3_knownS__b100__s6.json: 56 simulations, protocol says 66
- **FAIL** RE41_target_then_min_bump_lam0.956_dnat_c5a644__sim_design_composite_v3_knownS__b100__s7.json: 56 simulations, protocol says 66
- **FAIL** RE41_target_then_min_bump_lam0.956_dnat_c5a644__sim_design_composite_v3_knownS__b100__s8.json: 56 simulations, protocol says 66
- **FAIL** RE41_target_then_min_bump_lam0.956_dnat_c5a644__sim_design_composite_v3_knownS__b100__s9.json: 55 simulations, protocol says 66
- **FAIL** RE42_priority_bump_lam2.95_dnat_7dc533__ours_v3_knownS__b100__s0.json: 59 simulations, protocol says 64
- **FAIL** RE42_priority_bump_lam2.95_dnat_7dc533__ours_v3_knownS__b100__s1.json: 54 simulations, protocol says 64
- **FAIL** RE42_priority_bump_lam2.95_dnat_7dc533__ours_v3_knownS__b100__s2.json: 56 simulations, protocol says 64
- **FAIL** RE42_priority_bump_lam2.95_dnat_7dc533__ours_v3_knownS__b100__s3.json: 52 simulations, protocol says 64
- **FAIL** RE42_priority_bump_lam2.95_dnat_7dc533__ours_v3_knownS__b100__s4.json: 49 simulations, protocol says 64
- **FAIL** RE42_priority_bump_lam2.95_dnat_7dc533__ours_v3_knownS__b100__s5.json: 52 simulations, protocol says 64
- **FAIL** RE42_priority_bump_lam2.95_dnat_7dc533__ours_v3_knownS__b100__s6.json: 61 simulations, protocol says 64
- **FAIL** RE42_priority_bump_lam2.95_dnat_7dc533__ours_v3_knownS__b100__s7.json: 60 simulations, protocol says 64
- **FAIL** RE42_priority_bump_lam2.95_dnat_7dc533__ours_v3_knownS__b100__s8.json: 46 simulations, protocol says 64
- **FAIL** RE42_priority_bump_lam2.95_dnat_7dc533__ours_v3_knownS__b100__s9.json: 56 simulations, protocol says 64
- **FAIL** RE42_priority_bump_lam2.95_dnat_7dc533__sim_design_composite_v3_knownS__b100__s0.json: 49 simulations, protocol says 64
- **FAIL** RE42_priority_bump_lam2.95_dnat_7dc533__sim_design_composite_v3_knownS__b100__s1.json: 58 simulations, protocol says 64
- **FAIL** RE42_priority_bump_lam2.95_dnat_7dc533__sim_design_composite_v3_knownS__b100__s2.json: 53 simulations, protocol says 64
- **FAIL** RE42_priority_bump_lam2.95_dnat_7dc533__sim_design_composite_v3_knownS__b100__s3.json: 56 simulations, protocol says 64
- **FAIL** RE42_priority_bump_lam2.95_dnat_7dc533__sim_design_composite_v3_knownS__b100__s4.json: 52 simulations, protocol says 64
- **FAIL** RE42_priority_bump_lam2.95_dnat_7dc533__sim_design_composite_v3_knownS__b100__s5.json: 60 simulations, protocol says 64
- **FAIL** RE42_priority_bump_lam2.95_dnat_7dc533__sim_design_composite_v3_knownS__b100__s6.json: 54 simulations, protocol says 64
- **FAIL** RE42_priority_bump_lam2.95_dnat_7dc533__sim_design_composite_v3_knownS__b100__s7.json: 58 simulations, protocol says 64
- **FAIL** RE42_priority_bump_lam2.95_dnat_7dc533__sim_design_composite_v3_knownS__b100__s8.json: 56 simulations, protocol says 64
- **FAIL** RE42_priority_bump_lam2.95_dnat_7dc533__sim_design_composite_v3_knownS__b100__s9.json: 58 simulations, protocol says 64
- **FAIL** RE61_priority_bump_lam2.38_dnat_2e97c5__ours_v3_knownS__b100__s0.json: 57 simulations, protocol says 58
- **FAIL** RE61_priority_bump_lam2.38_dnat_2e97c5__ours_v3_knownS__b100__s1.json: 53 simulations, protocol says 58
- **FAIL** RE61_priority_bump_lam2.38_dnat_2e97c5__ours_v3_knownS__b100__s2.json: 51 simulations, protocol says 58
- **FAIL** RE61_priority_bump_lam2.38_dnat_2e97c5__ours_v3_knownS__b100__s3.json: 56 simulations, protocol says 58
- **FAIL** RE61_priority_bump_lam2.38_dnat_2e97c5__ours_v3_knownS__b100__s4.json: 51 simulations, protocol says 58
- **FAIL** RE61_priority_bump_lam2.38_dnat_2e97c5__ours_v3_knownS__b100__s5.json: 53 simulations, protocol says 58
- **FAIL** RE61_priority_bump_lam2.38_dnat_2e97c5__ours_v3_knownS__b100__s6.json: 52 simulations, protocol says 58
- **FAIL** RE61_priority_bump_lam2.38_dnat_2e97c5__ours_v3_knownS__b100__s7.json: 56 simulations, protocol says 58
- **FAIL** RE61_priority_bump_lam2.38_dnat_2e97c5__ours_v3_knownS__b100__s8.json: 57 simulations, protocol says 58
- **FAIL** RE61_priority_bump_lam2.38_dnat_2e97c5__ours_v3_knownS__b100__s9.json: 51 simulations, protocol says 58
- **FAIL** RE61_priority_bump_lam2.38_dnat_2e97c5__sim_design_composite_v3_knownS__b100__s0.json: 49 simulations, protocol says 58
- **FAIL** RE61_priority_bump_lam2.38_dnat_2e97c5__sim_design_composite_v3_knownS__b100__s1.json: 46 simulations, protocol says 58
- **FAIL** RE61_priority_bump_lam2.38_dnat_2e97c5__sim_design_composite_v3_knownS__b100__s2.json: 44 simulations, protocol says 58
- **FAIL** RE61_priority_bump_lam2.38_dnat_2e97c5__sim_design_composite_v3_knownS__b100__s3.json: 57 simulations, protocol says 58
- **FAIL** RE61_priority_bump_lam2.38_dnat_2e97c5__sim_design_composite_v3_knownS__b100__s4.json: 45 simulations, protocol says 58
- **FAIL** RE61_priority_bump_lam2.38_dnat_2e97c5__sim_design_composite_v3_knownS__b100__s5.json: 53 simulations, protocol says 58
- **FAIL** RE61_priority_bump_lam2.38_dnat_2e97c5__sim_design_composite_v3_knownS__b100__s6.json: 51 simulations, protocol says 58
- **FAIL** RE61_priority_bump_lam2.38_dnat_2e97c5__sim_design_composite_v3_knownS__b100__s7.json: 56 simulations, protocol says 58
- **FAIL** RE61_priority_bump_lam2.38_dnat_2e97c5__sim_design_composite_v3_knownS__b100__s8.json: 43 simulations, protocol says 58
- **FAIL** RE61_priority_bump_lam2.38_dnat_2e97c5__sim_design_composite_v3_knownS__b100__s9.json: 49 simulations, protocol says 58
- **FAIL** RE61_target_then_min_bump_lam1.15_dnat_73f5ac__ours_v3_knownS__b100__s0.json: 54 simulations, protocol says 58
- **FAIL** RE61_target_then_min_bump_lam1.15_dnat_73f5ac__ours_v3_knownS__b100__s3.json: 54 simulations, protocol says 58
- **FAIL** RE61_target_then_min_bump_lam1.15_dnat_73f5ac__ours_v3_knownS__b100__s4.json: 56 simulations, protocol says 58
- **FAIL** RE61_target_then_min_bump_lam1.15_dnat_73f5ac__ours_v3_knownS__b100__s6.json: 52 simulations, protocol says 58
- **FAIL** RE61_target_then_min_bump_lam1.15_dnat_73f5ac__ours_v3_knownS__b100__s7.json: 57 simulations, protocol says 58
- **FAIL** RE61_target_then_min_bump_lam1.15_dnat_73f5ac__ours_v3_knownS__b100__s8.json: 57 simulations, protocol says 58
- **FAIL** RE61_target_then_min_bump_lam1.15_dnat_73f5ac__ours_v3_knownS__b100__s9.json: 55 simulations, protocol says 58
- **FAIL** RE61_target_then_min_bump_lam1.15_dnat_73f5ac__sim_design_composite_v3_knownS__b100__s0.json: 39 simulations, protocol says 58
- **FAIL** RE61_target_then_min_bump_lam1.15_dnat_73f5ac__sim_design_composite_v3_knownS__b100__s1.json: 49 simulations, protocol says 58
- **FAIL** RE61_target_then_min_bump_lam1.15_dnat_73f5ac__sim_design_composite_v3_knownS__b100__s2.json: 40 simulations, protocol says 58
- **FAIL** RE61_target_then_min_bump_lam1.15_dnat_73f5ac__sim_design_composite_v3_knownS__b100__s3.json: 38 simulations, protocol says 58
- **FAIL** RE61_target_then_min_bump_lam1.15_dnat_73f5ac__sim_design_composite_v3_knownS__b100__s4.json: 51 simulations, protocol says 58
- **FAIL** RE61_target_then_min_bump_lam1.15_dnat_73f5ac__sim_design_composite_v3_knownS__b100__s5.json: 47 simulations, protocol says 58
- **FAIL** RE61_target_then_min_bump_lam1.15_dnat_73f5ac__sim_design_composite_v3_knownS__b100__s6.json: 51 simulations, protocol says 58
- **FAIL** RE61_target_then_min_bump_lam1.15_dnat_73f5ac__sim_design_composite_v3_knownS__b100__s7.json: 40 simulations, protocol says 58
- **FAIL** RE61_target_then_min_bump_lam1.15_dnat_73f5ac__sim_design_composite_v3_knownS__b100__s8.json: 53 simulations, protocol says 58
- **FAIL** RE61_target_then_min_bump_lam1.15_dnat_73f5ac__sim_design_composite_v3_knownS__b100__s9.json: 52 simulations, protocol says 58
- **FAIL** per-run information access, counts and budgets: 277 violation(s) in 420 runs {'sims': 277}
- **CANNOT** CANNOT AUDIT: unknown method.act3=['"staged"'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **CANNOT** CANNOT AUDIT: unknown method.chal_raw=['256'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **CANNOT** CANNOT AUDIT: unknown method.cont=['true'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **CANNOT** CANNOT AUDIT: unknown method.ka_known_S=['true'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **CANNOT** CANNOT AUDIT: unknown method.ka_saas=['false'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **CANNOT** CANNOT AUDIT: unknown method.max_frac_O=['0.5'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **CANNOT** CANNOT AUDIT: unknown method.n_O_fixed=['null'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **CANNOT** CANNOT AUDIT: unknown method.n_chal=['16'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **CANNOT** CANNOT AUDIT: unknown method.opt_maxiter=['100'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **CANNOT** CANNOT AUDIT: unknown method.opt_restarts=['8'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **CANNOT** CANNOT AUDIT: unknown method.sim3=['"paced"'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **CANNOT** CANNOT AUDIT: unknown method.tau_O=['1.0'] — a method option the harness does not know; it may change what a method is allowed to see or how budgets are counted
- **WARN** RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'ours_v3_knownS': '53.5', 'sim_design_composite_v3_knownS': '50.2'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'ours_v3_knownS': '53.9', 'sim_design_composite_v3_knownS': '50.3'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'ours_v3_knownS': '57.4', 'sim_design_composite_v3_knownS': '57.2'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'ours_v3_knownS': '59.6', 'sim_design_composite_v3_knownS': '57.4'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'ours_v3_knownS': '53.7', 'sim_design_composite_v3_knownS': '49.3'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'ours_v3_knownS': '52.4', 'sim_design_composite_v3_knownS': '44.8'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'ours_v3_knownS': '54.5', 'sim_design_composite_v3_knownS': '55.4'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'ours_v3_knownS': '54.5', 'sim_design_composite_v3_knownS': '53.1'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'ours_v3_knownS': '56.9', 'sim_design_composite_v3_knownS': '56.3'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'ours_v3_knownS': '53.8', 'sim_design_composite_v3_knownS': '49.1'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'ours_v3_knownS': '54.9', 'sim_design_composite_v3_knownS': '54.7'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'ours_v3_knownS': '56.7', 'sim_design_composite_v3_knownS': '56.9'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'ours_v3_knownS': '55.9', 'sim_design_composite_v3_knownS': '46.0'}); a regret comparison at equal human budget is not at equal simulation budget
- **WARN** RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100: simulation counts differ across simulator-based methods (mean N_S: {'ours_v3_knownS': '51.4', 'sim_design_composite_v3_knownS': '48.2'}); a regret comparison at equal human budget is not at equal simulation budget
- **NA** λ-invariance of methods without design comparisons: no such method was run independently at two values of λ in this directory
- **PASS** initial designs identical across methods (and λ) for the same problem/dimension/seed: 140/140 (problem, seed) cells consistent

**Query counts per task and method (mean [min–max] over seeds)**

| task | method | runs | N_S | N_O | N_D |
| --- | --- | --- | --- | --- | --- |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | ours_v3_knownS | 10 | 53.5 [42–59] | 7.4 [6–11] | 92.6 [89–94] |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 50.2 [46–54] | 0.0 [0–0] | 100.0 [100–100] |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | ours_v3_knownS | 10 | 53.9 [51–57] | 11.5 [9–14] | 88.5 [86–91] |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 50.3 [41–55] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | ours_v3_knownS | 10 | 57.4 [55–60] | 10.6 [9–14] | 89.4 [86–91] |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 57.2 [49–65] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | ours_v3_knownS | 10 | 59.6 [54–64] | 17.0 [14–25] | 83.0 [75–86] |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 57.4 [53–62] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | ours_v3_knownS | 10 | 53.7 [51–57] | 22.3 [18–28] | 77.7 [72–82] |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 49.3 [43–57] | 0.0 [0–0] | 100.0 [100–100] |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | ours_v3_knownS | 10 | 52.4 [47–59] | 12.1 [9–16] | 87.9 [84–91] |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 44.8 [35–53] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | ours_v3_knownS | 10 | 54.5 [46–61] | 15.9 [10–20] | 84.1 [80–90] |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 55.4 [49–60] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | ours_v3_knownS | 10 | 54.5 [50–58] | 12.9 [11–18] | 87.1 [82–89] |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 53.1 [47–59] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | ours_v3_knownS | 10 | 56.9 [50–61] | 12.2 [10–18] | 87.8 [82–90] |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 56.3 [44–63] | 0.0 [0–0] | 100.0 [100–100] |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | ours_v3_knownS | 10 | 53.8 [51–57] | 13.5 [10–17] | 86.5 [83–90] |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 49.1 [45–53] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | ours_v3_knownS | 10 | 54.9 [51–60] | 13.9 [10–18] | 86.1 [82–90] |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 54.7 [51–58] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | ours_v3_knownS | 10 | 56.7 [52–60] | 18.8 [15–23] | 81.2 [77–85] |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 56.9 [55–59] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | ours_v3_knownS | 10 | 55.9 [52–58] | 27.0 [22–36] | 73.0 [64–78] |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 46.0 [38–53] | 0.0 [0–0] | 100.0 [100–100] |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | ours_v3_knownS | 10 | 51.4 [39–56] | 12.0 [9–15] | 88.0 [85–91] |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0.0 [0–0] | 0.0 [0–0] | 100.0 [100–100] |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 48.2 [42–54] | 0.0 [0–0] | 100.0 [100–100] |

## D. Completeness, balance, mixtures — PASS

- **NA** no task list given (--tasks): cells or whole methods/problems that never produced a log cannot be detected, only imbalance among what is present
- PASS × 18 (e.g. 420/420 logs have the full checkpoint sequence)

**Seeds present per task and method**

| task | method | n | seeds | missing vs union |
| --- | --- | --- | --- | --- |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – |

## E. Model health — WARN

- **WARN** RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100: sim_design_composite_v3_knownS has not learned the unmeasured part: corr(â, a) = 0.22 at the final checkpoint
- **WARN** RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 2 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v3_knownS: slope_gh = 0.47; sim_design_composite_v3_knownS: slope_gh = 0.49
- **WARN** RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 1 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - sim_design_composite_v3_knownS: slope_gh = 0.44
- **WARN** RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 2 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v3_knownS: slope_U = 0.36, slope_gh = 0.32, slope_a = 0.43; sim_design_composite_v3_knownS: slope_U = 0.45, slope_gh = 0.14
- **WARN** RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 2 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v3_knownS: slope_U = 0.47, slope_gh = 0.45; sim_design_composite_v3_knownS: slope_gh = 0.49
- **WARN** RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 2 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v3_knownS: slope_U = 0.39, slope_a = 0.36; sim_design_composite_v3_knownS: slope_gh = 0.17
- **WARN** RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 3 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v3_knownS: slope_U = 0.29, slope_gh = 0.38, slope_a = 0.27; pbo_v3_knownS: slope_U = 0.40; sim_design_composite_v3_knownS: slope_U = 0.49, slope_gh = 0.25
- **WARN** RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 2 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v3_knownS: slope_gh = 0.47; sim_design_composite_v3_knownS: slope_U = 0.43, slope_gh = 0.22, slope_a = 0.47
- **WARN** RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 3 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v3_knownS: slope_U = 0.19, slope_gh = 0.15, slope_a = 0.43; pbo_v3_knownS: slope_U = 0.15; sim_design_composite_v3_knownS: slope_U = 0.17, slope_gh = 0.14, slope_a = 0.33
- **WARN** RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 3 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v3_knownS: slope_U = 0.36, slope_gh = 0.29; pbo_v3_knownS: slope_U = 0.39; sim_design_composite_v3_knownS: slope_U = 0.48, slope_gh = 0.19, slope_a = 0.39
- **WARN** RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 3 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v3_knownS: slope_U = 0.21, slope_gh = 0.16, slope_a = 0.42; pbo_v3_knownS: slope_U = 0.21; sim_design_composite_v3_knownS: slope_U = 0.19, slope_gh = 0.16, slope_a = 0.29
- **WARN** RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 3 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v3_knownS: slope_U = 0.37, slope_gh = 0.22; pbo_v3_knownS: slope_U = 0.32; sim_design_composite_v3_knownS: slope_U = 0.39, slope_gh = 0.22
- **WARN** RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 2 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v3_knownS: slope_U = 0.37, slope_gh = 0.32, slope_a = 0.33; sim_design_composite_v3_knownS: slope_U = 0.42, slope_gh = 0.13, slope_a = 0.45
- **WARN** RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100: amplitude shrinkage at the final checkpoint for 2 method(s) — the fitted utility has less than half the true amplitude on the latent scale (slope 1 = correct); consistent with an output scale that cannot grow to the latent variance of the task
  - ours_v3_knownS: slope_U = 0.45, slope_gh = 0.37, slope_a = 0.41; sim_design_composite_v3_knownS: slope_U = 0.43, slope_gh = 0.22, slope_a = 0.44
- **NA** hyperparameter bounds/priors are not logged: pile-up at the directory-wide extreme is used as a proxy for 'at bound'
- **NA** identical-queries-across-λ: only one λ per method in this directory
- **NA** fields absent from the logs that would make model-health checks direct: `hyperparameters` (kernel hyperparameters after every fit, with their bounds/priors); `fit_log` (per-fit convergence flag, iterations, gradient norm); `env` (OMP/MKL thread env, hostname, device)
- **INFO** identical-trajectory test across methods done for every method pair with common seeds
- **PASS** non-finite values: 0 log(s) affected

**Fit status (as logged)**

| method | runs | non-converged fits / run | per human comparison | fit exceptions | other events |
| --- | --- | --- | --- | --- | --- |
| ours_v3_knownS | 140 | 0.0 | 0.00 | 0 | – |
| pbo_v3_knownS | 140 | 0.1 | 0.00 | 0 | – |
| sim_design_composite_v3_knownS | 140 | 0.1 | 0.00 | 0 | – |

**Logged hyperparameters (checkpoint diagnostics); pile-up = share within 1 % of the directory-wide min / max**

| hyperparameter | method | n values | min | median | max | at min | at max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ls_a | ours_v3_knownS | 4200 | 0.060 | 0.439 | 10.174 | 0 % | 0 % |
| ls_a | pbo_v3_knownS | 4200 | 0.076 | 0.573 | 3.091 | 0 % | 0 % |
| ls_a | sim_design_composite_v3_knownS | 4200 | 0.062 | 0.520 | 2.952 | 0 % | 0 % |
| rho | ours_v3_knownS | 1400 | 0.288 | 1.428 | 26.456 | 0 % | 0 % |
| rho | pbo_v3_knownS | 1400 | 0.233 | 2.112 | 44.718 | 0 % | 0 % |
| rho | sim_design_composite_v3_knownS | 1400 | 0.289 | 1.796 | 30.147 | 0 % | 0 % |
| s2 | ours_v3_knownS | 1400 | 2.823 | 17.528 | 472.517 | 0 % | 0 % |
| s2 | pbo_v3_knownS | 1400 | 2.296 | 12.547 | 1000.000 | 0 % | 0 % |
| s2 | sim_design_composite_v3_knownS | 1400 | 2.258 | 15.484 | 568.700 | 0 % | 0 % |

**Logged model diagnostics at the final checkpoint (mean over seeds; computed by pmpbo, not re-derived)**

| task | method | slope Û | slope ĝĥ | slope â | corr â | corr Û | corr ĝĥ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | ours_v3_knownS | 0.61 | 0.47 | 0.62 | 0.79 | 0.84 | 0.94 |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | pbo_v3_knownS | 0.69 | – | – | – | 0.89 | – |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | sim_design_composite_v3_knownS | 0.59 | 0.49 | 0.65 | 0.78 | 0.81 | 0.88 |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | ours_v3_knownS | 1.32 | 0.75 | 0.82 | 0.61 | 0.83 | 0.97 |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | pbo_v3_knownS | 1.58 | – | – | – | 0.78 | – |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | sim_design_composite_v3_knownS | 1.19 | 0.44 | 0.78 | 0.44 | 0.76 | 0.87 |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | ours_v3_knownS | 0.36 | 0.32 | 0.43 | 0.72 | 0.81 | 0.87 |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | pbo_v3_knownS | 0.72 | – | – | – | 0.86 | – |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | sim_design_composite_v3_knownS | 0.45 | 0.14 | 0.66 | 0.84 | 0.89 | 0.57 |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | ours_v3_knownS | 0.47 | 0.45 | 0.52 | 0.66 | 0.73 | 0.85 |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | pbo_v3_knownS | 0.93 | – | – | – | 0.86 | – |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | sim_design_composite_v3_knownS | 0.60 | 0.49 | 0.63 | 0.79 | 0.85 | 0.81 |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | ours_v3_knownS | 0.39 | 0.64 | 0.36 | 0.73 | 0.79 | 0.92 |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | pbo_v3_knownS | 0.75 | – | – | – | 0.89 | – |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | sim_design_composite_v3_knownS | 0.89 | 0.17 | 0.69 | 0.72 | 0.85 | 0.18 |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | ours_v3_knownS | 0.29 | 0.38 | 0.27 | 0.69 | 0.76 | 0.82 |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | pbo_v3_knownS | 0.40 | – | – | – | 0.89 | – |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | sim_design_composite_v3_knownS | 0.49 | 0.25 | 0.58 | 0.83 | 0.85 | 0.59 |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | ours_v3_knownS | 1.09 | 1.01 | 1.09 | 0.80 | 0.80 | 0.92 |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | pbo_v3_knownS | 0.97 | – | – | – | 0.87 | – |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | sim_design_composite_v3_knownS | 0.76 | 0.71 | 0.77 | 0.85 | 0.84 | 0.77 |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | ours_v3_knownS | 0.66 | 0.47 | 0.69 | 0.83 | 0.84 | 0.88 |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | pbo_v3_knownS | 0.59 | – | – | – | 0.90 | – |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | sim_design_composite_v3_knownS | 0.43 | 0.22 | 0.47 | 0.84 | 0.83 | 0.62 |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | ours_v3_knownS | 0.19 | 0.15 | 0.43 | 0.72 | 0.72 | 0.85 |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | pbo_v3_knownS | 0.15 | – | – | – | 0.66 | – |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | sim_design_composite_v3_knownS | 0.17 | 0.14 | 0.33 | 0.71 | 0.77 | 0.87 |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | ours_v3_knownS | 0.36 | 0.29 | 0.58 | 0.61 | 0.72 | 0.91 |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | pbo_v3_knownS | 0.39 | – | – | – | 0.62 | – |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | sim_design_composite_v3_knownS | 0.48 | 0.19 | 0.39 | 0.22 | 0.71 | 0.76 |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | ours_v3_knownS | 0.21 | 0.16 | 0.42 | 0.62 | 0.67 | 0.85 |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | pbo_v3_knownS | 0.21 | – | – | – | 0.83 | – |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | sim_design_composite_v3_knownS | 0.19 | 0.16 | 0.29 | 0.70 | 0.79 | 0.87 |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | ours_v3_knownS | 0.37 | 0.22 | 0.51 | 0.73 | 0.72 | 0.84 |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | pbo_v3_knownS | 0.32 | – | – | – | 0.84 | – |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | sim_design_composite_v3_knownS | 0.39 | 0.22 | 0.54 | 0.85 | 0.83 | 0.80 |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | ours_v3_knownS | 0.37 | 0.32 | 0.33 | 0.67 | 0.83 | 0.83 |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | pbo_v3_knownS | 0.56 | – | – | – | 0.80 | – |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | sim_design_composite_v3_knownS | 0.42 | 0.13 | 0.45 | 0.68 | 0.83 | 0.49 |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | ours_v3_knownS | 0.45 | 0.37 | 0.41 | 0.77 | 0.84 | 0.84 |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | pbo_v3_knownS | 0.63 | – | – | – | 0.92 | – |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | sim_design_composite_v3_knownS | 0.43 | 0.22 | 0.44 | 0.85 | 0.89 | 0.65 |

**Recommendations: cube corners and frozen recommendations**

| task | method | runs | final rec on exact vertex | final-rec coords exactly 0/1 | x* coords on bound | compared designs on vertex | frozen over 2nd half | never changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | ours_v3_knownS | 10 | 0/10 | 38 % | 1/4 | 9 % | 0 % | 0 % |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0/10 | 28 % | 1/4 | 6 % | 0 % | 0 % |
| RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0/10 | 32 % | 1/4 | 3 % | 0 % | 0 % |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | ours_v3_knownS | 10 | 0/10 | 22 % | 1/4 | 1 % | 0 % | 0 % |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0/10 | 18 % | 1/4 | 4 % | 0 % | 0 % |
| RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0/10 | 15 % | 1/4 | 1 % | 0 % | 0 % |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | ours_v3_knownS | 10 | 0/10 | 54 % | 0/7 | 2 % | 0 % | 0 % |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0/10 | 49 % | 0/7 | 8 % | 0 % | 0 % |
| RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0/10 | 57 % | 0/7 | 1 % | 0 % | 0 % |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | ours_v3_knownS | 10 | 0/10 | 60 % | 4/7 | 0 % | 0 % | 0 % |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0/10 | 47 % | 4/7 | 7 % | 0 % | 0 % |
| RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0/10 | 60 % | 4/7 | 1 % | 0 % | 0 % |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | ours_v3_knownS | 10 | 0/10 | 20 % | 0/3 | 1 % | 0 % | 0 % |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0/10 | 3 % | 0/3 | 8 % | 0 % | 0 % |
| RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0/10 | 0 % | 0/3 | 4 % | 0 % | 0 % |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | ours_v3_knownS | 10 | 0/10 | 22 % | 0/4 | 1 % | 0 % | 0 % |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0/10 | 22 % | 0/4 | 13 % | 0 % | 0 % |
| RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0/10 | 22 % | 0/4 | 6 % | 0 % | 0 % |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | ours_v3_knownS | 10 | 0/10 | 52 % | 3/6 | 5 % | 0 % | 0 % |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0/10 | 43 % | 3/6 | 5 % | 0 % | 0 % |
| RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0/10 | 50 % | 3/6 | 2 % | 0 % | 0 % |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | ours_v3_knownS | 10 | 0/10 | 42 % | 2/5 | 3 % | 0 % | 0 % |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0/10 | 34 % | 2/5 | 5 % | 0 % | 0 % |
| RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0/10 | 40 % | 2/5 | 2 % | 0 % | 0 % |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | ours_v3_knownS | 10 | 0/10 | 49 % | 0/7 | 1 % | 0 % | 0 % |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0/10 | 43 % | 0/7 | 6 % | 0 % | 0 % |
| RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0/10 | 41 % | 0/7 | 1 % | 0 % | 0 % |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | ours_v3_knownS | 10 | 0/10 | 15 % | 0/4 | 0 % | 0 % | 0 % |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0/10 | 0 % | 0/4 | 4 % | 0 % | 0 % |
| RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0/10 | 0 % | 0/4 | 1 % | 0 % | 0 % |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | ours_v3_knownS | 10 | 0/10 | 46 % | 2/5 | 4 % | 0 % | 0 % |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0/10 | 42 % | 2/5 | 6 % | 0 % | 0 % |
| RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0/10 | 52 % | 2/5 | 4 % | 0 % | 0 % |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | ours_v3_knownS | 10 | 0/10 | 47 % | 2/7 | 1 % | 0 % | 0 % |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0/10 | 43 % | 2/7 | 6 % | 0 % | 0 % |
| RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0/10 | 44 % | 2/7 | 0 % | 0 % | 0 % |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | ours_v3_knownS | 10 | 0/10 | 0 % | 0/3 | 0 % | 0 % | 0 % |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0/10 | 0 % | 0/3 | 8 % | 0 % | 0 % |
| RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0/10 | 3 % | 0/3 | 3 % | 0 % | 0 % |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | ours_v3_knownS | 10 | 0/10 | 25 % | 1/4 | 4 % | 0 % | 0 % |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | pbo_v3_knownS | 10 | 0/10 | 12 % | 1/4 | 13 % | 0 % | 0 % |
| RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 | sim_design_composite_v3_knownS | 10 | 0/10 | 25 % | 1/4 | 2 % | 0 % | 0 % |

## F. Determinism (reruns) — PASS

- **INFO** determinism: 3/3 randomly chosen logs reproduced bit-identically with a snapshot of /pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v5_R3 (content hash 651fdb824130); candidates: 420 of 420 logs
- **PASS** rerun of RE34_priority_bump_lam3.37_dnat_648b7a__ours_v3_knownS__b100__s3.json: 158 queries and 10 checkpoint regrets bit-identical (threads 1)
- **PASS** rerun of RE61_priority_bump_lam2.38_dnat_2e97c5__ours_v3_knownS__b100__s5.json: 153 queries and 10 checkpoint regrets bit-identical (threads 1)
- **PASS** rerun of RE61_priority_bump_lam2.38_dnat_2e97c5__pbo_v3_knownS__b100__s1.json: 100 queries and 10 checkpoint regrets bit-identical (threads 1)

## G. Statistics (independent recomputation) — PASS

- **NA** no project summary given (--diff-summary FILE): the audit's tables were not diffed against the project's
- **INFO** statistics written to reports/v5/v5_breadth_knownS_stats.csv (one row per task × method × checkpoint, and per method pair)
- **PASS** independent statistics computed per task for 14 task(s); nothing is pooled across tasks; paired differences use the seed intersection

**RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.07800**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0235 ± 0.0038 | 0.30 | 0.0238 |
| pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0174 ± 0.0032 | 0.22 | 0.0153 |
| sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0236 ± 0.0053 | 0.30 | 0.0273 |

**RE21/chebyshev/bump[0,1,2]/lam=1.82/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v3_knownS − pbo_v3_knownS | 10 | +0.0060 ± 0.0057 | +0.08 | 3/10 |
| ours_v3_knownS − sim_design_composite_v3_knownS | 10 | -0.0001 ± 0.0055 | -0.00 | 5/10 |
| pbo_v3_knownS − sim_design_composite_v3_knownS | 10 | -0.0062 ± 0.0069 | -0.08 | 5/10 |

**RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.07527**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0329 ± 0.0183 | 0.44 | 0.0135 |
| pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0434 ± 0.0095 | 0.58 | 0.0508 |
| sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0279 ± 0.0060 | 0.37 | 0.0250 |

**RE33/priority/bump[0,1,2]/lam=0.728/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v3_knownS − pbo_v3_knownS | 10 | -0.0104 ± 0.0228 | -0.14 | 7/10 |
| ours_v3_knownS − sim_design_composite_v3_knownS | 10 | +0.0050 ± 0.0181 | +0.07 | 6/10 |
| pbo_v3_knownS − sim_design_composite_v3_knownS | 10 | +0.0154 ± 0.0128 | +0.21 | 5/10 |

**RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.06733**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0509 ± 0.0094 | 0.76 | 0.0466 |
| pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0510 ± 0.0064 | 0.76 | 0.0568 |
| sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0616 ± 0.0149 | 0.92 | 0.0422 |

**RE35/priority/bump[0,1,2]/lam=0.964/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v3_knownS − pbo_v3_knownS | 10 | -0.0000 ± 0.0114 | -0.00 | 6/10 |
| ours_v3_knownS − sim_design_composite_v3_knownS | 10 | -0.0107 ± 0.0222 | -0.16 | 4/10 |
| pbo_v3_knownS − sim_design_composite_v3_knownS | 10 | -0.0106 ± 0.0128 | -0.16 | 5/10 |

**RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.07374**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0899 ± 0.0144 | 1.22 | 0.0793 |
| pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0517 ± 0.0137 | 0.70 | 0.0395 |
| sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0676 ± 0.0129 | 0.92 | 0.0563 |

**RE41/priority/bump[0,1,2]/lam=1.5/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v3_knownS − pbo_v3_knownS | 10 | +0.0382 ± 0.0205 | +0.52 | 3/10 |
| ours_v3_knownS − sim_design_composite_v3_knownS | 10 | +0.0224 ± 0.0155 | +0.30 | 3/10 |
| pbo_v3_knownS − sim_design_composite_v3_knownS | 10 | -0.0158 ± 0.0198 | -0.21 | 5/10 |

**RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.16234**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1121 ± 0.0183 | 0.69 | 0.1477 |
| pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0288 ± 0.0144 | 0.18 | 0.0172 |
| sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0284 ± 0.0057 | 0.17 | 0.0250 |

**RE61/priority/bump[0,1,2]/lam=2.38/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v3_knownS − pbo_v3_knownS | 10 | +0.0832 ± 0.0288 | +0.51 | 1/10 |
| ours_v3_knownS − sim_design_composite_v3_knownS | 10 | +0.0837 ± 0.0182 | +0.52 | 1/10 |
| pbo_v3_knownS − sim_design_composite_v3_knownS | 10 | +0.0004 ± 0.0142 | +0.00 | 8/10 |

**RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.06421**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0435 ± 0.0221 | 0.68 | 0.0183 |
| pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0088 ± 0.0035 | 0.14 | 0.0048 |
| sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0303 ± 0.0164 | 0.47 | 0.0114 |

**RE37/priority/bump[0,1,2]/lam=2.69/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v3_knownS − pbo_v3_knownS | 10 | +0.0347 ± 0.0202 | +0.54 | 1/10 |
| ours_v3_knownS − sim_design_composite_v3_knownS | 10 | +0.0132 ± 0.0292 | +0.21 | 4/10 |
| pbo_v3_knownS − sim_design_composite_v3_knownS | 10 | -0.0215 ± 0.0170 | -0.33 | 8/10 |

**RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.19072**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.1467 ± 0.1020 | 0.77 | 0.0252 |
| pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0845 ± 0.0315 | 0.44 | 0.0498 |
| sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0322 ± 0.0115 | 0.17 | 0.0165 |

**RE42/priority/bump[0,1,2]/lam=2.95/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v3_knownS − pbo_v3_knownS | 10 | +0.0622 ± 0.1116 | +0.33 | 6/10 |
| ours_v3_knownS − sim_design_composite_v3_knownS | 10 | +0.1144 ± 0.0924 | +0.60 | 3/10 |
| pbo_v3_knownS − sim_design_composite_v3_knownS | 10 | +0.0522 ± 0.0360 | +0.27 | 4/10 |

**RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.09746**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0439 ± 0.0302 | 0.45 | 0.0100 |
| pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0314 ± 0.0084 | 0.32 | 0.0251 |
| sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0476 ± 0.0333 | 0.49 | 0.0076 |

**RE34/priority/bump[0,1,2]/lam=3.37/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v3_knownS − pbo_v3_knownS | 10 | +0.0125 ± 0.0329 | +0.13 | 7/10 |
| ours_v3_knownS − sim_design_composite_v3_knownS | 10 | -0.0037 ± 0.0486 | -0.04 | 5/10 |
| pbo_v3_knownS − sim_design_composite_v3_knownS | 10 | -0.0161 ± 0.0332 | -0.17 | 5/10 |

**RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.06022**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0496 ± 0.0123 | 0.82 | 0.0374 |
| pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0491 ± 0.0072 | 0.82 | 0.0449 |
| sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0466 ± 0.0077 | 0.77 | 0.0399 |

**RE35/target_then_min/bump[0,1,2]/lam=0.32/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v3_knownS − pbo_v3_knownS | 10 | +0.0005 ± 0.0176 | +0.01 | 7/10 |
| ours_v3_knownS − sim_design_composite_v3_knownS | 10 | +0.0030 ± 0.0098 | +0.05 | 6/10 |
| pbo_v3_knownS − sim_design_composite_v3_knownS | 10 | +0.0025 ± 0.0118 | +0.04 | 3/10 |

**RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.06921**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0501 ± 0.0154 | 0.72 | 0.0332 |
| pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0327 ± 0.0041 | 0.47 | 0.0336 |
| sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0105 ± 0.0019 | 0.15 | 0.0082 |

**RE33/target_then_min/bump[0,1,2]/lam=0.358/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v3_knownS − pbo_v3_knownS | 10 | +0.0174 ± 0.0152 | +0.25 | 5/10 |
| ours_v3_knownS − sim_design_composite_v3_knownS | 10 | +0.0396 ± 0.0150 | +0.57 | 3/10 |
| pbo_v3_knownS − sim_design_composite_v3_knownS | 10 | +0.0222 ± 0.0033 | +0.32 | 0/10 |

**RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.09662**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0410 ± 0.0132 | 0.42 | 0.0167 |
| pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0271 ± 0.0106 | 0.28 | 0.0119 |
| sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0600 ± 0.0203 | 0.62 | 0.0462 |

**RE34/target_then_min/bump[0,1,2]/lam=0.419/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v3_knownS − pbo_v3_knownS | 10 | +0.0140 ± 0.0162 | +0.14 | 3/10 |
| ours_v3_knownS − sim_design_composite_v3_knownS | 10 | -0.0189 ± 0.0193 | -0.20 | 4/10 |
| pbo_v3_knownS − sim_design_composite_v3_knownS | 10 | -0.0329 ± 0.0225 | -0.34 | 6/10 |

**RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.11375**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0872 ± 0.0345 | 0.77 | 0.0558 |
| pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0732 ± 0.0109 | 0.64 | 0.0723 |
| sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0652 ± 0.0323 | 0.57 | 0.0356 |

**RE41/target_then_min/bump[0,1,2]/lam=0.956/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v3_knownS − pbo_v3_knownS | 10 | +0.0140 ± 0.0342 | +0.12 | 5/10 |
| ours_v3_knownS − sim_design_composite_v3_knownS | 10 | +0.0220 ± 0.0506 | +0.19 | 4/10 |
| pbo_v3_knownS − sim_design_composite_v3_knownS | 10 | +0.0080 ± 0.0390 | +0.07 | 1/10 |

**RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.19729**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0251 ± 0.0077 | 0.13 | 0.0144 |
| pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0303 ± 0.0050 | 0.15 | 0.0275 |
| sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0921 ± 0.0490 | 0.47 | 0.0285 |

**RE61/target_then_min/bump[0,1,2]/lam=1.15/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v3_knownS − pbo_v3_knownS | 10 | -0.0052 ± 0.0084 | -0.03 | 7/10 |
| ours_v3_knownS − sim_design_composite_v3_knownS | 10 | -0.0670 ± 0.0511 | -0.34 | 6/10 |
| pbo_v3_knownS − sim_design_composite_v3_knownS | 10 | -0.0618 ± 0.0477 | -0.31 | 5/10 |

**RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 — regret (mean ± SE over seeds), s = 0.06797**

| method | n | seeds | @33 | @66 | final @100 | final / s | median final |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0065 ± 0.0013 | 0.10 | 0.0060 |
| pbo_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0147 ± 0.0036 | 0.22 | 0.0114 |
| sim_design_composite_v3_knownS | 10 | 0,1,2,3,4,5,6,7,8,9 | – | – | 0.0110 ± 0.0034 | 0.16 | 0.0082 |

**RE37/target_then_min/bump[0,1,2]/lam=2.04/native/err=0.3/b100 — paired differences in final regret on the common seeds (negative: first is better)**

| pair | common seeds | mean diff ± SE | diff / s | first better |
| --- | --- | --- | --- | --- |
| ours_v3_knownS − pbo_v3_knownS | 10 | -0.0082 ± 0.0039 | -0.12 | 8/10 |
| ours_v3_knownS − sim_design_composite_v3_knownS | 10 | -0.0045 ± 0.0034 | -0.07 | 5/10 |
| pbo_v3_knownS − sim_design_composite_v3_knownS | 10 | +0.0038 ± 0.0055 | +0.06 | 4/10 |

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
