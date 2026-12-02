
### bump_da1: λ = 1, native d=4, noise rule target 0.3 (s = 0.01644), u_opt = -0.19030

| Method | seeds | N_S / N_O / N_D (mean) | regret @20 | @40 | final @60 (mean ± SE) | median | foregone O | foregone D | median gap/s O | D | slope Û | slope ĝĥ | slope â | corr â | corr Û | wall s | fits not converged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 5 (0,1,2,3,4) | 40 / 60.0 / 0.0 | 0.0262 ± 0.0165 | 0.0108 ± 0.0039 | 0.0066 ± 0.0012 | 0.0058 | 0.82 | – | 11.9 | – | – | – | – | – | – | 134 | 0.0 |
| ours_v2_beta1 | 3 (0,1,2) | 22 / 1.7 / 58.3 | 0.0088 ± 0.0020 | 0.0021 ± 0.0009 | 0.0025 ± 0.0013 | 0.0012 | 0.80 | 0.25 | 12.2 | 0.8 | 0.54 | 0.27 | 0.57 | 0.72 | 0.83 | 17 | 0.0 |
| pbo_v2_beta1 | 3 (0,1,2) | 0 / 0.0 / 60.0 | 0.0378 ± 0.0115 | 0.0159 ± 0.0035 | 0.0102 ± 0.0005 | 0.0100 | – | 0.32 | – | 1.2 | 0.32 | – | – | – | 0.78 | 6 | 0.0 |
| sim_design_composite_v2_beta1 | 3 (0,1,2) | 20 / 0.0 / 60.0 | 0.0186 ± 0.0109 | 0.0036 ± 0.0013 | 0.0030 ± 0.0010 | 0.0032 | – | 0.25 | – | 0.8 | 0.34 | 0.18 | 0.30 | 0.67 | 0.84 | 15 | 0.0 |

| comparison (final regret, paired by seed; negative = first better) | mean diff ± SE | first better in |
| --- | --- | --- |
| ours_v2_beta1 − pbo_v2_beta1 | -0.0077 ± 0.0017 | 3/3 |
| ours_v2_beta1 − bope | -0.0052 ± 0.0017 | 3/3 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | -0.0005 ± 0.0008 | 1/3 |
| sim_design_composite_v2_beta1 − pbo_v2_beta1 | -0.0072 ± 0.0012 | 3/3 |

### bump_da2: λ = 1, native d=4, noise rule target 0.3 (s = 0.01644), u_opt = -0.19688

| Method | seeds | N_S / N_O / N_D (mean) | regret @20 | @40 | final @60 (mean ± SE) | median | foregone O | foregone D | median gap/s O | D | slope Û | slope ĝĥ | slope â | corr â | corr Û | wall s | fits not converged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 5 (0,1,2,3,4) | 40 / 60.0 / 0.0 | 0.0376 ± 0.0149 | 0.0232 ± 0.0046 | 0.0200 ± 0.0039 | 0.0181 | 0.82 | – | 11.9 | – | – | – | – | – | – | 134 | 0.0 |
| ours_v2_beta1 | 3 (0,1,2) | 20 / 1.3 / 58.7 | 0.0184 ± 0.0087 | 0.0069 ± 0.0054 | 0.0049 ± 0.0033 | 0.0017 | 1.00 | 0.29 | 13.0 | 1.1 | 0.29 | 0.31 | 0.25 | 0.64 | 0.89 | 18 | 0.0 |
| pbo_v2_beta1 | 3 (0,1,2) | 0 / 0.0 / 60.0 | 0.0415 ± 0.0211 | 0.0065 ± 0.0024 | 0.0027 ± 0.0014 | 0.0018 | – | 0.34 | – | 1.3 | 0.29 | – | – | – | 0.79 | 5 | 0.0 |
| sim_design_composite_v2_beta1 | 3 (0,1,2) | 20 / 0.0 / 60.0 | 0.0299 ± 0.0230 | 0.0070 ± 0.0039 | 0.0017 ± 0.0006 | 0.0015 | – | 0.30 | – | 1.2 | 0.33 | 0.32 | 0.31 | 0.73 | 0.89 | 17 | 0.0 |

| comparison (final regret, paired by seed; negative = first better) | mean diff ± SE | first better in |
| --- | --- | --- |
| ours_v2_beta1 − pbo_v2_beta1 | 0.0022 ± 0.0039 | 1/3 |
| ours_v2_beta1 − bope | -0.0128 ± 0.0068 | 3/3 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 0.0032 ± 0.0028 | 0/3 |
| sim_design_composite_v2_beta1 − pbo_v2_beta1 | -0.0010 ± 0.0018 | 1/3 |

### bump_da2_lift20: λ = 1, lifted d=20, noise rule target 0.3 (s = 0.01644), u_opt = -0.19002

| Method | seeds | N_S / N_O / N_D (mean) | regret @20 | @40 | final @60 (mean ± SE) | median | foregone O | foregone D | median gap/s O | D | slope Û | slope ĝĥ | slope â | corr â | corr Û | wall s | fits not converged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 3 (0,1,2) | 72 / 60.0 / 0.0 | 0.0323 ± 0.0152 | 0.0368 ± 0.0183 | 0.0452 ± 0.0178 | 0.0592 | 0.75 | – | 10.4 | – | – | – | – | – | – | 227 | 0.0 |
| ours_v2_beta1 | 3 (0,1,2) | 45 / 6.3 / 53.7 | 0.0895 ± 0.0144 | 0.0443 ± 0.0139 | 0.0288 ± 0.0066 | 0.0310 | 0.84 | 0.34 | 5.0 | 1.7 | 0.30 | 0.54 | 0.24 | 0.77 | 0.82 | 28 | 0.0 |
| pbo_v2_beta1 | 3 (0,1,2) | 0 / 0.0 / 60.0 | 0.0831 ± 0.0066 | 0.0729 ± 0.0137 | 0.0467 ± 0.0147 | 0.0549 | – | 0.37 | – | 2.3 | 0.28 | – | – | – | 0.80 | 8 | 0.0 |
| sim_design_composite_v2_beta1 | 3 (0,1,2) | 42 / 0.0 / 60.0 | 0.0943 ± 0.0117 | 0.0429 ± 0.0028 | 0.0304 ± 0.0039 | 0.0296 | – | 0.40 | – | 2.1 | 0.32 | 0.16 | 0.33 | 0.76 | 0.79 | 22 | 0.0 |

| comparison (final regret, paired by seed; negative = first better) | mean diff ± SE | first better in |
| --- | --- | --- |
| ours_v2_beta1 − pbo_v2_beta1 | -0.0179 ± 0.0157 | 2/3 |
| ours_v2_beta1 − bope | -0.0164 ± 0.0123 | 2/3 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | -0.0016 ± 0.0060 | 1/3 |
| sim_design_composite_v2_beta1 − pbo_v2_beta1 | -0.0164 ± 0.0112 | 2/3 |

### bump_da4: λ = 1, native d=4, noise rule target 0.3 (s = 0.01644), u_opt = -0.22472

| Method | seeds | N_S / N_O / N_D (mean) | regret @20 | @40 | final @60 (mean ± SE) | median | foregone O | foregone D | median gap/s O | D | slope Û | slope ĝĥ | slope â | corr â | corr Û | wall s | fits not converged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 5 (0,1,2,3,4) | 40 / 60.0 / 0.0 | 0.1551 ± 0.0069 | 0.1487 ± 0.0032 | 0.1463 ± 0.0026 | 0.1449 | 0.82 | – | 11.9 | – | – | – | – | – | – | 134 | 0.0 |
| ours_v2_beta1 | 3 (0,1,2) | 19 / 2.3 / 57.7 | 0.0322 ± 0.0061 | 0.0018 ± 0.0010 | 0.0024 ± 0.0015 | 0.0013 | 0.86 | 0.32 | 12.2 | 1.2 | 0.51 | 0.30 | 0.72 | 0.81 | 0.84 | 17 | 0.0 |
| pbo_v2_beta1 | 3 (0,1,2) | 0 / 0.0 / 60.0 | 0.0702 ± 0.0323 | 0.0213 ± 0.0096 | 0.0036 ± 0.0019 | 0.0031 | – | 0.39 | – | 2.1 | 0.22 | – | – | – | 0.74 | 5 | 0.0 |
| sim_design_composite_v2_beta1 | 3 (0,1,2) | 19 / 0.0 / 60.0 | 0.0251 ± 0.0037 | 0.0036 ± 0.0010 | 0.0007 ± 0.0001 | 0.0007 | – | 0.34 | – | 1.6 | 0.31 | 0.26 | 0.35 | 0.83 | 0.90 | 19 | 0.0 |

| comparison (final regret, paired by seed; negative = first better) | mean diff ± SE | first better in |
| --- | --- | --- |
| ours_v2_beta1 − pbo_v2_beta1 | -0.0012 ± 0.0032 | 2/3 |
| ours_v2_beta1 − bope | -0.1424 ± 0.0040 | 3/3 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 0.0017 ± 0.0014 | 0/3 |
| sim_design_composite_v2_beta1 − pbo_v2_beta1 | -0.0029 ± 0.0020 | 2/3 |

### costD2: λ = 1, native d=4, noise rule target 0.3 (s = 0.01644), u_opt = 0.13477

| Method | seeds | N_S / N_O / N_D (mean) | regret @20 | @40 | final @60 (mean ± SE) | median | foregone O | foregone D | median gap/s O | D | slope Û | slope ĝĥ | slope â | corr â | corr Û | wall s | fits not converged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 5 (0,1,2,3,4) | 24 / 7.8 / 52.2 | 0.0749 ± 0.0101 | 0.0027 ± 0.0021 | 0.0023 ± 0.0010 | 0.0016 | 0.74 | 0.36 | 8.0 | 1.6 | 0.29 | 0.24 | 0.31 | 0.73 | 0.80 | 15 | 0.0 |
| sim_design_composite_v2_beta1 | 5 (0,1,2,3,4) | 21 / 0.0 / 60.0 | 0.0287 ± 0.0100 | 0.0056 ± 0.0027 | 0.0062 ± 0.0032 | 0.0022 | – | 0.31 | – | 1.1 | 0.34 | 0.27 | 0.31 | 0.73 | 0.83 | 15 | 0.0 |

| comparison (final regret, paired by seed; negative = first better) | mean diff ± SE | first better in |
| --- | --- | --- |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | -0.0039 ± 0.0031 | 3/5 |

### costD4: λ = 1, native d=4, noise rule target 0.3 (s = 0.01644), u_opt = 0.13477

| Method | seeds | N_S / N_O / N_D (mean) | regret @20 | @40 | final @60 (mean ± SE) | median | foregone O | foregone D | median gap/s O | D | slope Û | slope ĝĥ | slope â | corr â | corr Û | wall s | fits not converged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 5 (0,1,2,3,4) | 32 / 14.8 / 45.2 | 0.1302 ± 0.0152 | 0.0012 ± 0.0006 | 0.0015 ± 0.0011 | 0.0002 | 0.84 | 0.35 | 8.0 | 1.3 | 0.38 | 0.34 | 0.37 | 0.78 | 0.87 | 19 | 0.0 |
| sim_design_composite_v2_beta1 | 5 (0,1,2,3,4) | 24 / 0.0 / 60.0 | 0.0317 ± 0.0091 | 0.0006 ± 0.0004 | 0.0016 ± 0.0008 | 0.0007 | – | 0.37 | – | 1.4 | 0.37 | 0.23 | 0.39 | 0.75 | 0.83 | 16 | 0.0 |

| comparison (final regret, paired by seed; negative = first better) | mean diff ± SE | first better in |
| --- | --- | --- |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | -0.0000 ± 0.0012 | 2/5 |

### lam03: λ = 0.3, native d=4, noise rule target 0.3 (s = 0.01644), u_opt = -0.11536

| Method | seeds | N_S / N_O / N_D (mean) | regret @20 | @40 | final @60 (mean ± SE) | median | foregone O | foregone D | median gap/s O | D | slope Û | slope ĝĥ | slope â | corr â | corr Û | wall s | fits not converged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 5 (0,1,2,3,4) | 40 / 60.0 / 0.0 | 0.0061 ± 0.0009 | 0.0060 ± 0.0012 | 0.0069 ± 0.0010 | 0.0070 | 0.82 | – | 11.9 | – | – | – | – | – | – | 134 | 0.0 |
| ours_v2_beta1 | 3 (0,1,2) | 28 / 2.7 / 57.3 | 0.0119 ± 0.0042 | 0.0002 ± 0.0002 | 0.0009 ± 0.0004 | 0.0012 | 0.38 | 0.26 | 1.2 | 1.0 | 0.49 | 0.34 | 0.41 | 0.53 | 0.85 | 20 | 0.0 |
| pbo_v2_beta1 | 3 (0,1,2) | 0 / 0.0 / 60.0 | 0.0169 ± 0.0069 | 0.0069 ± 0.0031 | 0.0067 ± 0.0033 | 0.0100 | – | 0.29 | – | 1.1 | 0.19 | – | – | – | 0.72 | 4 | 0.0 |
| sim_design_composite_v2_beta1 | 3 (0,1,2) | 21 / 0.0 / 60.0 | 0.0084 ± 0.0042 | 0.0007 ± 0.0004 | 0.0011 ± 0.0010 | 0.0001 | – | 0.23 | – | 0.8 | 0.38 | 0.26 | 0.34 | 0.55 | 0.83 | 17 | 0.0 |

| comparison (final regret, paired by seed; negative = first better) | mean diff ± SE | first better in |
| --- | --- | --- |
| ours_v2_beta1 − pbo_v2_beta1 | -0.0058 ± 0.0029 | 2/3 |
| ours_v2_beta1 − bope | -0.0064 ± 0.0017 | 3/3 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | -0.0003 ± 0.0009 | 1/3 |
| sim_design_composite_v2_beta1 − pbo_v2_beta1 | -0.0055 ± 0.0029 | 2/3 |

### lam3: λ = 3, native d=4, noise rule target 0.3 (s = 0.01644), u_opt = 1.06485

| Method | seeds | N_S / N_O / N_D (mean) | regret @20 | @40 | final @60 (mean ± SE) | median | foregone O | foregone D | median gap/s O | D | slope Û | slope ĝĥ | slope â | corr â | corr Û | wall s | fits not converged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 5 (0,1,2,3,4) | 40 / 60.0 / 0.0 | 0.5446 ± 0.0111 | 0.5542 ± 0.0098 | 0.5660 ± 0.0059 | 0.5641 | 0.82 | – | 11.9 | – | – | – | – | – | – | 134 | 0.0 |
| ours_v2_beta1 | 3 (0,1,2) | 40 / 2.7 / 57.3 | 0.1360 ± 0.0462 | 0.0065 ± 0.0065 | 0.0000 ± 0.0000 | 0.0000 | 0.38 | 0.48 | 0.8 | 2.6 | 0.20 | 0.04 | 0.22 | 0.94 | 0.90 | 21 | 0.0 |
| pbo_v2_beta1 | 3 (0,1,2) | 0 / 0.0 / 60.0 | 0.0503 ± 0.0433 | 0.0000 ± 0.0000 | 0.0000 ± 0.0000 | 0.0000 | – | 0.41 | – | 1.4 | 0.11 | – | – | – | 0.91 | 4 | 0.0 |
| sim_design_composite_v2_beta1 | 3 (0,1,2) | 40 / 0.0 / 60.0 | 0.0518 ± 0.0335 | 0.0000 ± 0.0000 | 0.0000 ± 0.0000 | 0.0000 | – | 0.43 | – | 1.5 | 0.19 | 0.03 | 0.20 | 0.96 | 0.94 | 18 | 0.0 |

| comparison (final regret, paired by seed; negative = first better) | mean diff ± SE | first better in |
| --- | --- | --- |
| ours_v2_beta1 − pbo_v2_beta1 | 0.0000 ± 0.0000 | 0/3 |
| ours_v2_beta1 − bope | -0.5641 ± 0.0103 | 3/3 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 0.0000 ± 0.0000 | 0/3 |
| sim_design_composite_v2_beta1 − pbo_v2_beta1 | 0.0000 ± 0.0000 | 0/3 |

### native: λ = 0, native d=4, noise rule target 0.3 (s = 0.01644), u_opt = -0.18999

| Method | seeds | N_S / N_O / N_D (mean) | regret @20 | @40 | final @60 (mean ± SE) | median | foregone O | foregone D | median gap/s O | D | slope Û | slope ĝĥ | slope â | corr â | corr Û | wall s | fits not converged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 5 (0,1,2,3,4) | 40 / 60.0 / 0.0 | 0.0028 ± 0.0015 | 0.0016 ± 0.0009 | 0.0013 ± 0.0006 | 0.0006 | 0.82 | – | 11.9 | – | – | – | – | – | – | 134 | 0.0 |
| ours_v2_beta1 | 5 (0,1,2,3,4) | 22 / 1.0 / 59.0 | 0.0099 ± 0.0045 | 0.0075 ± 0.0037 | 0.0031 ± 0.0016 | 0.0015 | 0.80 | 0.22 | 13.6 | 1.0 | 0.32 | 0.23 | – | – | 0.81 | 18 | 0.0 |
| pbo_eubo | 5 (0,1,2,3,4) | 0 / 0.0 / 60.0 | 0.0093 ± 0.0034 | 0.0131 ± 0.0074 | 0.0112 ± 0.0052 | 0.0083 | – | 0.68 | – | 10.1 | – | – | – | – | 0.51 | 21 | 0.0 |
| pbo_v2_beta1 | 5 (0,1,2,3,4) | 0 / 0.0 / 60.0 | 0.0227 ± 0.0058 | 0.0184 ± 0.0041 | 0.0118 ± 0.0049 | 0.0094 | – | 0.26 | – | 1.4 | 0.16 | – | – | – | 0.67 | 5 | 0.0 |
| sim_design_composite_v2_beta1 | 5 (0,1,2,3,4) | 20 / 0.0 / 60.0 | 0.0166 ± 0.0066 | 0.0049 ± 0.0019 | 0.0049 ± 0.0015 | 0.0047 | – | 0.22 | – | 1.1 | 0.36 | 0.27 | – | – | 0.85 | 16 | 0.0 |

| comparison (final regret, paired by seed; negative = first better) | mean diff ± SE | first better in |
| --- | --- | --- |
| ours_v2_beta1 − pbo_eubo | -0.0081 ± 0.0060 | 3/5 |
| ours_v2_beta1 − pbo_v2_beta1 | -0.0087 ± 0.0052 | 5/5 |
| ours_v2_beta1 − bope | 0.0018 ± 0.0018 | 3/5 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | -0.0018 ± 0.0017 | 3/5 |
| sim_design_composite_v2_beta1 − pbo_v2_beta1 | -0.0069 ± 0.0058 | 4/5 |
| pbo_v2_beta1 − pbo_eubo | 0.0006 ± 0.0032 | 2/5 |

### native: λ = 1, native d=4, noise rule target 0.3 (s = 0.01644), u_opt = 0.13477

| Method | seeds | N_S / N_O / N_D (mean) | regret @20 | @40 | final @60 (mean ± SE) | median | foregone O | foregone D | median gap/s O | D | slope Û | slope ĝĥ | slope â | corr â | corr Û | wall s | fits not converged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 5 (0,1,2,3,4) | 40 / 60.0 / 0.0 | 0.0898 ± 0.0030 | 0.0923 ± 0.0032 | 0.0960 ± 0.0022 | 0.0949 | 0.82 | – | 11.9 | – | – | 0.30 | – | – | 0.53 | 134 | 0.0 |
| ours_v2 | 5 (0,1,2,3,4) | 12 / 4.4 / 55.6 | 0.1125 ± 0.0080 | 0.0815 ± 0.0101 | 0.0545 ± 0.0198 | 0.0411 | 0.91 | 0.90 | 8.7 | 15.7 | 0.33 | 0.32 | 0.30 | 0.91 | 0.93 | 13 | 0.0 |
| ours_v2_beta05 | 5 (0,1,2,3,4) | 20 / 1.4 / 58.6 | 0.0019 ± 0.0008 | 0.0001 ± 0.0000 | 0.0004 ± 0.0002 | 0.0002 | 0.86 | 0.17 | 8.8 | 0.2 | 0.22 | 0.17 | 0.22 | 0.81 | 0.83 | 15 | 0.0 |
| ours_v2_beta1 | 5 (0,1,2,3,4) | 19 / 2.2 / 57.8 | 0.0338 ± 0.0108 | 0.0016 ± 0.0007 | 0.0010 ± 0.0006 | 0.0008 | 0.91 | 0.35 | 8.7 | 1.2 | 0.41 | 0.36 | 0.39 | 0.83 | 0.88 | 15 | 0.0 |
| ours_v2_eubo | 5 (0,1,2,3,4) | 15 / 14.0 / 46.0 | 0.0169 ± 0.0071 | 0.0146 ± 0.0070 | 0.0110 ± 0.0058 | 0.0084 | 0.77 | 0.87 | 10.6 | 16.6 | 0.30 | 0.31 | 0.25 | 0.76 | 0.83 | 13 | 0.0 |
| ours_v2_hyp | 5 (0,1,2,3,4) | 12 / 2.8 / 57.2 | 0.1264 ± 0.0215 | 0.0726 ± 0.0101 | 0.0402 ± 0.0177 | 0.0374 | 0.79 | 0.91 | 10.0 | 15.0 | 0.36 | 0.27 | 0.34 | 0.91 | 0.94 | 14 | 0.0 |
| ours_v2_interleaved | 5 (0,1,2,3,4) | 40 / 30.0 / 30.0 | 0.2362 ± 0.0356 | 0.1119 ± 0.0335 | 0.1010 ± 0.0311 | 0.1244 | 0.93 | 0.92 | 14.9 | 19.0 | 0.30 | 0.32 | 0.23 | 0.77 | 0.89 | 25 | 0.0 |
| ours_v2_maxsd | 5 (0,1,2,3,4) | 11 / 1.2 / 58.8 | 0.0923 ± 0.0158 | 0.0399 ± 0.0204 | 0.0248 ± 0.0094 | 0.0253 | 0.67 | 0.89 | 5.7 | 16.8 | 0.33 | 0.23 | 0.33 | 0.86 | 0.94 | 13 | 0.0 |
| ours_v2_offset | 5 (0,1,2,3,4) | 40 / 30.0 / 30.0 | 0.1776 ± 0.0321 | 0.1067 ± 0.0212 | 0.0485 ± 0.0254 | 0.0146 | 0.84 | 0.87 | 9.7 | 13.1 | 0.34 | 0.35 | 0.33 | 0.90 | 0.93 | 23 | 0.0 |
| ours_v2_opt | 5 (0,1,2,3,4) | 14 / 8.4 / 51.6 | 0.0369 ± 0.0096 | 0.0140 ± 0.0060 | 0.0144 ± 0.0056 | 0.0101 | 0.79 | 0.93 | 9.2 | 16.6 | 0.28 | 0.25 | 0.27 | 0.75 | 0.80 | 13 | 0.0 |
| ours_v2_twophase | 5 (0,1,2,3,4) | 40 / 30.0 / 30.0 | 0.1445 ± 0.0248 | 0.1337 ± 0.0095 | 0.1029 ± 0.0380 | 0.1284 | 0.89 | 0.89 | 15.2 | 18.7 | 0.32 | 0.31 | 0.29 | 0.75 | 0.84 | 26 | 0.0 |
| pbo_eubo | 5 (0,1,2,3,4) | 0 / 0.0 / 60.0 | 0.0235 ± 0.0058 | 0.0224 ± 0.0058 | 0.0154 ± 0.0061 | 0.0249 | – | 0.78 | – | 19.1 | – | – | – | – | 0.68 | 16 | 0.0 |
| pbo_v2 | 5 (0,1,2,3,4) | 0 / 0.0 / 60.0 | 0.0609 ± 0.0249 | 0.0494 ± 0.0235 | 0.0237 ± 0.0043 | 0.0249 | – | 0.92 | – | 14.7 | 0.26 | – | – | – | 0.84 | 5 | 0.0 |
| pbo_v2_beta05 | 5 (0,1,2,3,4) | 0 / 0.0 / 60.0 | 0.0244 ± 0.0117 | 0.0216 ± 0.0124 | 0.0218 ± 0.0129 | 0.0055 | – | 0.19 | – | 0.3 | 0.12 | – | – | – | 0.61 | 5 | 0.0 |
| pbo_v2_beta1 | 5 (0,1,2,3,4) | 0 / 0.0 / 60.0 | 0.0340 ± 0.0100 | 0.0100 ± 0.0053 | 0.0065 ± 0.0040 | 0.0031 | – | 0.34 | – | 1.4 | 0.15 | – | – | – | 0.64 | 5 | 0.0 |
| pbo_v2_eubo | 5 (0,1,2,3,4) | 0 / 0.0 / 60.0 | 0.0187 ± 0.0075 | 0.0138 ± 0.0062 | 0.0138 ± 0.0062 | 0.0129 | – | 0.84 | – | 19.8 | 0.05 | – | – | – | 0.40 | 5 | 0.0 |
| pbo_v2_opt | 5 (0,1,2,3,4) | 0 / 0.0 / 60.0 | 0.0268 ± 0.0064 | 0.0261 ± 0.0066 | 0.0263 ± 0.0072 | 0.0264 | – | 0.83 | – | 18.8 | 0.08 | – | – | – | 0.55 | 4 | 0.0 |
| sim_design_composite_v2 | 5 (0,1,2,3,4) | 12 / 0.0 / 60.0 | 0.0779 ± 0.0163 | 0.0466 ± 0.0182 | 0.0302 ± 0.0124 | 0.0429 | – | 0.89 | – | 15.7 | 0.38 | 0.29 | 0.36 | 0.87 | 0.92 | 13 | 0.0 |
| sim_design_composite_v2_beta05 | 5 (0,1,2,3,4) | 20 / 0.0 / 60.0 | 0.0027 ± 0.0018 | 0.0011 ± 0.0006 | 0.0008 ± 0.0002 | 0.0008 | – | 0.18 | – | 0.2 | 0.29 | 0.15 | 0.31 | 0.69 | 0.80 | 16 | 0.0 |
| sim_design_composite_v2_beta1 | 5 (0,1,2,3,4) | 21 / 0.0 / 60.0 | 0.0253 ± 0.0120 | 0.0004 ± 0.0002 | 0.0004 ± 0.0002 | 0.0002 | – | 0.33 | – | 0.8 | 0.44 | 0.27 | 0.47 | 0.76 | 0.83 | 16 | 0.0 |
| sim_design_composite_v2_opt | 5 (0,1,2,3,4) | 12 / 0.0 / 60.0 | 0.0357 ± 0.0092 | 0.0246 ± 0.0056 | 0.0150 ± 0.0067 | 0.0080 | – | 0.91 | – | 18.2 | 0.21 | 0.15 | 0.22 | 0.74 | 0.75 | 11 | 0.0 |

| comparison (final regret, paired by seed; negative = first better) | mean diff ± SE | first better in |
| --- | --- | --- |
| ours_v2_beta1 − pbo_eubo | -0.0143 ± 0.0064 | 4/5 |
| ours_v2_beta1 − pbo_v2_beta1 | -0.0055 ± 0.0039 | 4/5 |
| ours_v2_beta1 − bope | -0.0950 ± 0.0025 | 5/5 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 0.0006 ± 0.0005 | 2/5 |
| ours_v2_beta1 − ours_v2 | -0.0535 ± 0.0198 | 4/5 |
| sim_design_composite_v2_beta1 − pbo_v2_beta1 | -0.0061 ± 0.0038 | 5/5 |
| pbo_v2_beta1 − pbo_eubo | -0.0089 ± 0.0053 | 4/5 |

### noise020: λ = 0, native d=4, noise rule target 0.2 (s = 0.00843), u_opt = -0.18999

| Method | seeds | N_S / N_O / N_D (mean) | regret @20 | @40 | final @60 (mean ± SE) | median | foregone O | foregone D | median gap/s O | D | slope Û | slope ĝĥ | slope â | corr â | corr Û | wall s | fits not converged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 5 (0,1,2,3,4) | 25 / 2.0 / 58.0 | 0.0052 ± 0.0016 | 0.0022 ± 0.0013 | 0.0014 ± 0.0004 | 0.0010 | 0.40 | 0.28 | 1.7 | 1.0 | 0.24 | 0.18 | – | – | 0.79 | 17 | 0.0 |
| pbo_v2_beta1 | 5 (0,1,2,3,4) | 0 / 0.0 / 60.0 | 0.0207 ± 0.0053 | 0.0050 ± 0.0013 | 0.0025 ± 0.0016 | 0.0007 | – | 0.39 | – | 2.0 | 0.13 | – | – | – | 0.67 | 5 | 0.0 |
| sim_design_composite_v2_beta1 | 5 (0,1,2,3,4) | 25 / 0.0 / 60.0 | 0.0123 ± 0.0027 | 0.0023 ± 0.0013 | 0.0012 ± 0.0004 | 0.0013 | – | 0.33 | – | 1.1 | 0.26 | 0.21 | – | – | 0.82 | 18 | 0.0 |

| comparison (final regret, paired by seed; negative = first better) | mean diff ± SE | first better in |
| --- | --- | --- |
| ours_v2_beta1 − pbo_v2_beta1 | -0.0012 ± 0.0019 | 2/5 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 0.0002 ± 0.0005 | 3/5 |
| sim_design_composite_v2_beta1 − pbo_v2_beta1 | -0.0014 ± 0.0018 | 3/5 |

### noise020: λ = 1, native d=4, noise rule target 0.2 (s = 0.00843), u_opt = 0.13477

| Method | seeds | N_S / N_O / N_D (mean) | regret @20 | @40 | final @60 (mean ± SE) | median | foregone O | foregone D | median gap/s O | D | slope Û | slope ĝĥ | slope â | corr â | corr Û | wall s | fits not converged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 5 (0,1,2,3,4) | 24 / 2.8 / 57.2 | 0.0344 ± 0.0107 | 0.0003 ± 0.0001 | 0.0001 ± 0.0001 | 0.0000 | 0.93 | 0.44 | 17.2 | 1.6 | 0.24 | 0.21 | 0.23 | 0.71 | 0.84 | 16 | 0.0 |
| pbo_eubo | 5 (0,1,2,3,4) | 0 / 0.0 / 60.0 | 0.0161 ± 0.0062 | 0.0152 ± 0.0060 | 0.0151 ± 0.0061 | 0.0249 | – | 0.88 | – | 45.3 | – | – | – | – | 0.63 | 17 | 0.0 |
| pbo_v2_beta1 | 5 (0,1,2,3,4) | 0 / 0.0 / 60.0 | 0.0257 ± 0.0050 | 0.0102 ± 0.0060 | 0.0004 ± 0.0002 | 0.0001 | – | 0.40 | – | 1.6 | 0.08 | – | – | – | 0.62 | 5 | 0.0 |
| sim_design_composite_v2_beta1 | 5 (0,1,2,3,4) | 23 / 0.0 / 60.0 | 0.0388 ± 0.0082 | 0.0001 ± 0.0000 | 0.0001 ± 0.0001 | 0.0000 | – | 0.42 | – | 1.6 | 0.24 | 0.18 | 0.24 | 0.71 | 0.84 | 15 | 0.0 |

| comparison (final regret, paired by seed; negative = first better) | mean diff ± SE | first better in |
| --- | --- | --- |
| ours_v2_beta1 − pbo_eubo | -0.0149 ± 0.0060 | 5/5 |
| ours_v2_beta1 − pbo_v2_beta1 | -0.0003 ± 0.0003 | 3/5 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 0.0001 ± 0.0001 | 2/5 |
| sim_design_composite_v2_beta1 − pbo_v2_beta1 | -0.0003 ± 0.0002 | 5/5 |
| pbo_v2_beta1 − pbo_eubo | -0.0146 ± 0.0062 | 3/5 |

### noise020: λ = 1, padded d=20, noise rule target 0.2 (s = 0.00843), u_opt = 0.13477

| Method | seeds | N_S / N_O / N_D (mean) | regret @20 | @40 | final @60 (mean ± SE) | median | foregone O | foregone D | median gap/s O | D | slope Û | slope ĝĥ | slope â | corr â | corr Û | wall s | fits not converged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 3 (0,1,2) | 44 / 11.3 / 48.7 | 0.1783 ± 0.0110 | 0.0269 ± 0.0156 | 0.0009 ± 0.0002 | 0.0008 | 0.97 | 0.71 | 18.4 | 6.7 | 0.19 | 0.17 | 0.20 | 0.91 | 0.91 | 19 | 0.0 |

| comparison (final regret, paired by seed; negative = first better) | mean diff ± SE | first better in |
| --- | --- | --- |

### noise020: λ = 1, padded d=50, noise rule target 0.2 (s = 0.00843), u_opt = 0.13477

| Method | seeds | N_S / N_O / N_D (mean) | regret @20 | @40 | final @60 (mean ± SE) | median | foregone O | foregone D | median gap/s O | D | slope Û | slope ĝĥ | slope â | corr â | corr Û | wall s | fits not converged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 3 (0,1,2) | 102 / 17.7 / 42.3 | 0.1349 ± 0.0169 | 0.1093 ± 0.0486 | 0.0373 ± 0.0205 | 0.0269 | 0.94 | 0.76 | 18.2 | 7.3 | 0.15 | 0.17 | 0.12 | 0.80 | 0.88 | 32 | 0.0 |

| comparison (final regret, paired by seed; negative = first better) | mean diff ± SE | first better in |
| --- | --- | --- |

### noise040: λ = 1, native d=4, noise rule target 0.4 (s = 0.03744), u_opt = 0.13477

| Method | seeds | N_S / N_O / N_D (mean) | regret @20 | @40 | final @60 (mean ± SE) | median | foregone O | foregone D | median gap/s O | D | slope Û | slope ĝĥ | slope â | corr â | corr Û | wall s | fits not converged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 5 (0,1,2,3,4) | 20 / 1.4 / 58.6 | 0.0351 ± 0.0102 | 0.0087 ± 0.0032 | 0.0047 ± 0.0026 | 0.0034 | 0.71 | 0.21 | 4.3 | 0.7 | 0.87 | 0.65 | 0.82 | 0.78 | 0.85 | 15 | 0.0 |
| pbo_v2_beta1 | 5 (0,1,2,3,4) | 0 / 0.0 / 60.0 | 0.0607 ± 0.0157 | 0.0200 ± 0.0096 | 0.0030 ± 0.0009 | 0.0039 | – | 0.21 | – | 0.9 | 0.41 | – | – | – | 0.76 | 5 | 0.0 |
| sim_design_composite_v2_beta1 | 5 (0,1,2,3,4) | 21 / 0.0 / 60.0 | 0.0460 ± 0.0160 | 0.0144 ± 0.0059 | 0.0049 ± 0.0020 | 0.0038 | – | 0.24 | – | 0.8 | 0.77 | 0.39 | 0.74 | 0.69 | 0.80 | 15 | 0.0 |

| comparison (final regret, paired by seed; negative = first better) | mean diff ± SE | first better in |
| --- | --- | --- |
| ours_v2_beta1 − pbo_v2_beta1 | 0.0017 ± 0.0031 | 3/5 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | -0.0002 ± 0.0035 | 3/5 |
| sim_design_composite_v2_beta1 − pbo_v2_beta1 | 0.0020 ± 0.0018 | 2/5 |
