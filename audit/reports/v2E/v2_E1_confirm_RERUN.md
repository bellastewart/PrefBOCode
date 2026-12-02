# Audit report — /pscratch/sd/i/istewart/prefbo_runs/v2_E1_confirm

Generated 2026-11-30 14:36 by `audit/audit.py` (audit seed 20261130). Logs: 480 runs, 4 task(s). Code dir: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521`. Wall time 40 s.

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

- **INFO** determinism: 3/3 randomly chosen logs reproduced bit-identically with a snapshot of /pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521 (content hash bdad7f6e3f9c); candidates: 480 of 480 logs
- **PASS** rerun of RE33_chebyshev_bump_lam1_dnat_078313__pbo_v2_beta1__b60__s18.json: 60 queries and 12 checkpoint regrets bit-identical (threads 1)
- **PASS** rerun of RE37_chebyshev_bump_lam0_dnat_11ee24__pbo_eubo__b60__s3.json: 60 queries and 12 checkpoint regrets bit-identical (threads 1)
- **PASS** rerun of RE37_chebyshev_bump_lam1_dnat_c26987__oracle__b60__s11.json: 70 queries and 12 checkpoint regrets bit-identical (threads 1)

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
