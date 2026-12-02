# Audit report — code work/snap_79d5c3764922

Generated 2026-11-30 13:01 by `audit/audit.py` (audit seed 20261130). Logs: 0 runs, 0 task(s). Code dir: `work/snap_79d5c3764922`. Wall time 1132 s.

## Verdict: **PASS**

| check | status | FAIL | WARN | not checkable |
| --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | NOT RUN | 0 | 0 | 0 |
| B. Simulated human (calibration, orientation, dependence, query quality) | NOT RUN | 0 | 0 | 0 |
| C. Information access and budgets | NOT RUN | 0 | 0 | 0 |
| D. Completeness, balance, mixtures | NOT RUN | 0 | 0 | 0 |
| E. Model health | NOT RUN | 0 | 0 | 0 |
| F. Determinism (reruns) | NOT RUN | 0 | 0 | 0 |
| G. Statistics (independent recomputation) | NOT RUN | 0 | 0 | 0 |
| H. Metamorphic tests on the code | PASS | 0 | 0 | 0 |

## H. Metamorphic tests on the code — PASS

- **INFO** transform 'swap': trajectories are not bit-identical for ['bope'] (for no method: expected if the transform only holds up to floating point). The first divergence is listed in the table (a coordinate difference near 1e-11 is floating-point order dependence that the optimisers then amplify; the results are then compared statistically): bope: NOT EXACT, stat. unchanged
- **INFO** transforms: perm = relabel design coordinates; flip_y = outcomes shown as 1 − y with g mirrored; const_g / const_a = constant added to g / a; lam0_a = a replaced by garbage at λ = 0; swap = both items of every model-chosen comparison presented in the opposite order with a consistent human; padding and human symmetry are tested directly on the task
- PASS × 17 (e.g. code 79d5c3764922, RE37 λ=0: the code's Task.U / Task.h equal the audit's independent U / h at 64 random designs (max diff 1.1e-16 / 0.0e+00))

**Metamorphic tests, code 79d5c3764922 (work/snap_79d5c3764922), RE37, budget 16, own-truth regrets. Exact transforms must give bit-identical trajectories (compared as (winner, loser) sequences and recommendations); statistical ones are compared by Mann-Whitney over seeds (low power at this size)**

| transform | method | trajectory | n | mean final regret base vs transformed | test | verdict |
| --- | --- | --- | --- | --- | --- | --- |
| const_g | bope | identical trajectories | 2/2 seeds | – | – | EXACT |
| const_a | bope | identical trajectories | 2/2 seeds | – | – | EXACT |
| lam0_a | bope | identical trajectories | 2/2 seeds | – | – | EXACT |
| swap | bope | exact in 0/2; first divergence at query 15 of 34 (max coord diff 1.4e-11) | 30 seeds | 0.1357 vs 0.1364 | final p = 0.706, mean-over-run p = 0.842 | NOT EXACT, stat. unchanged |
| perm | bope | trajectories differ | 30 seeds | 0.1357 vs 0.1535 | final p = 0.212, mean-over-run p = 0.501 | stat. unchanged |
| flip_y | bope | trajectories differ | 30 seeds | 0.1357 vs 0.1620 | final p = 0.212, mean-over-run p = 0.994 | stat. unchanged |
