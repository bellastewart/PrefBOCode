# Audit report — code ../code

Generated 2026-11-30 12:47 by `audit/audit.py` (audit seed 20261130). Logs: 0 runs, 0 task(s). Code dir: `../code`. Wall time 832 s.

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

- **INFO** transform 'swap': trajectories are not bit-identical for ['pbo_eubo', 'bope', 'ours_joint', 'ours_two_phase'] (for no method: expected if the transform only holds up to floating point). The first divergence is listed in the table (a coordinate difference near 1e-11 is floating-point order dependence that the optimisers then amplify; the results are then compared statistically): pbo_eubo: NOT EXACT, stat. unchanged, bope: NOT EXACT, stat. unchanged, ours_joint: NOT EXACT, stat. unchanged, ours_two_phase: NOT EXACT, stat. unchanged
- **INFO** transforms: perm = relabel design coordinates; flip_y = outcomes shown as 1 − y with g mirrored; const_g / const_a = constant added to g / a; lam0_a = a replaced by garbage at λ = 0; swap = both items of every model-chosen comparison presented in the opposite order with a consistent human; padding and human symmetry are tested directly on the task
- PASS × 17 (e.g. code c9b392aab6de, RE37 λ=0: the code's Task.U / Task.h equal the audit's independent U / h at 64 random designs (max diff 1.1e-16 / 0.0e+00))

**Metamorphic tests, code c9b392aab6de (../code), RE37, budget 16, own-truth regrets. Exact transforms must give bit-identical trajectories (compared as (winner, loser) sequences and recommendations); statistical ones are compared by Mann-Whitney over seeds (low power at this size)**

| transform | method | trajectory | n | mean final regret base vs transformed | test | verdict |
| --- | --- | --- | --- | --- | --- | --- |
| const_g | pbo_eubo | identical trajectories | 2/2 seeds | – | – | EXACT |
| const_a | pbo_eubo | identical trajectories | 2/2 seeds | – | – | EXACT |
| lam0_a | pbo_eubo | identical trajectories | 2/2 seeds | – | – | EXACT |
| swap | pbo_eubo | exact in 0/2; first divergence at query 4 of 16 (max coord diff 7.2e-15) | 4 seeds | 0.0217 vs 0.0469 | final p = 0.353, mean-over-run p = 1.000 | NOT EXACT, stat. unchanged |
| perm | pbo_eubo | trajectories differ | 4 seeds | 0.0217 vs 0.0448 | final p = 0.234, mean-over-run p = 0.886 | stat. unchanged |
| flip_y | pbo_eubo | trajectories differ | 4 seeds | 0.0217 vs 0.0217 | final p = 1.000, mean-over-run p = 1.000 | stat. unchanged |
| const_g | bope | identical trajectories | 2/2 seeds | – | – | EXACT |
| const_a | bope | identical trajectories | 2/2 seeds | – | – | EXACT |
| lam0_a | bope | identical trajectories | 2/2 seeds | – | – | EXACT |
| swap | bope | exact in 0/2; first divergence at query 15 of 34 (max coord diff 1.8e-12) | 4 seeds | 0.1734 vs 0.1657 | final p = 1.000, mean-over-run p = 0.686 | NOT EXACT, stat. unchanged |
| perm | bope | trajectories differ | 4 seeds | 0.1734 vs 0.1308 | final p = 0.486, mean-over-run p = 0.486 | stat. unchanged |
| flip_y | bope | trajectories differ | 4 seeds | 0.1734 vs 0.1119 | final p = 0.343, mean-over-run p = 0.114 | stat. unchanged |
| const_g | ours_joint | identical trajectories | 2/2 seeds | – | – | EXACT |
| const_a | ours_joint | identical trajectories | 2/2 seeds | – | – | EXACT |
| lam0_a | ours_joint | identical trajectories | 2/2 seeds | – | – | EXACT |
| swap | ours_joint | exact in 0/2; first divergence at query 15 of 34 (max coord diff 5.0e-03) | 4 seeds | 0.0698 vs 0.0623 | final p = 0.886, mean-over-run p = 0.686 | NOT EXACT, stat. unchanged |
| perm | ours_joint | trajectories differ | 4 seeds | 0.0698 vs 0.0288 | final p = 0.686, mean-over-run p = 0.486 | stat. unchanged |
| flip_y | ours_joint | trajectories differ | 4 seeds | 0.0698 vs 0.0677 | final p = 1.000, mean-over-run p = 0.114 | stat. unchanged |
| const_g | ours_two_phase | identical trajectories | 2/2 seeds | – | – | EXACT |
| const_a | ours_two_phase | identical trajectories | 2/2 seeds | – | – | EXACT |
| lam0_a | ours_two_phase | identical trajectories | 2/2 seeds | – | – | EXACT |
| swap | ours_two_phase | exact in 0/2; first divergence at query 15 of 34 (max coord diff 1.8e-12) | 4 seeds | 0.0306 vs 0.0500 | final p = 0.886, mean-over-run p = 0.486 | NOT EXACT, stat. unchanged |
| perm | ours_two_phase | trajectories differ | 4 seeds | 0.0306 vs 0.0569 | final p = 0.343, mean-over-run p = 0.686 | stat. unchanged |
| flip_y | ours_two_phase | trajectories differ | 4 seeds | 0.0306 vs 0.0922 | final p = 0.114, mean-over-run p = 0.200 | stat. unchanged |
