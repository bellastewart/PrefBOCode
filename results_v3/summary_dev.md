
### CRE23, a = bump[0, 1, 2, 3], λ = 1, human = penalised, budget 60, scored at 60

feasible fraction 64.29 %; s = 0.0154; Δ = 5.0 s; references in s: BOPE floor 21.3, best feasible corner 21.9, best of 60 random feasible 1.7, best of 120 random (U_c) 1.5; code ['f342bcc4fff98905']

| method | seeds | regret / s (mean ± SE) | median | @20 | @40 | infeasible rec. (final) | infeasible rec. (all checkpoints) | feasible-regret / s (n feasible) | design duels with an infeasible design | all comparisons with an infeasible design | N_S (search / incumbent) | simulations feasible | N_O / N_D | wall s | fits failed |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 3 (0,1,2) | 0.29 ± 0.10 | 0.38 | 0.67 ± 0.20 | 0.48 ± 0.30 | 0/3 | 0.00 | 0.29 ± 0.10 (3) | 0.00 ± 0.00 | 0.00 ± 0.00 | 40 (0 / 30) | 0.64 | 2.0 / 58.0 | 124 | 0 |
| sim_design_composite_v2_beta1 | 3 (0,1,2) | 0.46 ± 0.21 | 0.59 | 2.02 ± 0.41 | 0.53 ± 0.43 | 0/3 | 0.00 | 0.46 ± 0.21 (3) | 0.00 ± 0.00 | 0.00 ± 0.00 | 31 (0 / 20) | 0.65 | 0.0 / 60.0 | 87 | 0 |
| ours_v2_beta1_noverify | 3 (0,1,2) | 0.58 ± 0.40 | 0.25 | 4.35 ± 0.64 | 1.14 ± 0.27 | 0/3 | 0.00 | 0.58 ± 0.40 (3) | 0.00 ± 0.00 | 0.00 ± 0.00 | 15 (0 / 0) | 0.67 | 4.0 / 56.0 | 72 | 0 |
| ours_v2_beta1_nocon | 3 (0,1,2) | 1.00 ± 0.48 | 0.78 | 6.82 ± 1.94 | 2.57 ± 1.97 | 0/3 | 0.00 | 1.00 ± 0.48 (3) | 0.32 ± 0.05 | 0.33 ± 0.06 | 14 (0 / 0) | 0.65 | 1.0 / 59.0 | 28 | 0 |
| pbo_v2_beta1 | 3 (0,1,2) | 1.06 ± 0.27 | 0.96 | 13.02 ± 1.70 | 4.69 ± 0.95 | 0/3 | 0.08 | 1.06 ± 0.27 (3) | 0.36 ± 0.03 | 0.36 ± 0.03 | 0 (0 / 0) | – | 0.0 / 60.0 | 10 | 0 |
| pbo_eubo | 3 (0,1,2) | 1.14 ± 0.67 | 0.85 | 2.40 ± 0.78 | 1.27 ± 0.59 | 0/3 | 0.06 | 1.14 ± 0.67 (3) | 0.24 ± 0.04 | 0.24 ± 0.04 | 0 (0 / 0) | – | 0.0 / 60.0 | 40 | 0 |
| pbo_v2_beta1_feasoracle | 3 (0,1,2) | 0.40 ± 0.28 | 0.17 | 5.37 ± 2.47 | 0.72 ± 0.24 | 0/3 | 0.00 | 0.40 ± 0.28 (3) | 0.00 ± 0.00 | 0.00 ± 0.00 | 0 (0 / 0) | – | 0.0 / 60.0 | 9 | 0 |
| oracle | 1 (0) missing [1, 2] | 0.01 ± nan | 0.01 | 0.11 ± nan | 0.01 ± nan | 0/1 | 0.00 | 0.01 ± nan (1) | – | – | 70 (0 / 0) | 0.93 | 0.0 / 0.0 | 103 | 0 |

| comparison (regret / s, paired by seed; negative = first better) | mean diff ± SE | diff / SE | first better in | seeds |
| --- | --- | --- | --- | --- |
| ours_v2_beta1 − pbo_v2_beta1 | -0.77 ± 0.28 | -2.8 | 3/3 | 0,1,2 |
| ours_v2_beta1 − pbo_eubo | -0.85 ± 0.59 | -1.5 | 3/3 | 0,1,2 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | -0.17 ± 0.28 | -0.6 | 2/3 | 0,1,2 |
| ours_v2_beta1 − pbo_v2_beta1_feasoracle | -0.11 ± 0.27 | -0.4 | 2/3 | 0,1,2 |
| pbo_v2_beta1_feasoracle − pbo_v2_beta1 | -0.67 ± 0.06 | -10.7 | 3/3 | 0,1,2 |
| sim_design_composite_v2_beta1 − pbo_v2_beta1 | -0.61 ± 0.46 | -1.3 | 3/3 | 0,1,2 |
| ours_v2_beta1 − ours_v2_beta1_noverify | -0.29 ± 0.36 | -0.8 | 2/3 | 0,1,2 |
| ours_v2_beta1 − ours_v2_beta1_nocon | -0.70 ± 0.48 | -1.5 | 2/3 | 0,1,2 |
