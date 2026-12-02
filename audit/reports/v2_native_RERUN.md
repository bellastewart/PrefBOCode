# Audit report — ../results_v2/native

Generated 2026-11-30 12:29 by `audit/audit.py` (audit seed 20261130). Logs: 130 runs, 2 task(s). Code dir: `../code_v2`. Wall time 160 s.

## Verdict: **WARN**

| check | status | FAIL | WARN | not checkable |
| --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | NOT RUN | 0 | 0 | 0 |
| B. Simulated human (calibration, orientation, dependence, query quality) | NOT RUN | 0 | 0 | 0 |
| C. Information access and budgets | NOT RUN | 0 | 0 | 0 |
| D. Completeness, balance, mixtures | NOT RUN | 0 | 0 | 0 |
| E. Model health | NOT RUN | 0 | 0 | 0 |
| F. Determinism (reruns) | WARN | 0 | 1 | 0 |
| G. Statistics (independent recomputation) | NOT RUN | 0 | 0 | 0 |
| H. Metamorphic tests on the code | NA | 0 | 0 | 1 |

## F. Determinism (reruns) — WARN

- **WARN** the code in --code-dir has configuration fields that the logs lack ([((), ('exact_h',))]): the logs were written by an earlier code version; the reruns say whether the current code still reproduces them
- **INFO** determinism: 8/8 randomly chosen logs reproduced bit-identically with a snapshot of ../code_v2 (content hash da5b74e830dc); candidates: 130 of 130 logs
- **PASS** rerun of RE37_chebyshev_held_back_lam1_dnat_807616__pbo_v2_beta1__b60__s3.json: 60 queries and 12 checkpoint regrets bit-identical (threads 1) [the code has config fields the log does not: task [], method ['exact_h'] — the log predates this code version]
- **PASS** rerun of RE37_chebyshev_held_back_lam1_dnat_807616__sim_design_composite_v2_beta05__b60__s0.json: 76 queries and 12 checkpoint regrets bit-identical (threads 1) [the code has config fields the log does not: task [], method ['exact_h'] — the log predates this code version]
- **PASS** rerun of RE37_chebyshev_held_back_lam0_dnat_88142d__bope__b60__s0.json: 100 queries and 12 checkpoint regrets bit-identical (threads 1) [the code has config fields the log does not: task [], method ['exact_h'] — the log predates this code version]
- **PASS** rerun of RE37_chebyshev_held_back_lam1_dnat_807616__pbo_eubo__b60__s1.json: 60 queries and 12 checkpoint regrets bit-identical (threads 1) [the code has config fields the log does not: task [], method ['exact_h'] — the log predates this code version]
- **PASS** rerun of RE37_chebyshev_held_back_lam1_dnat_807616__ours_v2_hyp__b60__s4.json: 71 queries and 12 checkpoint regrets bit-identical (threads 1) [the code has config fields the log does not: task [], method ['exact_h'] — the log predates this code version]
- **PASS** rerun of RE37_chebyshev_held_back_lam1_dnat_807616__sim_design_composite_v2_beta05__b60__s2.json: 78 queries and 12 checkpoint regrets bit-identical (threads 1) [the code has config fields the log does not: task [], method ['exact_h'] — the log predates this code version]
- **PASS** rerun of RE37_chebyshev_held_back_lam1_dnat_807616__ours_v2_beta1__b60__s0.json: 77 queries and 12 checkpoint regrets bit-identical (threads 1) [the code has config fields the log does not: task [], method ['exact_h'] — the log predates this code version]
- **PASS** rerun of RE37_chebyshev_held_back_lam1_dnat_807616__ours_v2_maxsd__b60__s1.json: 70 queries and 12 checkpoint regrets bit-identical (threads 1) [the code has config fields the log does not: task [], method ['exact_h'] — the log predates this code version]

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
