# Audit report — code work/snap_79d5c3764922

Generated 2026-11-30 12:08 by `audit/audit.py` (audit seed 20261130). Logs: 0 runs, 0 task(s). Code dir: `work/snap_79d5c3764922`. Wall time 321 s.

## Verdict: **WARN**

| check | status | FAIL | WARN | not checkable |
| --- | --- | --- | --- | --- |
| A. Ground truth (U, regret, optimum, reference levels) | NOT RUN | 0 | 0 | 0 |
| B. Simulated human (calibration, orientation, dependence, query quality) | NOT RUN | 0 | 0 | 0 |
| C. Information access and budgets | NOT RUN | 0 | 0 | 0 |
| D. Completeness, balance, mixtures | NOT RUN | 0 | 0 | 0 |
| E. Model health | NOT RUN | 0 | 0 | 0 |
| F. Determinism (reruns) | NOT RUN | 0 | 0 | 0 |
| G. Statistics (independent recomputation) | NOT RUN | 0 | 0 | 0 |
| H. Metamorphic tests on the code | WARN | 0 | 1 | 0 |

## H. Metamorphic tests on the code — WARN

- **WARN** transform 'swap': trajectories are not bit-identical for ['bope', 'pbo_eubo', 'ours_two_phase', 'separate_sum', 'sim_design_composite', 'ours_joint'] while they are for ['ours_v2', 'sim_design_composite_v2', 'pbo_v2', 'ours_v2_offset'] — these methods fail an invariance the others pass exactly; statistical comparison: bope: NOT EXACT, borderline, pbo_eubo: NOT EXACT, stat. unchanged, ours_two_phase: NOT EXACT, stat. unchanged, separate_sum: NOT EXACT, stat. unchanged, sim_design_composite: NOT EXACT, stat. unchanged, ours_joint: NOT EXACT, stat. unchanged
- **INFO** transforms: perm = relabel design coordinates; flip_y = outcomes shown as 1 − y with g mirrored; const_g / const_a = constant added to g / a; lam0_a = a replaced by garbage at λ = 0; swap = both items of every model-chosen comparison presented in the opposite order with a consistent human; padding and human symmetry are tested directly on the task
- PASS × 17 (e.g. code 79d5c3764922, RE37 λ=0: the code's Task.U / Task.h equal the audit's independent U / h at 64 random designs (max diff 1.1e-16 / 0.0e+00))

**Metamorphic tests, code 79d5c3764922 (work/snap_79d5c3764922), RE37, budget 16, own-truth regrets. Exact transforms must give bit-identical trajectories (compared as (winner, loser) sequences and recommendations); statistical ones are compared by Mann-Whitney over seeds (low power at this size)**

| transform | method | trajectory | n | mean final regret base vs transformed | test | verdict |
| --- | --- | --- | --- | --- | --- | --- |
| const_g | bope | identical trajectories | 2/2 seeds | – | – | EXACT |
| const_a | bope | identical trajectories | 2/2 seeds | – | – | EXACT |
| lam0_a | bope | identical trajectories | 2/2 seeds | – | – | EXACT |
| swap | bope | exact in 0/2; first divergence at query 15 of 34 (max coord diff 1.4e-11) | 4 seeds | 0.0837 vs 0.0990 | final p = 0.029, mean-over-run p = 0.886 | NOT EXACT, borderline |
| perm | bope | trajectories differ | 4 seeds | 0.0837 vs 0.1088 | final p = 0.114, mean-over-run p = 0.486 | stat. unchanged |
| flip_y | bope | trajectories differ | 4 seeds | 0.0837 vs 0.1693 | final p = 0.029, mean-over-run p = 0.486 | borderline |
| const_g | pbo_eubo | identical trajectories | 2/2 seeds | – | – | EXACT |
| const_a | pbo_eubo | identical trajectories | 2/2 seeds | – | – | EXACT |
| lam0_a | pbo_eubo | identical trajectories | 2/2 seeds | – | – | EXACT |
| swap | pbo_eubo | exact in 0/2; first divergence at query 4 of 16 (max coord diff 1.3e-11) | 4 seeds | 0.0494 vs 0.0525 | final p = 0.885, mean-over-run p = 0.886 | NOT EXACT, stat. unchanged |
| perm | pbo_eubo | trajectories differ | 4 seeds | 0.0494 vs 0.0246 | final p = 1.000, mean-over-run p = 1.000 | stat. unchanged |
| flip_y | pbo_eubo | trajectories differ | 4 seeds | 0.0494 vs 0.0494 | final p = 1.000, mean-over-run p = 1.000 | stat. unchanged |
| const_g | ours_two_phase | identical trajectories | 2/2 seeds | – | – | EXACT |
| const_a | ours_two_phase | identical trajectories | 2/2 seeds | – | – | EXACT |
| lam0_a | ours_two_phase | identical trajectories | 2/2 seeds | – | – | EXACT |
| swap | ours_two_phase | exact in 0/2; first divergence at query 15 of 34 (max coord diff 1.4e-11) | 4 seeds | 0.0431 vs 0.0456 | final p = 0.886, mean-over-run p = 0.686 | NOT EXACT, stat. unchanged |
| perm | ours_two_phase | trajectories differ | 4 seeds | 0.0431 vs 0.0513 | final p = 0.886, mean-over-run p = 0.200 | stat. unchanged |
| flip_y | ours_two_phase | trajectories differ | 4 seeds | 0.0431 vs 0.0414 | final p = 0.686, mean-over-run p = 0.886 | stat. unchanged |
| const_g | separate_sum | identical trajectories | 2/2 seeds | – | – | EXACT |
| const_a | separate_sum | identical trajectories | 2/2 seeds | – | – | EXACT |
| lam0_a | separate_sum | identical trajectories | 2/2 seeds | – | – | EXACT |
| swap | separate_sum | exact in 0/2; first divergence at query 15 of 34 (max coord diff 1.4e-11) | 4 seeds | 0.0428 vs 0.0623 | final p = 0.886, mean-over-run p = 0.343 | NOT EXACT, stat. unchanged |
| perm | separate_sum | trajectories differ | 4 seeds | 0.0428 vs 0.0829 | final p = 0.200, mean-over-run p = 1.000 | stat. unchanged |
| flip_y | separate_sum | trajectories differ | 4 seeds | 0.0428 vs 0.0615 | final p = 0.886, mean-over-run p = 1.000 | stat. unchanged |
| const_g | sim_design_composite | identical trajectories | 2/2 seeds | – | – | EXACT |
| const_a | sim_design_composite | identical trajectories | 2/2 seeds | – | – | EXACT |
| lam0_a | sim_design_composite | identical trajectories | 2/2 seeds | – | – | EXACT |
| swap | sim_design_composite | exact in 0/2; first divergence at query 15 of 34 (max coord diff 3.5e-06) | 4 seeds | 0.0558 vs 0.0413 | final p = 0.686, mean-over-run p = 1.000 | NOT EXACT, stat. unchanged |
| perm | sim_design_composite | trajectories differ | 4 seeds | 0.0558 vs 0.0472 | final p = 0.686, mean-over-run p = 0.486 | stat. unchanged |
| flip_y | sim_design_composite | trajectories differ | 4 seeds | 0.0558 vs 0.0550 | final p = 0.886, mean-over-run p = 0.886 | stat. unchanged |
| const_g | ours_joint | identical trajectories | 2/2 seeds | – | – | EXACT |
| const_a | ours_joint | identical trajectories | 2/2 seeds | – | – | EXACT |
| lam0_a | ours_joint | identical trajectories | 2/2 seeds | – | – | EXACT |
| swap | ours_joint | exact in 0/2; first divergence at query 15 of 34 (max coord diff 2.8e-02) | 4 seeds | 0.0713 vs 0.0666 | final p = 0.686, mean-over-run p = 0.686 | NOT EXACT, stat. unchanged |
| perm | ours_joint | trajectories differ | 4 seeds | 0.0713 vs 0.0346 | final p = 0.200, mean-over-run p = 0.886 | stat. unchanged |
| flip_y | ours_joint | trajectories differ | 4 seeds | 0.0713 vs 0.0577 | final p = 0.486, mean-over-run p = 0.886 | stat. unchanged |
| const_g | ours_v2 | identical trajectories | 2/2 seeds | – | – | EXACT |
| const_a | ours_v2 | identical trajectories | 2/2 seeds | – | – | EXACT |
| lam0_a | ours_v2 | identical trajectories | 2/2 seeds | – | – | EXACT |
| swap | ours_v2 | identical trajectories | 2/2 seeds | – | – | EXACT |
| perm | ours_v2 | trajectories differ | 4 seeds | 0.1491 vs 0.1077 | final p = 0.114, mean-over-run p = 0.200 | stat. unchanged |
| flip_y | ours_v2 | trajectories differ | 4 seeds | 0.1491 vs 0.1397 | final p = 1.000, mean-over-run p = 0.886 | stat. unchanged |
| const_g | sim_design_composite_v2 | identical trajectories | 2/2 seeds | – | – | EXACT |
| const_a | sim_design_composite_v2 | identical trajectories | 2/2 seeds | – | – | EXACT |
| lam0_a | sim_design_composite_v2 | identical trajectories | 2/2 seeds | – | – | EXACT |
| swap | sim_design_composite_v2 | identical trajectories | 2/2 seeds | – | – | EXACT |
| perm | sim_design_composite_v2 | trajectories differ | 4 seeds | 0.1404 vs 0.1366 | final p = 1.000, mean-over-run p = 0.886 | stat. unchanged |
| flip_y | sim_design_composite_v2 | trajectories differ | 4 seeds | 0.1404 vs 0.1248 | final p = 0.486, mean-over-run p = 0.486 | stat. unchanged |
| const_g | pbo_v2 | identical trajectories | 2/2 seeds | – | – | EXACT |
| const_a | pbo_v2 | identical trajectories | 2/2 seeds | – | – | EXACT |
| lam0_a | pbo_v2 | identical trajectories | 2/2 seeds | – | – | EXACT |
| swap | pbo_v2 | identical trajectories | 2/2 seeds | – | – | EXACT |
| perm | pbo_v2 | trajectories differ | 4 seeds | 0.1518 vs 0.0702 | final p = 0.057, mean-over-run p = 0.886 | stat. unchanged |
| flip_y | pbo_v2 | trajectories differ | 4 seeds | 0.1518 vs 0.1518 | final p = 1.000, mean-over-run p = 1.000 | stat. unchanged |
| const_g | ours_v2_offset | identical trajectories | 2/2 seeds | – | – | EXACT |
| const_a | ours_v2_offset | identical trajectories | 2/2 seeds | – | – | EXACT |
| lam0_a | ours_v2_offset | identical trajectories | 2/2 seeds | – | – | EXACT |
| swap | ours_v2_offset | identical trajectories | 2/2 seeds | – | – | EXACT |
| perm | ours_v2_offset | trajectories differ | 4 seeds | 0.1306 vs 0.1496 | final p = 0.686, mean-over-run p = 0.886 | stat. unchanged |
| flip_y | ours_v2_offset | trajectories differ | 4 seeds | 0.1306 vs 0.1418 | final p = 0.686, mean-over-run p = 0.886 | stat. unchanged |
