
### CRE31, a = held-back objective, λ = 4, human = penalised, budget 60, scored at 40

feasible fraction 18.22 %; s = 0.02106; Δ = 5.9 s; references in s: BOPE floor 71.8, best feasible corner 4.3, best of 60 random feasible 22.6, best of 120 random (U_c) 26.3; code ['f342bcc4fff98905']

| method | seeds | regret / s (mean ± SE) | median | @20 | @40 | infeasible rec. (final) | infeasible rec. (all checkpoints) | feasible-regret / s (n feasible) | design duels with an infeasible design | all comparisons with an infeasible design | N_S (search / incumbent) | simulations feasible | N_O / N_D | wall s | fits failed |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 2 (0,2) missing [1] | 3.59 ± 0.18 | 3.59 | 18.79 ± 5.45 | 3.59 ± 0.18 | 0/2 | 0.00 | 3.59 ± 0.18 (2) | 0.00 ± 0.00 | 0.02 ± 0.00 | 46 (0 / 28) | 0.43 | 4.0 / 56.0 | 307 | 0 |
| sim_design_composite_v2_beta1 | 3 (0,1,2) | 0.45 ± 0.33 | 0.22 | 8.46 ± 2.70 | 0.45 ± 0.33 | 0/3 | 0.00 | 0.45 ± 0.33 (3) | 0.06 ± 0.06 | 0.06 ± 0.06 | 41 (0 / 11) | 0.48 | 0.0 / 60.0 | 388 | 0 |
| pbo_v2_beta1 | 2 (0,1) missing [2] | 3.60 ± 0.96 | 3.60 | 9.06 ± 2.00 | 3.60 ± 0.96 | 0/2 | 0.04 | 3.60 ± 0.96 (2) | 0.39 ± 0.03 | 0.39 ± 0.03 | 0 (0 / 0) | – | 0.0 / 60.0 | 12 | 0 |
| pbo_eubo | 3 (0,1,2) | 3.42 ± 0.84 | 4.26 | 4.28 ± 1.18 | 3.42 ± 0.84 | 0/3 | 0.22 | 3.42 ± 0.84 (3) | 0.73 ± 0.07 | 0.73 ± 0.07 | 0 (0 / 0) | – | 0.0 / 60.0 | 40 | 0 |
| pbo_v2_beta1_feasoracle | 2 (0,1) missing [2] | 0.53 ± 0.18 | 0.53 | 14.88 ± 0.52 | 0.53 ± 0.18 | 0/2 | 0.00 | 0.53 ± 0.18 (2) | 0.00 ± 0.00 | 0.00 ± 0.00 | 0 (0 / 0) | – | 0.0 / 60.0 | 8 | 0 |

| comparison (regret / s, paired by seed; negative = first better) | mean diff ± SE | diff / SE | first better in | seeds |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − pbo_v2_beta1 | 0.77 ± nan | nan | 0/1 | 0 |
| ours_v2_beta1 − pbo_eubo | 0.60 ± 1.44 | 0.4 | 1/2 | 0,2 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 2.93 ± 0.26 | 11.4 | 0/2 | 0,2 |
| ours_v2_beta1 − pbo_v2_beta1_feasoracle | 2.71 ± nan | nan | 0/1 | 0 |
| pbo_v2_beta1_feasoracle − pbo_v2_beta1 | -3.07 ± 1.13 | -2.7 | 2/2 | 0,1 |
| sim_design_composite_v2_beta1 − pbo_v2_beta1 | -3.48 ± 1.06 | -3.3 | 2/2 | 0,1 |

### CRE32, a = bump[0, 1, 2, 3], λ = 1, human = penalised, budget 60, scored at 40

feasible fraction 2.58 %; s = 0.02417; Δ = 5.1 s; references in s: BOPE floor 6.1, best feasible corner none, best of 60 random feasible 3.1, best of 120 random (U_c) 7.7; code ['f342bcc4fff98905']

| method | seeds | regret / s (mean ± SE) | median | @20 | @40 | infeasible rec. (final) | infeasible rec. (all checkpoints) | feasible-regret / s (n feasible) | design duels with an infeasible design | all comparisons with an infeasible design | N_S (search / incumbent) | simulations feasible | N_O / N_D | wall s | fits failed |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 2 (0,1) missing [2] | 0.30 ± 0.14 | 0.30 | 1.62 ± 0.61 | 0.30 ± 0.14 | 0/2 | 0.00 | 0.30 ± 0.14 (2) | 0.00 ± 0.00 | 0.00 ± 0.00 | 44 (0 / 30) | 0.33 | 1.0 / 59.0 | 309 | 0 |
| sim_design_composite_v2_beta1 | 2 (0,1) missing [2] | 0.59 ± 0.43 | 0.59 | 1.05 ± 0.05 | 0.59 ± 0.43 | 0/2 | 0.00 | 0.59 ± 0.43 (2) | 0.00 ± 0.00 | 0.00 ± 0.00 | 44 (0 / 30) | 0.30 | 0.0 / 60.0 | 231 | 0 |
| pbo_v2_beta1 | 3 (0,1,2) | 4.21 ± 2.60 | 3.17 | 11.48 ± 0.82 | 4.21 ± 2.60 | 1/3 | 0.56 | 1.75 ± 1.42 (2) | 0.88 ± 0.04 | 0.88 ± 0.04 | 0 (0 / 0) | – | 0.0 / 60.0 | 8 | 0 |
| pbo_eubo | 2 (0,1) missing [2] | 5.75 ± 1.94 | 5.75 | 4.63 ± 0.45 | 5.75 ± 1.94 | 1/2 | 0.46 | 3.81 ± nan (1) | 0.88 ± 0.09 | 0.88 ± 0.09 | 0 (0 / 0) | – | 0.0 / 60.0 | 51 | 0 |
| pbo_v2_beta1_feasoracle | 2 (0,2) missing [1] | 1.02 ± 0.40 | 1.02 | 1.59 ± 0.24 | 1.02 ± 0.40 | 0/2 | 0.00 | 1.02 ± 0.40 (2) | 0.00 ± 0.00 | 0.00 ± 0.00 | 0 (0 / 0) | – | 0.0 / 60.0 | 9 | 0 |

| comparison (regret / s, paired by seed; negative = first better) | mean diff ± SE | diff / SE | first better in | seeds |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − pbo_v2_beta1 | -4.44 ± 4.27 | -1.0 | 2/2 | 0,1 |
| ours_v2_beta1 − pbo_eubo | -5.46 ± 1.80 | -3.0 | 2/2 | 0,1 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | -0.29 ± 0.29 | -1.0 | 1/2 | 0,1 |
| ours_v2_beta1 − pbo_v2_beta1_feasoracle | -0.18 ± nan | nan | 1/1 | 0 |
| pbo_v2_beta1_feasoracle − pbo_v2_beta1 | -5.14 ± 3.39 | -1.5 | 2/2 | 0,2 |
| sim_design_composite_v2_beta1 − pbo_v2_beta1 | -4.15 ± 3.98 | -1.0 | 2/2 | 0,1 |

### CRE24, a = bump[0, 1, 2, 3], λ = 2, human = penalised, budget 60, scored at 40

feasible fraction 0.42 %; s = 0.02384; Δ = 35.3 s; references in s: BOPE floor 6.8, best feasible corner 13.9, best of 60 random feasible 4.9, best of 120 random (U_c) 22.8; code ['f342bcc4fff98905']

| method | seeds | regret / s (mean ± SE) | median | @20 | @40 | infeasible rec. (final) | infeasible rec. (all checkpoints) | feasible-regret / s (n feasible) | design duels with an infeasible design | all comparisons with an infeasible design | N_S (search / incumbent) | simulations feasible | N_O / N_D | wall s | fits failed |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 2 (0,1) missing [2] | 1.83 ± 0.55 | 1.83 | 4.10 ± 0.23 | 1.83 ± 0.55 | 0/2 | 0.00 | 1.83 ± 0.55 (2) | 0.01 ± 0.01 | 0.01 ± 0.01 | 46 (0 / 29) | 0.36 | 2.0 / 58.0 | 299 | 0 |
| sim_design_composite_v2_beta1 | 1 (0) missing [1, 2] | 1.28 ± nan | 1.28 | 6.11 ± nan | 1.28 ± nan | 0/1 | 0.00 | 1.28 ± nan (1) | 0.00 ± nan | 0.00 ± nan | 46 (0 / 30) | 0.57 | 0.0 / 60.0 | 246 | 0 |
| pbo_v2_beta1 | 2 (0,1) missing [2] | 28.51 ± 2.71 | 28.51 | 29.99 ± 0.26 | 28.51 ± 2.71 | 2/2 | 1.00 | – (0) | 1.00 ± 0.00 | 1.00 ± 0.00 | 0 (0 / 0) | – | 0.0 / 60.0 | 10 | 0 |
| pbo_eubo | 2 (0,2) missing [1] | 29.33 ± 0.97 | 29.33 | 32.99 ± 1.94 | 29.33 ± 0.97 | 2/2 | 1.00 | – (0) | 1.00 ± 0.00 | 1.00 ± 0.00 | 0 (0 / 0) | – | 0.0 / 60.0 | 46 | 0 |
| pbo_v2_beta1_feasoracle | 2 (0,1) missing [2] | 1.12 ± 0.10 | 1.12 | 2.38 ± 1.12 | 1.12 ± 0.10 | 0/2 | 0.00 | 1.12 ± 0.10 (2) | 0.00 ± 0.00 | 0.00 ± 0.00 | 0 (0 / 0) | – | 0.0 / 60.0 | 44 | 0 |

| comparison (regret / s, paired by seed; negative = first better) | mean diff ± SE | diff / SE | first better in | seeds |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − pbo_v2_beta1 | -26.69 ± 3.27 | -8.2 | 2/2 | 0,1 |
| ours_v2_beta1 − pbo_eubo | -27.09 ± nan | nan | 1/1 | 0 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | -0.01 ± nan | nan | 1/1 | 0 |
| ours_v2_beta1 − pbo_v2_beta1_feasoracle | 0.71 ± 0.66 | 1.1 | 0/2 | 0,1 |
| pbo_v2_beta1_feasoracle − pbo_v2_beta1 | -27.39 ± 2.61 | -10.5 | 2/2 | 0,1 |
| sim_design_composite_v2_beta1 − pbo_v2_beta1 | -29.94 ± nan | nan | 1/1 | 0 |
