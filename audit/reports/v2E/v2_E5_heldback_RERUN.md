# Audit report — /pscratch/sd/i/istewart/prefbo_runs/v2_E5_heldback

Generated 2026-11-30 15:22 by `audit/audit.py` (audit seed 20261130). Logs: 280 runs, 4 task(s). Code dir: `/pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521`. Wall time 96 s.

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

- **INFO** determinism: 3/3 randomly chosen logs reproduced bit-identically with a snapshot of /pscratch/sd/i/istewart/prefbo_runs/code_snapshots/v2_584c521 (content hash bdad7f6e3f9c); candidates: 109 of 280 logs
- **PASS** rerun of RE37_chebyshev_held_back_lam1_L20_282c53__sim_design_composite_v2_beta1_exacth__b150__s6.json: 150 queries and 15 checkpoint regrets bit-identical (threads 1)
- **PASS** rerun of RE37_chebyshev_held_back_lam1_dnat_807616__ours_v2_beta1_exacth__b150__s6.json: 150 queries and 15 checkpoint regrets bit-identical (threads 1)
- **PASS** rerun of RE37_chebyshev_held_back_lam1_dnat_807616__pbo_v2_beta1__b150__s4.json: 150 queries and 15 checkpoint regrets bit-identical (threads 1)

## H. Metamorphic tests on the code — NA

- **NA** metamorphic tests not run in this invocation (use --meta --code-dir DIR, or --meta-only)
