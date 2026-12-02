# Audit report — ../results/pilot_re37

Generated 2026-11-30 12:24 by `audit/audit.py` (audit seed 20261130). Logs: 90 runs, 2 task(s). Code dir: `../code`. Wall time 148 s.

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

- **INFO** determinism: 4/4 randomly chosen logs reproduced bit-identically with a snapshot of ../code (content hash c9b392aab6de); candidates: 90 of 90 logs
- **PASS** rerun of RE37_chebyshev_held_back_lam1_dnat_3c46b5__ours_two_phase__b60__s4.json: 100 queries and 12 checkpoint regrets bit-identical (threads 1)
- **PASS** rerun of RE37_chebyshev_held_back_lam0_dnat_a4957b__separate_sum__b60__s4.json: 100 queries and 12 checkpoint regrets bit-identical (threads 1)
- **PASS** rerun of RE37_chebyshev_held_back_lam1_dnat_3c46b5__ours_joint__b60__s2.json: 100 queries and 12 checkpoint regrets bit-identical (threads 1)
- **PASS** rerun of RE37_chebyshev_held_back_lam0_dnat_a4957b__ours_two_phase_fixedhp__b60__s4.json: 100 queries and 12 checkpoint regrets bit-identical (threads 1)

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
