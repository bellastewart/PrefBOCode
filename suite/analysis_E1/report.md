# Suite analysis of /pscratch/sd/i/istewart/prefbo_runs/v2_E1_confirm

480 usable logs, 0 `.failed` records. Regrets in units of the noise scale s; checkpoint grid every 10 comparisons. Definitions: see the docstring of `suite/analyze.py` and notes/18.

## 1. Per task and method

### RE33 chebyshev a=bump[0,1,2,3] λ=0 (budget 60)

d = 4, m = 2, s = 0.02696, cost of ignoring a = 0.0 s, best corner = 0.0 s

| method | seeds | N_S / N_O / N_D | R20 | R40 | R60 | AUC | N₁ median (censored) | N₃ median (censored) | N₃ sustained (censored) | limit stops (runs) | self-duels | wall s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 40.0 / 60.0 / 0.0 | 0.25 ± 0.21 | 0.04 ± 0.04 | 0.04 ± 0.04 | 0.18 ± 0.08 | 10 (0/20) | 10 (0/20) | 10 (0/20) | 1 (1) | 0 | 93 |
| oracle | 20 | 70.0 / 0.0 / 0.0 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 10 (0/20) | 10 (0/20) | 10 (0/20) | 0 (0) | 0 | 20 |
| ours_v2_beta1 | 20 | 31.1 / 1.9 / 58.0 | 1.39 ± 0.22 | 0.06 ± 0.03 | 0.10 ± 0.04 | 0.86 ± 0.07 | 30 (0/20) | 15 (0/20) | 15 (0/20) | 0 (0) | 3 | 22 |
| pbo_eubo | 20 | 0.0 / 0.0 / 60.0 | 0.61 ± 0.24 | 0.24 ± 0.09 | 0.14 ± 0.06 | 0.48 ± 0.12 | 15 (0/20) | 10 (0/20) | 10 (0/20) | 0 (0) | 0 | 19 |
| pbo_v2_beta1 | 20 | 0.0 / 0.0 / 60.0 | 0.78 ± 0.21 | 0.09 ± 0.04 | 0.04 ± 0.03 | 0.74 ± 0.07 | 20 (0/20) | 20 (0/20) | 20 (0/20) | 0 (0) | 77 | 5 |
| sim_design_composite_v2_beta1 | 20 | 33.4 / 0.0 / 60.0 | 1.27 ± 0.22 | 0.10 ± 0.04 | 0.04 ± 0.02 | 0.81 ± 0.06 | 25 (0/20) | 20 (0/20) | 20 (0/20) | 0 (0) | 8 | 23 |

### RE33 chebyshev a=bump[0,1,2,3] λ=1 (budget 60)

d = 4, m = 2, s = 0.02696, cost of ignoring a = 11.9 s, best corner = 11.9 s

| method | seeds | N_S / N_O / N_D | R20 | R40 | R60 | AUC | N₁ median (censored) | N₃ median (censored) | N₃ sustained (censored) | limit stops (runs) | self-duels | wall s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 40.0 / 60.0 / 0.0 | 11.61 ± 0.15 | 11.71 ± 0.16 | 11.71 ± 0.16 | 9.85 ± 0.07 | >60 (20/20) ⚑ | >60 (20/20) ⚑ | >60 (20/20) | 1 (1) | 0 | 95 |
| oracle | 20 | 70.0 / 0.0 / 0.0 | 0.03 ± 0.01 | 0.01 ± 0.00 | 0.01 ± 0.00 | 0.03 ± 0.01 | 10 (0/20) | 10 (0/20) | 10 (0/20) | 0 (0) | 0 | 21 |
| ours_v2_beta1 | 20 | 15.2 / 2.1 / 57.9 | 3.11 ± 0.32 | 1.11 ± 0.23 | 0.49 ± 0.13 | 2.06 ± 0.12 | 40 (3/20) | 20 (0/20) | 30 (0/20) | 0 (0) | 0 | 17 |
| pbo_eubo | 20 | 0.0 / 0.0 / 60.0 | 1.89 ± 0.26 | 1.26 ± 0.23 | 1.18 ± 0.21 | 1.70 ± 0.22 | 30 (5/20) | 10 (0/20) | 15 (1/20) | 0 (0) | 0 | 27 |
| pbo_v2_beta1 | 20 | 0.0 / 0.0 / 60.0 | 4.33 ± 0.73 | 1.77 ± 0.50 | 0.70 ± 0.22 | 2.50 ± 0.27 | 40 (2/20) | 20 (1/20) | 30 (2/20) | 0 (0) | 0 | 6 |
| sim_design_composite_v2_beta1 | 20 | 13.9 / 0.0 / 60.0 | 3.38 ± 0.38 | 0.82 ± 0.19 | 0.40 ± 0.09 | 1.83 ± 0.11 | 40 (1/20) | 20 (0/20) | 30 (0/20) | 0 (0) | 0 | 17 |

### RE37 chebyshev a=bump[0,1,2,3] λ=0 (budget 60)

d = 4, m = 2, s = 0.01644, cost of ignoring a = 0.0 s, best corner = 1.8 s

| method | seeds | N_S / N_O / N_D | R20 | R40 | R60 | AUC | N₁ median (censored) | N₃ median (censored) | N₃ sustained (censored) | limit stops (runs) | self-duels | wall s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 40.0 / 60.0 / 0.0 | 0.18 ± 0.04 | 0.10 ± 0.02 | 0.09 ± 0.02 | 0.22 ± 0.03 | 10 (0/20) | 10 (0/20) | 10 (0/20) | 0 (0) | 0 | 132 |
| oracle | 20 | 70.0 / 0.0 / 0.0 | 0.05 ± 0.01 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.09 ± 0.02 | 10 (0/20) | 10 (0/20) | 10 (0/20) | 0 (0) | 0 | 24 |
| ours_v2_beta1 | 20 | 23.3 / 1.9 / 58.1 | 0.53 ± 0.10 | 0.32 ± 0.07 | 0.21 ± 0.04 | 0.57 ± 0.04 | 20 (0/20) | 10 (0/20) | 10 (0/20) | 0 (0) | 0 | 19 |
| pbo_eubo | 20 | 0.0 / 0.0 / 60.0 | 0.69 ± 0.16 | 0.49 ± 0.13 | 0.43 ± 0.10 | 0.82 ± 0.13 | 20 (0/20) | 10 (0/20) | 10 (0/20) | 0 (0) | 0 | 22 |
| pbo_v2_beta1 | 20 | 0.0 / 0.0 / 60.0 | 1.54 ± 0.23 | 0.88 ± 0.14 | 0.44 ± 0.10 | 1.12 ± 0.09 | 25 (0/20) | 10 (0/20) | 10 (0/20) | 0 (0) | 0 | 5 |
| sim_design_composite_v2_beta1 | 20 | 22.8 / 0.0 / 60.0 | 0.82 ± 0.15 | 0.29 ± 0.07 | 0.23 ± 0.06 | 0.62 ± 0.06 | 20 (1/20) | 10 (0/20) | 10 (0/20) | 0 (0) | 0 | 19 |

### RE37 chebyshev a=bump[0,1,2,3] λ=1 (budget 60)

d = 4, m = 2, s = 0.01644, cost of ignoring a = 9.0 s, best corner = 8.5 s

| method | seeds | N_S / N_O / N_D | R20 | R40 | R60 | AUC | N₁ median (censored) | N₃ median (censored) | N₃ sustained (censored) | limit stops (runs) | self-duels | wall s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 20 | 40.0 / 60.0 / 0.0 | 8.76 ± 0.37 | 9.07 ± 0.09 | 9.03 ± 0.09 | 8.41 ± 0.17 | >60 (19/20) ⚑ | >60 (13/20) ⚑ | >60 (20/20) | 0 (0) | 0 | 134 |
| oracle | 20 | 70.0 / 0.0 / 0.0 | 0.11 ± 0.10 | 0.01 ± 0.00 | 0.00 ± 0.00 | 0.08 ± 0.03 | 10 (0/20) | 10 (0/20) | 10 (0/20) | 0 (0) | 0 | 21 |
| ours_v2_beta1 | 20 | 18.2 / 2.2 / 57.8 | 1.97 ± 0.24 | 0.50 ± 0.14 | 0.20 ± 0.04 | 1.13 ± 0.11 | 30 (0/20) | 10 (0/20) | 15 (0/20) | 0 (0) | 0 | 17 |
| pbo_eubo | 20 | 0.0 / 0.0 / 60.0 | 2.20 ± 0.31 | 1.18 ± 0.28 | 0.93 ± 0.27 | 1.75 ± 0.24 | 35 (5/20) | 20 (2/20) | 20 (2/20) | 0 (0) | 0 | 25 |
| pbo_v2_beta1 | 20 | 0.0 / 0.0 / 60.0 | 3.38 ± 0.42 | 0.85 ± 0.18 | 0.30 ± 0.09 | 1.73 ± 0.14 | 40 (1/20) | 20 (0/20) | 25 (0/20) | 0 (0) | 0 | 6 |
| sim_design_composite_v2_beta1 | 20 | 18.8 / 0.0 / 60.0 | 2.25 ± 0.28 | 0.66 ± 0.17 | 0.37 ± 0.14 | 1.18 ± 0.10 | 30 (1/20) | 10 (0/20) | 20 (0/20) | 0 (0) | 0 | 17 |

⚑ = at least half of the seeds censored (median is ">budget"). ⚠ = seed set smaller than expected or unequal within the task.

## 2. Paired differences per task (A − B on equal seeds; negative = A better / A needs fewer comparisons)

### ours_v2_beta1 − bope

| task | m | d | seeds | Rfinal | AUC | R20 | R40 | R60 | N₃: A earlier / tie / later | N₃ medians A vs B | N₁: A earlier / tie / later | N₁ medians A vs B |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33 chebyshev a=bump[0,1,2,3] λ=0 (budget 60) | 2 | 4 | 20 | 0.06 ± 0.05 [1/20] | 0.68 ± 0.12 [1/20] | 1.15 ± 0.35 [1/20] | 0.02 ± 0.05 [1/20] | 0.06 ± 0.05 [1/20] | 1 / 9 / 10 | 15 (0 cens.) vs 10 (0 cens.) | 1 / 1 / 18 | 30 (0 cens.) vs 10 (0 cens.) |
| RE33 chebyshev a=bump[0,1,2,3] λ=1 (budget 60) | 2 | 4 | 20 | -11.22 ± 0.18 [20/20] | -7.79 ± 0.16 [20/20] | -8.49 ± 0.35 [20/20] | -10.60 ± 0.24 [20/20] | -11.22 ± 0.18 [20/20] | 20 / 0 / 0 | 20 (0 cens.) vs >60 (20 cens.) | 17 / 3 / 0 | 40 (3 cens.) vs >60 (20 cens.) |
| RE37 chebyshev a=bump[0,1,2,3] λ=0 (budget 60) | 2 | 4 | 20 | 0.11 ± 0.05 [9/20] | 0.35 ± 0.04 [1/20] | 0.34 ± 0.12 [6/20] | 0.22 ± 0.07 [5/20] | 0.11 ± 0.05 [9/20] | 0 / 17 / 3 | 10 (0 cens.) vs 10 (0 cens.) | 1 / 10 / 9 | 20 (0 cens.) vs 10 (0 cens.) |
| RE37 chebyshev a=bump[0,1,2,3] λ=1 (budget 60) | 2 | 4 | 20 | -8.82 ± 0.09 [20/20] | -7.27 ± 0.13 [20/20] | -6.79 ± 0.40 [20/20] | -8.57 ± 0.15 [20/20] | -8.82 ± 0.09 [20/20] | 13 / 7 / 0 | 10 (0 cens.) vs >60 (13 cens.) | 19 / 0 / 1 | 30 (0 cens.) vs >60 (19 cens.) |

### ours_v2_beta1 − pbo_v2_beta1

| task | m | d | seeds | Rfinal | AUC | R20 | R40 | R60 | N₃: A earlier / tie / later | N₃ medians A vs B | N₁: A earlier / tie / later | N₁ medians A vs B |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33 chebyshev a=bump[0,1,2,3] λ=0 (budget 60) | 2 | 4 | 20 | 0.06 ± 0.04 [3/20] | 0.12 ± 0.10 [8/20] | 0.61 ± 0.33 [7/20] | -0.02 ± 0.05 [5/20] | 0.06 ± 0.04 [3/20] | 6 / 11 / 3 | 15 (0 cens.) vs 20 (0 cens.) | 4 / 7 / 9 | 30 (0 cens.) vs 20 (0 cens.) |
| RE33 chebyshev a=bump[0,1,2,3] λ=1 (budget 60) | 2 | 4 | 20 | -0.21 ± 0.21 [13/20] | -0.44 ± 0.31 [11/20] | -1.22 ± 0.85 [12/20] | -0.66 ± 0.47 [13/20] | -0.21 ± 0.21 [13/20] | 6 / 6 / 8 | 20 (0 cens.) vs 20 (1 cens.) | 7 / 5 / 8 | 40 (3 cens.) vs 40 (2 cens.) |
| RE37 chebyshev a=bump[0,1,2,3] λ=0 (budget 60) | 2 | 4 | 20 | -0.24 ± 0.11 [14/20] | -0.55 ± 0.10 [18/20] | -1.01 ± 0.26 [15/20] | -0.56 ± 0.15 [15/20] | -0.24 ± 0.11 [14/20] | 4 / 14 / 2 | 10 (0 cens.) vs 10 (0 cens.) | 11 / 5 / 4 | 20 (0 cens.) vs 25 (0 cens.) |
| RE37 chebyshev a=bump[0,1,2,3] λ=1 (budget 60) | 2 | 4 | 20 | -0.10 ± 0.09 [10/20] | -0.60 ± 0.16 [16/20] | -1.41 ± 0.49 [13/20] | -0.35 ± 0.26 [13/20] | -0.10 ± 0.09 [10/20] | 11 / 8 / 1 | 10 (0 cens.) vs 20 (0 cens.) | 14 / 3 / 3 | 30 (0 cens.) vs 40 (1 cens.) |

### ours_v2_beta1 − pbo_eubo

| task | m | d | seeds | Rfinal | AUC | R20 | R40 | R60 | N₃: A earlier / tie / later | N₃ medians A vs B | N₁: A earlier / tie / later | N₁ medians A vs B |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33 chebyshev a=bump[0,1,2,3] λ=0 (budget 60) | 2 | 4 | 20 | -0.03 ± 0.08 [5/20] | 0.38 ± 0.14 [4/20] | 0.78 ± 0.31 [4/20] | -0.18 ± 0.09 [6/20] | -0.03 ± 0.08 [5/20] | 1 / 11 / 8 | 15 (0 cens.) vs 10 (0 cens.) | 2 / 4 / 14 | 30 (0 cens.) vs 15 (0 cens.) |
| RE33 chebyshev a=bump[0,1,2,3] λ=1 (budget 60) | 2 | 4 | 20 | -0.69 ± 0.26 [15/20] | 0.36 ± 0.29 [6/20] | 1.22 ± 0.53 [6/20] | -0.15 ± 0.33 [11/20] | -0.69 ± 0.26 [15/20] | 4 / 5 / 11 | 20 (0 cens.) vs 10 (0 cens.) | 4 / 2 / 14 | 40 (3 cens.) vs 30 (5 cens.) |
| RE37 chebyshev a=bump[0,1,2,3] λ=0 (budget 60) | 2 | 4 | 20 | -0.23 ± 0.12 [13/20] | -0.26 ± 0.14 [12/20] | -0.16 ± 0.17 [9/20] | -0.16 ± 0.14 [9/20] | -0.23 ± 0.12 [13/20] | 3 / 15 / 2 | 10 (0 cens.) vs 10 (0 cens.) | 6 / 8 / 6 | 20 (0 cens.) vs 20 (0 cens.) |
| RE37 chebyshev a=bump[0,1,2,3] λ=1 (budget 60) | 2 | 4 | 20 | -0.73 ± 0.26 [15/20] | -0.62 ± 0.28 [12/20] | -0.22 ± 0.41 [13/20] | -0.68 ± 0.31 [14/20] | -0.73 ± 0.26 [15/20] | 9 / 8 / 3 | 10 (0 cens.) vs 20 (2 cens.) | 9 / 1 / 10 | 30 (0 cens.) vs 35 (5 cens.) |

### ours_v2_beta1 − sim_design_composite_v2_beta1

| task | m | d | seeds | Rfinal | AUC | R20 | R40 | R60 | N₃: A earlier / tie / later | N₃ medians A vs B | N₁: A earlier / tie / later | N₁ medians A vs B |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33 chebyshev a=bump[0,1,2,3] λ=0 (budget 60) | 2 | 4 | 20 | 0.07 ± 0.04 [2/20] | 0.05 ± 0.10 [8/20] | 0.12 ± 0.27 [7/20] | -0.04 ± 0.05 [6/20] | 0.07 ± 0.04 [2/20] | 4 / 13 / 3 | 15 (0 cens.) vs 20 (0 cens.) | 3 / 11 / 6 | 30 (0 cens.) vs 25 (0 cens.) |
| RE33 chebyshev a=bump[0,1,2,3] λ=1 (budget 60) | 2 | 4 | 20 | 0.09 ± 0.14 [9/20] | 0.23 ± 0.13 [5/20] | -0.27 ± 0.39 [9/20] | 0.29 ± 0.29 [9/20] | 0.09 ± 0.14 [9/20] | 5 / 10 / 5 | 20 (0 cens.) vs 20 (0 cens.) | 6 / 7 / 7 | 40 (3 cens.) vs 40 (1 cens.) |
| RE37 chebyshev a=bump[0,1,2,3] λ=0 (budget 60) | 2 | 4 | 20 | -0.02 ± 0.08 [8/20] | -0.05 ± 0.06 [10/20] | -0.29 ± 0.20 [10/20] | 0.03 ± 0.10 [6/20] | -0.02 ± 0.08 [8/20] | 0 / 19 / 1 | 10 (0 cens.) vs 10 (0 cens.) | 4 / 12 / 4 | 20 (0 cens.) vs 20 (1 cens.) |
| RE37 chebyshev a=bump[0,1,2,3] λ=1 (budget 60) | 2 | 4 | 20 | -0.16 ± 0.14 [8/20] | -0.04 ± 0.14 [7/20] | -0.28 ± 0.29 [8/20] | -0.16 ± 0.19 [11/20] | -0.16 ± 0.14 [8/20] | 2 / 15 / 3 | 10 (0 cens.) vs 10 (0 cens.) | 7 / 5 / 8 | 30 (0 cens.) vs 30 (1 cens.) |

### sim_design_composite_v2_beta1 − pbo_v2_beta1

| task | m | d | seeds | Rfinal | AUC | R20 | R40 | R60 | N₃: A earlier / tie / later | N₃ medians A vs B | N₁: A earlier / tie / later | N₁ medians A vs B |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33 chebyshev a=bump[0,1,2,3] λ=0 (budget 60) | 2 | 4 | 20 | -0.01 ± 0.03 [3/20] | 0.07 ± 0.08 [10/20] | 0.49 ± 0.28 [7/20] | 0.02 ± 0.06 [6/20] | -0.01 ± 0.03 [3/20] | 6 / 10 / 4 | 20 (0 cens.) vs 20 (0 cens.) | 3 / 11 / 6 | 25 (0 cens.) vs 20 (0 cens.) |
| RE33 chebyshev a=bump[0,1,2,3] λ=1 (budget 60) | 2 | 4 | 20 | -0.30 ± 0.25 [13/20] | -0.67 ± 0.29 [14/20] | -0.94 ± 0.90 [12/20] | -0.96 ± 0.56 [15/20] | -0.30 ± 0.25 [13/20] | 7 / 8 / 5 | 20 (0 cens.) vs 20 (1 cens.) | 10 / 2 / 8 | 40 (1 cens.) vs 40 (2 cens.) |
| RE37 chebyshev a=bump[0,1,2,3] λ=0 (budget 60) | 2 | 4 | 20 | -0.22 ± 0.12 [12/20] | -0.50 ± 0.09 [18/20] | -0.72 ± 0.24 [15/20] | -0.59 ± 0.14 [16/20] | -0.22 ± 0.12 [12/20] | 4 / 15 / 1 | 10 (0 cens.) vs 10 (0 cens.) | 11 / 6 / 3 | 20 (1 cens.) vs 25 (0 cens.) |
| RE37 chebyshev a=bump[0,1,2,3] λ=1 (budget 60) | 2 | 4 | 20 | 0.06 ± 0.17 [9/20] | -0.56 ± 0.17 [16/20] | -1.13 ± 0.47 [13/20] | -0.19 ± 0.27 [13/20] | 0.06 ± 0.17 [9/20] | 11 / 7 / 2 | 10 (0 cens.) vs 20 (0 cens.) | 14 / 3 / 3 | 30 (1 cens.) vs 40 (1 cens.) |

### bope − pbo_v2_beta1

| task | m | d | seeds | Rfinal | AUC | R20 | R40 | R60 | N₃: A earlier / tie / later | N₃ medians A vs B | N₁: A earlier / tie / later | N₁ medians A vs B |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RE33 chebyshev a=bump[0,1,2,3] λ=0 (budget 60) | 2 | 4 | 20 | -0.00 ± 0.05 [4/20] | -0.56 ± 0.12 [18/20] | -0.53 ± 0.32 [16/20] | -0.05 ± 0.06 [7/20] | -0.00 ± 0.05 [4/20] | 11 / 8 / 1 | 10 (0 cens.) vs 20 (0 cens.) | 17 / 2 / 1 | 10 (0 cens.) vs 20 (0 cens.) |
| RE33 chebyshev a=bump[0,1,2,3] λ=1 (budget 60) | 2 | 4 | 20 | 11.01 ± 0.28 [0/20] | 7.35 ± 0.29 [0/20] | 7.28 ± 0.79 [1/20] | 9.94 ± 0.51 [0/20] | 11.01 ± 0.28 [0/20] | 0 / 1 / 19 | >60 (20 cens.) vs 20 (1 cens.) | 0 / 2 / 18 | >60 (20 cens.) vs 40 (2 cens.) |
| RE37 chebyshev a=bump[0,1,2,3] λ=0 (budget 60) | 2 | 4 | 20 | -0.35 ± 0.11 [14/20] | -0.90 ± 0.11 [19/20] | -1.35 ± 0.24 [17/20] | -0.78 ± 0.14 [18/20] | -0.35 ± 0.11 [14/20] | 5 / 15 / 0 | 10 (0 cens.) vs 10 (0 cens.) | 15 / 3 / 2 | 10 (0 cens.) vs 25 (0 cens.) |
| RE37 chebyshev a=bump[0,1,2,3] λ=1 (budget 60) | 2 | 4 | 20 | 8.72 ± 0.11 [0/20] | 6.68 ± 0.21 [0/20] | 5.38 ± 0.53 [1/20] | 8.22 ± 0.21 [0/20] | 8.72 ± 0.11 [0/20] | 4 / 3 / 13 | >60 (13 cens.) vs 20 (0 cens.) | 1 / 1 / 18 | >60 (19 cens.) vs 40 (1 cens.) |


## 3. Cross-task summaries (unit = problem; exact two-sided Wilcoxon signed-rank; native-d tasks only)

Per-task value = mean paired difference (or difference of median comparisons-to-target, censored medians set to budget + grid step). Problem value = mean over the problem's tasks. A group of tasks is summarised only if all its tasks have the same budget.

| comparison | metric | tasks | problems | mean over problems | 95 % t-interval | problems A better | Wilcoxon p (problems) | sign-test p | Wilcoxon p over tasks (sensitivity) | without RE37/RE33: problems A better, Wilcoxon p |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 − bope | Rfinal | 4 | 2 | -4.97 | [-12.74, 2.81] | 2/2 | 0.5000 | 0.5000 | 0.6250 (2/4 tasks) | 0/0, – |
| ours_v2_beta1 − bope | AUC | 4 | 2 | -3.51 | [-4.11, -2.91] | 2/2 | 0.5000 | 0.5000 | 0.6250 (2/4 tasks) | 0/0, – |
| ours_v2_beta1 − bope | N1_median | 4 | 2 | -10.00 | [-73.53, 53.53] | 2/2 | 0.5000 | 0.5000 | 0.6250 (2/4 tasks) | 0/0, – |
| ours_v2_beta1 − bope | N3_median | 4 | 2 | -26.25 | [-73.90, 21.40] | 2/2 | 0.5000 | 0.5000 | 0.5000 (2/4 tasks) | 0/0, – |
| ours_v2_beta1 − pbo_v2_beta1 | Rfinal | 4 | 2 | -0.12 | [-0.74, 0.49] | 2/2 | 0.5000 | 0.5000 | 0.2500 (3/4 tasks) | 0/0, – |
| ours_v2_beta1 − pbo_v2_beta1 | AUC | 4 | 2 | -0.37 | [-3.00, 2.26] | 2/2 | 0.5000 | 0.5000 | 0.2500 (3/4 tasks) | 0/0, – |
| ours_v2_beta1 − pbo_v2_beta1 | N1_median | 4 | 2 | -1.25 | [-80.66, 78.16] | 1/2 | 1.0000 | 1.0000 | 1.0000 (2/4 tasks) | 0/0, – |
| ours_v2_beta1 − pbo_v2_beta1 | N3_median | 4 | 2 | -3.75 | [-19.63, 12.13] | 2/2 | 0.5000 | 0.5000 | 0.5000 (2/4 tasks) | 0/0, – |
| ours_v2_beta1 − pbo_eubo | Rfinal | 4 | 2 | -0.42 | [-1.17, 0.32] | 2/2 | 0.5000 | 0.5000 | 0.1250 (4/4 tasks) | 0/0, – |
| ours_v2_beta1 − pbo_eubo | AUC | 4 | 2 | -0.03 | [-5.15, 5.09] | 1/2 | 1.0000 | 1.0000 | 1.0000 (2/4 tasks) | 0/0, – |
| ours_v2_beta1 − pbo_eubo | N1_median | 4 | 2 | 5.00 | [-90.30, 100.30] | 1/2 | 1.0000 | 1.0000 | 0.5000 (1/4 tasks) | 0/0, – |
| ours_v2_beta1 − pbo_eubo | N3_median | 4 | 2 | 1.25 | [-78.16, 80.66] | 1/2 | 1.0000 | 1.0000 | 1.0000 (1/4 tasks) | 0/0, – |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | Rfinal | 4 | 2 | -0.01 | [-1.10, 1.09] | 1/2 | 1.0000 | 1.0000 | 1.0000 (2/4 tasks) | 0/0, – |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | AUC | 4 | 2 | 0.05 | [-1.14, 1.24] | 1/2 | 1.0000 | 1.0000 | 0.8750 (2/4 tasks) | 0/0, – |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | N1_median | 4 | 2 | 1.25 | [-14.63, 17.13] | 0/2 | 1.0000 | 1.0000 | 1.0000 (0/4 tasks) | 0/0, – |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | N3_median | 4 | 2 | -1.25 | [-17.13, 14.63] | 1/2 | 1.0000 | 1.0000 | 1.0000 (1/4 tasks) | 0/0, – |
| sim_design_composite_v2_beta1 − pbo_v2_beta1 | Rfinal | 4 | 2 | -0.11 | [-0.59, 0.36] | 2/2 | 0.5000 | 0.5000 | 0.3750 (3/4 tasks) | 0/0, – |
| sim_design_composite_v2_beta1 − pbo_v2_beta1 | AUC | 4 | 2 | -0.41 | [-1.85, 1.02] | 2/2 | 0.5000 | 0.5000 | 0.2500 (3/4 tasks) | 0/0, – |
| sim_design_composite_v2_beta1 − pbo_v2_beta1 | N1_median | 4 | 2 | -2.50 | [-66.03, 61.03] | 1/2 | 1.0000 | 1.0000 | 0.7500 (2/4 tasks) | 0/0, – |
| sim_design_composite_v2_beta1 − pbo_v2_beta1 | N3_median | 4 | 2 | -2.50 | [-34.27, 29.27] | 1/2 | 1.0000 | 1.0000 | 1.0000 (1/4 tasks) | 0/0, – |
| bope − pbo_v2_beta1 | Rfinal | 4 | 2 | 4.85 | [-3.54, 13.23] | 0/2 | 0.5000 | 0.5000 | 0.6250 (2/4 tasks) | 0/0, – |
| bope − pbo_v2_beta1 | AUC | 4 | 2 | 3.14 | [-0.09, 6.37] | 0/2 | 0.5000 | 0.5000 | 0.6250 (2/4 tasks) | 0/0, – |
| bope − pbo_v2_beta1 | N1_median | 4 | 2 | 8.75 | [-7.13, 24.63] | 0/2 | 0.5000 | 0.5000 | 0.5000 (2/4 tasks) | 0/0, – |
| bope − pbo_v2_beta1 | N3_median | 4 | 2 | 22.50 | [-9.27, 54.27] | 0/2 | 0.5000 | 0.5000 | 0.5000 (1/4 tasks) | 0/0, – |

**Confirmatory family of the breadth block (Holm over 2 tests, α = 0.05):** T1 (P1): raw p = 0.5000, Holm p = 1.0000 → not significant; T2 (P2): raw p = 0.5000, Holm p = 1.0000 → not significant

With fewer than 6 problems the exact test cannot reach p ≤ 0.05 after correction (smallest two-sided p with n problems is 2/2ⁿ); such a table is descriptive.


**P1 counts:** tasks with BOPE − ours < 3 s at the final checkpoint: 2/4; tasks where ours does not beat BOPE by 2 SE: 2/4 (P1 refuted if either exceeds 20 % of tasks, or T1 fails).

## 4. Stratified by the number of measured outcomes m (per-task mean paired differences; descriptive)

| m | problems | tasks | ours − PBO v2, AUC (mean over tasks; tasks ours better) | ours − PBO v2, Rfinal | ours − PBO v2, N₃ median diff | ours − PBO-EUBO, AUC | ours − BOPE, Rfinal |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | RE33, RE37 | 4 | -0.37 (3/4) | -0.12 (3/4) | -3.75 (2/4) | -0.03 (2/4) | -4.97 (2/4) |

## 6. Health flags

- code versions: {'584c521550c7dbea': 480}
- runs with optimiser starts stopped at the iteration limit: 2 of 480; self-duels in total: 88
- no seed-set, duplicate, failure, version or regret flags
