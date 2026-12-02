logs: ../results/pilot_re37; 90 runs; noise scale s = 0.00843; std(g∘h) = 0.0766

### λ = 0  (u_opt = -0.18999)

| Method | seeds | N_S / N_O / N_D | regret @20 | regret @40 | final regret @60 (mean ± SE) | median | final regret / s | min over seeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ours_joint | 5 (0–4) | 40 / 30 / 30 | 0.0035 ± 0.0015 | 0.0022 ± 0.0012 | 0.0022 ± 0.0006 | 0.0023 | 0.3 | 0.0005 |
| ours_joint_interleaved | 5 (0–4) | 40 / 30 / 30 | 0.0094 ± 0.0030 | 0.0056 ± 0.0018 | 0.0047 ± 0.0015 | 0.0059 | 0.6 | 0.0007 |
| ours_two_phase | 5 (0–4) | 40 / 30 / 30 | 0.0035 ± 0.0022 | 0.0020 ± 0.0010 | 0.0021 ± 0.0010 | 0.0013 | 0.2 | 0.0003 |
| ours_two_phase_fixedhp | 5 (0–4) | 40 / 30 / 30 | 0.0035 ± 0.0022 | 0.0060 ± 0.0021 | 0.0036 ± 0.0013 | 0.0050 | 0.4 | 0.0004 |
| sim_design_composite | 5 (0–4) | 40 / 0 / 60 | 0.0102 ± 0.0068 | 0.0086 ± 0.0040 | 0.0062 ± 0.0024 | 0.0041 | 0.7 | 0.0003 |
| bope | 5 (0–4) | 40 / 60 / 0 | 0.0035 ± 0.0022 | 0.0016 ± 0.0010 | 0.0016 ± 0.0010 | 0.0010 | 0.2 | 0.0001 |
| pbo_eubo | 5 (0–4) | 0 / 0 / 60 | 0.0231 ± 0.0064 | 0.0219 ± 0.0070 | 0.0216 ± 0.0069 | 0.0295 | 2.6 | 0.0014 |
| separate_sum | 5 (0–4) | 40 / 30 / 30 | 0.0035 ± 0.0022 | 0.0100 ± 0.0034 | 0.0093 ± 0.0031 | 0.0069 | 1.1 | 0.0030 |
| oracle | 5 (0–4) | 70 / 0 / 0 | 0.0011 ± 0.0006 | 0.0001 ± 0.0000 | 0.0000 ± 0.0000 | 0.0000 | 0.0 | 0.0000 |

### λ = 1  (u_opt = 0.13477)

| Method | seeds | N_S / N_O / N_D | regret @20 | regret @40 | final regret @60 (mean ± SE) | median | final regret / s | min over seeds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ours_joint | 5 (0–4) | 40 / 30 / 30 | 0.1031 ± 0.0073 | 0.0454 ± 0.0176 | 0.0278 ± 0.0149 | 0.0057 | 3.3 | 0.0019 |
| ours_joint_interleaved | 5 (0–4) | 40 / 30 / 30 | 0.0230 ± 0.0093 | 0.0167 ± 0.0063 | 0.0155 ± 0.0062 | 0.0197 | 1.8 | 0.0003 |
| ours_two_phase | 5 (0–4) | 40 / 30 / 30 | 0.1405 ± 0.0379 | 0.0819 ± 0.0202 | 0.0828 ± 0.0180 | 0.0967 | 9.8 | 0.0114 |
| ours_two_phase_fixedhp | 5 (0–4) | 40 / 30 / 30 | 0.1405 ± 0.0379 | 0.0882 ± 0.0073 | 0.0760 ± 0.0084 | 0.0813 | 9.0 | 0.0454 |
| sim_design_composite | 5 (0–4) | 40 / 0 / 60 | 0.1120 ± 0.0370 | 0.0640 ± 0.0175 | 0.0609 ± 0.0172 | 0.0628 | 7.2 | 0.0027 |
| bope | 5 (0–4) | 40 / 60 / 0 | 0.1405 ± 0.0379 | 0.1010 ± 0.0019 | 0.1015 ± 0.0018 | 0.1000 | 12.0 | 0.0969 |
| pbo_eubo | 5 (0–4) | 0 / 0 / 60 | 0.0571 ± 0.0361 | 0.0222 ± 0.0060 | 0.0222 ± 0.0060 | 0.0249 | 2.6 | 0.0001 |
| separate_sum | 5 (0–4) | 40 / 30 / 30 | 0.1405 ± 0.0379 | 0.0497 ± 0.0152 | 0.0310 ± 0.0123 | 0.0301 | 3.7 | 0.0001 |
| oracle | 5 (0–4) | 70 / 0 / 0 | 0.0002 ± 0.0002 | 0.0000 ± 0.0000 | 0.0000 ± 0.0000 | 0.0000 | 0.0 | 0.0000 |

### Paired differences in final regret (same seeds; negative = first method better)

| λ | comparison | mean diff ± SE | seeds where first is better |
| --- | --- | --- | --- |
| 0 | ours_joint − bope | 0.0006 ± 0.0013 | 2/5 |
| 0 | ours_joint − pbo_eubo | -0.0194 ± 0.0070 | 4/5 |
| 0 | ours_joint − sim_design_composite | -0.0040 ± 0.0029 | 4/5 |
| 0 | ours_joint_interleaved − sim_design_composite | -0.0015 ± 0.0032 | 2/5 |
| 0 | ours_two_phase − bope | 0.0005 ± 0.0003 | 1/5 |
| 0 | ours_two_phase − pbo_eubo | -0.0195 ± 0.0070 | 5/5 |
| 0 | ours_two_phase − ours_joint | -0.0001 ± 0.0014 | 3/5 |
| 0 | ours_two_phase − separate_sum | -0.0072 ± 0.0028 | 5/5 |
| 0 | ours_two_phase_fixedhp − ours_two_phase | 0.0015 ± 0.0014 | 2/5 |
| 0 | sim_design_composite − pbo_eubo | -0.0154 ± 0.0079 | 3/5 |
| 0 | sim_design_composite − bope | 0.0046 ± 0.0018 | 0/5 |
| 1 | ours_joint − bope | -0.0737 ± 0.0146 | 5/5 |
| 1 | ours_joint − pbo_eubo | 0.0055 ± 0.0194 | 3/5 |
| 1 | ours_joint − sim_design_composite | -0.0331 ± 0.0294 | 3/5 |
| 1 | ours_joint_interleaved − sim_design_composite | -0.0454 ± 0.0200 | 4/5 |
| 1 | ours_two_phase − bope | -0.0187 ± 0.0175 | 4/5 |
| 1 | ours_two_phase − pbo_eubo | 0.0606 ± 0.0200 | 1/5 |
| 1 | ours_two_phase − ours_joint | 0.0551 ± 0.0174 | 0/5 |
| 1 | ours_two_phase − separate_sum | 0.0519 ± 0.0291 | 1/5 |
| 1 | ours_two_phase_fixedhp − ours_two_phase | -0.0068 ± 0.0240 | 4/5 |
| 1 | sim_design_composite − pbo_eubo | 0.0387 ± 0.0134 | 0/5 |
| 1 | sim_design_composite − bope | -0.0406 ± 0.0185 | 4/5 |

### Wall time per run, seconds (mean over seeds and λ; 1 torch thread, 4 runs in parallel)

| Method | runs | total | model fitting | acquisition optimisation | recommendation | other | fits not converged in 50 iters / run | fit exceptions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ours_joint | 10 | 110 (max 152) | 32 | 76 | 1.8 | 0.8 | 43.1 | 0 |
| ours_joint_interleaved | 10 | 91 (max 97) | 27 | 63 | 1.2 | 0.3 | 38.8 | 0 |
| ours_two_phase | 10 | 78 (max 92) | 17 | 59 | 1.1 | 0.3 | 19.8 | 0 |
| ours_two_phase_fixedhp | 10 | 77 (max 83) | 15 | 61 | 1.2 | 0.3 | 17.4 | 0 |
| sim_design_composite | 10 | 97 (max 129) | 26 | 69 | 1.3 | 0.4 | 39.1 | 0 |
| bope | 10 | 128 (max 156) | 25 | 101 | 1.4 | 0.4 | 45.8 | 0 |
| pbo_eubo | 10 | 19 (max 25) | 11 | 8 | 0.1 | 0.1 | 32.8 | 0 |
| separate_sum | 10 | 81 (max 90) | 20 | 60 | 1.4 | 0.3 | 25.2 | 0 |
| oracle | 10 | 20 (max 23) | 13 | 7 | 0.0 | 0.1 | 0.0 | 0 |

### Model-quality diagnostics (ground truth, 512 Sobol test designs, latent scale = utility / s, centred RMSE)

λ = 0

| Method | n_human | RMSE Û | RMSE of own ĝ(ĥ) alone as Û ("a = 0") | sd of U/s | RMSE â | RMSE of a = 0 | corr(â, a) | corr(ĝĥ, g∘h) | slope ĝĥ | corr(Û, U) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ours_joint | 20 | 6.98 | 6.98 | 9.11 | – | – | – | 0.87 | 0.24 | 0.87 |
| ours_joint | 40 | 7.00 | 7.02 | 9.11 | – | – | – | 0.87 | 0.24 | 0.87 |
| ours_joint | 60 | 7.21 | 7.28 | 9.11 | – | – | – | 0.76 | 0.21 | 0.76 |
| ours_joint_interleaved | 20 | 6.66 | 6.71 | 9.11 | – | – | – | 0.86 | 0.28 | 0.86 |
| ours_joint_interleaved | 40 | 6.67 | 6.70 | 9.11 | – | – | – | 0.86 | 0.28 | 0.86 |
| ours_joint_interleaved | 60 | 6.64 | 6.67 | 9.11 | – | – | – | 0.86 | 0.29 | 0.86 |
| ours_two_phase | 20 | 7.02 | 7.02 | 9.11 | – | – | – | 0.90 | 0.24 | 0.90 |
| ours_two_phase | 40 | 6.84 | 6.84 | 9.11 | – | – | – | 0.90 | 0.26 | 0.90 |
| ours_two_phase | 60 | 6.89 | 6.90 | 9.11 | – | – | – | 0.90 | 0.25 | 0.90 |
| ours_two_phase_fixedhp | 20 | 7.02 | 7.02 | 9.11 | – | – | – | 0.90 | 0.24 | 0.90 |
| ours_two_phase_fixedhp | 40 | 6.82 | 6.84 | 9.11 | – | – | – | 0.90 | 0.26 | 0.90 |
| ours_two_phase_fixedhp | 60 | 6.84 | 6.86 | 9.11 | – | – | – | 0.90 | 0.26 | 0.90 |
| sim_design_composite | 20 | 7.49 | 7.58 | 9.11 | – | – | – | 0.76 | 0.18 | 0.77 |
| sim_design_composite | 40 | 7.43 | 7.52 | 9.11 | – | – | – | 0.77 | 0.19 | 0.77 |
| sim_design_composite | 60 | 7.43 | 7.53 | 9.11 | – | – | – | 0.77 | 0.19 | 0.77 |
| bope | 20 | 7.02 | 7.02 | 9.11 | – | – | – | 0.90 | 0.24 | 0.90 |
| bope | 40 | 6.78 | 6.78 | 9.11 | – | – | – | 0.91 | 0.26 | 0.91 |
| bope | 60 | 6.79 | 6.79 | 9.11 | – | – | – | 0.90 | 0.26 | 0.90 |
| pbo_eubo | 20 | 8.03 | – | 9.11 | – | – | – | – | – | 0.64 |
| pbo_eubo | 40 | 8.01 | – | 9.11 | – | – | – | – | – | 0.58 |
| pbo_eubo | 60 | 8.01 | – | 9.11 | – | – | – | – | – | 0.57 |
| separate_sum | 20 | 7.02 | 7.02 | 9.11 | – | – | – | 0.90 | 0.24 | 0.90 |
| separate_sum | 40 | 6.35 | 6.86 | 9.11 | – | – | – | 0.90 | 0.26 | 0.88 |
| separate_sum | 60 | 5.74 | 6.89 | 9.11 | – | – | – | 0.89 | 0.25 | 0.86 |

λ = 1

| Method | n_human | RMSE Û | RMSE of own ĝ(ĥ) alone as Û ("a = 0") | sd of U/s | RMSE â | RMSE of a = 0 | corr(â, a) | corr(ĝĥ, g∘h) | slope ĝĥ | corr(Û, U) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ours_joint | 20 | 11.09 | 11.09 | 12.46 | – | – | – | 0.87 | 0.24 | 0.60 |
| ours_joint | 40 | 10.79 | 11.12 | 12.46 | 8.61 | 9.09 | 0.66 | 0.87 | 0.24 | 0.71 |
| ours_joint | 60 | 10.72 | 11.11 | 12.46 | 8.57 | 9.09 | 0.72 | 0.86 | 0.24 | 0.72 |
| ours_joint_interleaved | 20 | 10.52 | 11.08 | 12.46 | 8.35 | 9.09 | 0.75 | 0.84 | 0.23 | 0.75 |
| ours_joint_interleaved | 40 | 10.39 | 10.99 | 12.46 | 8.32 | 9.09 | 0.81 | 0.81 | 0.26 | 0.73 |
| ours_joint_interleaved | 60 | 10.35 | 11.10 | 12.46 | 8.07 | 9.09 | 0.84 | 0.84 | 0.24 | 0.77 |
| ours_two_phase | 20 | 11.14 | 11.14 | 12.46 | – | – | – | 0.90 | 0.24 | 0.62 |
| ours_two_phase | 40 | 10.81 | 11.05 | 12.46 | 8.66 | 9.09 | 0.24 | 0.90 | 0.26 | 0.66 |
| ours_two_phase | 60 | 10.85 | 11.10 | 12.46 | 8.64 | 9.09 | 0.39 | 0.90 | 0.25 | 0.65 |
| ours_two_phase_fixedhp | 20 | 11.14 | 11.14 | 12.46 | – | – | – | 0.90 | 0.24 | 0.62 |
| ours_two_phase_fixedhp | 40 | 10.98 | 11.06 | 12.46 | 8.98 | 9.09 | 0.57 | 0.90 | 0.26 | 0.64 |
| ours_two_phase_fixedhp | 60 | 10.98 | 11.10 | 12.46 | 8.91 | 9.09 | 0.64 | 0.90 | 0.25 | 0.65 |
| sim_design_composite | 20 | 11.24 | 11.68 | 12.46 | 8.63 | 9.09 | 0.67 | 0.60 | 0.14 | 0.55 |
| sim_design_composite | 40 | 10.90 | 11.41 | 12.46 | 8.51 | 9.09 | 0.71 | 0.77 | 0.19 | 0.67 |
| sim_design_composite | 60 | 10.86 | 11.40 | 12.46 | 8.48 | 9.09 | 0.71 | 0.76 | 0.19 | 0.67 |
| bope | 20 | 11.14 | 11.14 | 12.46 | – | – | – | 0.90 | 0.24 | 0.62 |
| bope | 40 | 11.02 | 11.02 | 12.46 | – | – | – | 0.91 | 0.26 | 0.62 |
| bope | 60 | 11.03 | 11.03 | 12.46 | – | – | – | 0.90 | 0.26 | 0.61 |
| pbo_eubo | 20 | 11.24 | – | 12.46 | – | – | – | – | – | 0.55 |
| pbo_eubo | 40 | 11.00 | – | 12.46 | – | – | – | – | – | 0.62 |
| pbo_eubo | 60 | 10.99 | – | 12.46 | – | – | – | – | – | 0.62 |
| separate_sum | 20 | 11.14 | 11.14 | 12.46 | – | – | – | 0.90 | 0.24 | 0.62 |
| separate_sum | 40 | 10.28 | 11.06 | 12.46 | – | – | – | 0.90 | 0.26 | 0.76 |
| separate_sum | 60 | 9.82 | 11.08 | 12.46 | – | – | – | 0.89 | 0.25 | 0.81 |

### How informative were the EUBO-chosen comparisons? (true utility gap of each asked pair, recomputed from the logged queries)

| λ | Method | type | pairs | median true gap / s | share with gap > 3 s (answer ≥ 95 % predetermined) | mean distance between the two designs |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | ours_joint | O | 135 | 34.8 | 0.98 | 1.25 |
| 0 | ours_joint | D | 150 | 32.8 | 0.75 | 1.18 |
| 0 | ours_joint_interleaved | O | 135 | 33.3 | 0.93 | 1.25 |
| 0 | ours_joint_interleaved | D | 145 | 34.5 | 0.72 | 1.07 |
| 0 | ours_two_phase | O | 135 | 33.3 | 0.94 | 1.24 |
| 0 | ours_two_phase | D | 135 | 19.2 | 0.99 | 1.03 |
| 0 | ours_two_phase_fixedhp | O | 135 | 33.3 | 0.94 | 1.24 |
| 0 | ours_two_phase_fixedhp | D | 135 | 1.2 | 0.37 | 0.69 |
| 0 | sim_design_composite | D | 285 | 42.7 | 0.97 | 1.27 |
| 0 | bope | O | 285 | 33.4 | 0.94 | 1.24 |
| 0 | pbo_eubo | D | 285 | 26.6 | 0.95 | 1.49 |
| 0 | separate_sum | O | 135 | 33.3 | 0.94 | 1.24 |
| 0 | separate_sum | D | 135 | 20.0 | 0.84 | 1.18 |
| 1 | ours_joint | O | 135 | 34.8 | 0.98 | 1.25 |
| 1 | ours_joint | D | 150 | 36.8 | 0.96 | 1.17 |
| 1 | ours_joint_interleaved | O | 135 | 33.0 | 0.96 | 1.09 |
| 1 | ours_joint_interleaved | D | 145 | 39.9 | 0.93 | 1.02 |
| 1 | ours_two_phase | O | 135 | 33.3 | 0.94 | 1.24 |
| 1 | ours_two_phase | D | 135 | 34.5 | 0.99 | 1.05 |
| 1 | ours_two_phase_fixedhp | O | 135 | 33.3 | 0.94 | 1.24 |
| 1 | ours_two_phase_fixedhp | D | 135 | 19.3 | 0.88 | 0.72 |
| 1 | sim_design_composite | D | 285 | 40.4 | 0.95 | 1.26 |
| 1 | bope | O | 285 | 33.4 | 0.94 | 1.24 |
| 1 | pbo_eubo | D | 285 | 49.2 | 0.93 | 1.46 |
| 1 | separate_sum | O | 135 | 33.3 | 0.94 | 1.24 |
| 1 | separate_sum | D | 135 | 43.9 | 0.93 | 1.42 |
