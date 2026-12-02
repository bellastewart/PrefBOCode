# Audit report — /pscratch/sd/i/istewart/prefbo_runs/v2_E2_dim_NS600

Generated 2026-11-30 15:50 by `audit/audit.py` (audit seed 20261130). Logs: 54 runs, 2 task(s). Code dir: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521`. Wall time 358 s.

## Verdict: **PASS**

| check | status | FAIL | CANNOT AUDIT | WARN | not checkable |
| --- | --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | NOT RUN | 0 | 0 | 0 | 0 |
| B. Simulated human (calibration, orientation, dependence, query quality) | NOT RUN | 0 | 0 | 0 | 0 |
| C. Information access and budgets | NOT RUN | 0 | 0 | 0 | 0 |
| D. Completeness, balance, mixtures | NOT RUN | 0 | 0 | 0 | 0 |
| E. Model health | NOT RUN | 0 | 0 | 0 | 0 |
| F. Determinism (reruns) | PASS | 0 | 0 | 0 | 0 |
| G. Statistics (independent recomputation) | NOT RUN | 0 | 0 | 0 | 0 |
| H. Metamorphic tests on the code | NA | 0 | 0 | 0 | 1 |

## F. Determinism (reruns) — PASS

- **INFO** rerun sample = the 3 shortest runs of the directory (--rerun-fastest), not a random sample: sim_design_composite_v2_beta1
- **INFO** determinism: 3/3 shortest logs reproduced bit-identically with a snapshot of /pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521 (content hash bdad7f6e3f9c); candidates: 54 of 54 logs
- **PASS** rerun of RE37_chebyshev_bump_lam1_L20_0e344e__sim_design_composite_v2_beta1__b60__s8.json: 660 queries and 12 checkpoint regrets bit-identical (threads 1)
- **PASS** rerun of RE37_chebyshev_bump_lam1_L20_0e344e__sim_design_composite_v2_beta1__b60__s6.json: 660 queries and 12 checkpoint regrets bit-identical (threads 1)
- **PASS** rerun of RE37_chebyshev_bump_lam1_L20_0e344e__sim_design_composite_v2_beta1__b60__s0.json: 660 queries and 12 checkpoint regrets bit-identical (threads 1)

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
