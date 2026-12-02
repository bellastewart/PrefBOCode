# Audit report — /pscratch/sd/i/istewart/prefbo_runs/wave1

Generated 2026-11-30 12:27 by `audit/audit.py` (audit seed 20261130). Logs: 175 runs, 4 task(s). Code dir: `../code`. Wall time 133 s.

## Verdict: **PASS**

| check | status | FAIL | WARN | not checkable |
| --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | NOT RUN | 0 | 0 | 0 |
| B. Simulated human (calibration, orientation, dependence, query quality) | NOT RUN | 0 | 0 | 0 |
| C. Information access and budgets | NOT RUN | 0 | 0 | 0 |
| D. Completeness, balance, mixtures | NOT RUN | 0 | 0 | 0 |
| E. Model health | NOT RUN | 0 | 0 | 0 |
| F. Determinism (reruns) | PASS | 0 | 0 | 0 |
| G. Statistics (independent recomputation) | NOT RUN | 0 | 0 | 0 |
| H. Metamorphic tests on the code | NA | 0 | 0 | 1 |

## F. Determinism (reruns) — PASS

- **INFO** determinism: 3/3 randomly chosen logs reproduced bit-identically with a snapshot of ../code (content hash c9b392aab6de); candidates: 71 of 175 logs
- **PASS** rerun of RE37_chebyshev_held_back_lam0_dnat_a4957b__oracle__b100__s0.json: 110 queries and 20 checkpoint regrets bit-identical (threads 4)
- **PASS** rerun of RE37_chebyshev_held_back_lam0_dnat_a4957b__pbo_eubo__b100__s4.json: 100 queries and 20 checkpoint regrets bit-identical (threads 1)
- **PASS** rerun of RE37_chebyshev_held_back_lam1_dnat_3c46b5__oracle__b100__s4.json: 110 queries and 20 checkpoint regrets bit-identical (threads 1)

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
