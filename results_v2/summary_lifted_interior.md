
### bump_da4: λ = 1, native d=4, noise rule target 0.3 (s = 0.01644), u_opt = -0.22472

| Method | seeds | N_S / N_O / N_D (mean) | regret @20 | @40 | final @60 (mean ± SE) | median | foregone O | foregone D | median gap/s O | D | slope Û | slope ĝĥ | slope â | corr â | corr Û | wall s | fits not converged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 5 (0,1,2,3,4) | 40 / 60.0 / 0.0 | 0.1551 ± 0.0069 | 0.1487 ± 0.0032 | 0.1463 ± 0.0026 | 0.1449 | – | – | – | – | – | – | – | – | – | 134 | 0.0 |
| ours_v2_beta1 | 3 (0,1,2) | 19 / 2.3 / 57.7 | 0.0322 ± 0.0061 | 0.0018 ± 0.0010 | 0.0024 ± 0.0015 | 0.0013 | – | – | – | – | 0.51 | 0.30 | 0.72 | 0.81 | 0.84 | 17 | 0.0 |
| pbo_v2_beta1 | 3 (0,1,2) | 0 / 0.0 / 60.0 | 0.0702 ± 0.0323 | 0.0213 ± 0.0096 | 0.0036 ± 0.0019 | 0.0031 | – | – | – | – | 0.22 | – | – | – | 0.74 | 5 | 0.0 |
| sim_design_composite_v2_beta1 | 3 (0,1,2) | 19 / 0.0 / 60.0 | 0.0251 ± 0.0037 | 0.0036 ± 0.0010 | 0.0007 ± 0.0001 | 0.0007 | – | – | – | – | 0.31 | 0.26 | 0.35 | 0.83 | 0.90 | 19 | 0.0 |

| comparison (final regret, paired by seed; negative = first better) | mean diff ± SE | first better in |
| --- | --- | --- |
| ours_v2_beta1 − pbo_v2_beta1 | -0.0012 ± 0.0032 | 2/3 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 0.0017 ± 0.0014 | 0/3 |
| ours_v2_beta1 − bope | -0.1424 ± 0.0040 | 3/3 |
| sim_design_composite_v2_beta1 − pbo_v2_beta1 | -0.0029 ± 0.0020 | 2/3 |

### lifted_interior: λ = 1, lifted d=10, noise rule target 0.3 (s = 0.01644), u_opt = -0.21167

| Method | seeds | N_S / N_O / N_D (mean) | regret @20 | @40 | final @60 (mean ± SE) | median | foregone O | foregone D | median gap/s O | D | slope Û | slope ĝĥ | slope â | corr â | corr Û | wall s | fits not converged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 3 (0,1,2) | 52 / 60.0 / 0.0 | 0.1700 ± 0.0671 | 0.1570 ± 0.0451 | 0.2127 ± 0.0424 | 0.1721 | – | – | – | – | – | – | – | – | – | 167 | 0.0 |
| ours_v2_beta1 | 3 (0,1,2) | 30 / 6.7 / 53.3 | 0.0346 ± 0.0077 | 0.0407 ± 0.0111 | 0.0332 ± 0.0185 | 0.0169 | – | – | – | – | 0.24 | 0.39 | 0.16 | 0.50 | 0.67 | 44 | 0.0 |
| ours_v2_beta1_exacth | 3 (0,1,2) | 0 / 4.0 / 56.0 | 0.0518 ± 0.0121 | 0.0222 ± 0.0066 | 0.0160 ± 0.0014 | 0.0146 | – | – | – | – | 0.28 | 0.28 | 0.23 | 0.52 | 0.66 | 19 | 0.0 |
| pbo_eubo | 3 (0,1,2) | 0 / 0.0 / 60.0 | 0.0949 ± 0.0259 | 0.0424 ± 0.0048 | 0.0317 ± 0.0085 | 0.0334 | – | – | – | – | – | – | – | – | 0.42 | 39 | 0.0 |
| pbo_v2_beta1 | 3 (0,1,2) | 0 / 0.0 / 60.0 | 0.0767 ± 0.0128 | 0.0312 ± 0.0085 | 0.0202 ± 0.0037 | 0.0192 | – | – | – | – | 0.28 | – | – | – | 0.81 | 7 | 0.0 |
| sim_design_composite_v2_beta1 | 3 (0,1,2) | 26 / 0.0 / 60.0 | 0.0655 ± 0.0107 | 0.0299 ± 0.0039 | 0.0102 ± 0.0042 | 0.0076 | – | – | – | – | 0.36 | 0.32 | 0.37 | 0.78 | 0.83 | 40 | 0.0 |
| sim_design_composite_v2_beta1_exacth | 3 (0,1,2) | 0 / 0.0 / 60.0 | 0.0540 ± 0.0164 | 0.0364 ± 0.0105 | 0.0438 ± 0.0134 | 0.0517 | – | – | – | – | 0.36 | 0.29 | 0.36 | 0.75 | 0.81 | 20 | 0.0 |

| comparison (final regret, paired by seed; negative = first better) | mean diff ± SE | first better in |
| --- | --- | --- |
| ours_v2_beta1 − pbo_v2_beta1 | 0.0131 ± 0.0196 | 1/3 |
| ours_v2_beta1 − pbo_eubo | 0.0016 ± 0.0122 | 2/3 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | 0.0231 ± 0.0145 | 0/3 |
| ours_v2_beta1 − bope | -0.1795 ± 0.0239 | 3/3 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | -0.0042 ± 0.0025 | 2/3 |
| ours_v2_beta1_exacth − ours_v2_beta1 | -0.0173 ± 0.0194 | 2/3 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | -0.0279 ± 0.0148 | 2/3 |
| sim_design_composite_v2_beta1 − pbo_v2_beta1 | -0.0100 ± 0.0054 | 3/3 |

### lifted_interior: λ = 1, lifted d=20, noise rule target 0.3 (s = 0.01644), u_opt = -0.19928

| Method | seeds | N_S / N_O / N_D (mean) | regret @20 | @40 | final @60 (mean ± SE) | median | foregone O | foregone D | median gap/s O | D | slope Û | slope ĝĥ | slope â | corr â | corr Û | wall s | fits not converged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 3 (0,1,2) | 72 / 60.0 / 0.0 | 0.0983 ± 0.0325 | 0.1433 ± 0.0252 | 0.1854 ± 0.0131 | 0.1947 | – | – | – | – | – | – | – | – | – | 227 | 0.0 |
| ours_v2_beta1 | 3 (0,1,2) | 45 / 8.0 / 52.0 | 0.0509 ± 0.0033 | 0.0568 ± 0.0078 | 0.0308 ± 0.0098 | 0.0375 | – | – | – | – | 0.22 | 0.47 | 0.14 | 0.44 | 0.61 | 25 | 0.0 |
| ours_v2_beta1_exacth | 3 (0,1,2) | 0 / 5.3 / 54.7 | 0.0564 ± 0.0055 | 0.0497 ± 0.0043 | 0.0450 ± 0.0091 | 0.0422 | – | – | – | – | 0.28 | 0.44 | 0.24 | 0.65 | 0.73 | 16 | 0.0 |
| pbo_eubo | 3 (0,1,2) | 0 / 0.0 / 60.0 | 0.0857 ± 0.0237 | 0.0610 ± 0.0079 | 0.0768 ± 0.0097 | 0.0783 | – | – | – | – | – | – | – | – | 0.24 | 31 | 3.0 |
| pbo_v2_beta1 | 3 (0,1,2) | 0 / 0.0 / 60.0 | 0.1057 ± 0.0007 | 0.0769 ± 0.0099 | 0.0511 ± 0.0192 | 0.0556 | – | – | – | – | 0.17 | – | – | – | 0.53 | 8 | 0.0 |
| sim_design_composite_v2_beta1 | 3 (0,1,2) | 44 / 0.0 / 60.0 | 0.1065 ± 0.0258 | 0.0442 ± 0.0060 | 0.0467 ± 0.0060 | 0.0460 | – | – | – | – | 0.18 | 0.43 | 0.10 | 0.41 | 0.57 | 22 | 0.0 |
| sim_design_composite_v2_beta1_exacth | 3 (0,1,2) | 0 / 0.0 / 60.0 | 0.1076 ± 0.0059 | 0.0912 ± 0.0123 | 0.0596 ± 0.0056 | 0.0594 | – | – | – | – | 0.20 | 0.35 | 0.17 | 0.56 | 0.63 | 20 | 0.0 |

| comparison (final regret, paired by seed; negative = first better) | mean diff ± SE | first better in |
| --- | --- | --- |
| ours_v2_beta1 − pbo_v2_beta1 | -0.0203 ± 0.0284 | 2/3 |
| ours_v2_beta1 − pbo_eubo | -0.0461 ± 0.0026 | 3/3 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | -0.0159 ± 0.0069 | 3/3 |
| ours_v2_beta1 − bope | -0.1546 ± 0.0178 | 3/3 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | -0.0061 ± 0.0108 | 2/3 |
| ours_v2_beta1_exacth − ours_v2_beta1 | 0.0142 ± 0.0188 | 1/3 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | -0.0146 ± 0.0133 | 2/3 |
| sim_design_composite_v2_beta1 − pbo_v2_beta1 | -0.0043 ± 0.0220 | 1/3 |

### lifted_interior: λ = 1, lifted d=50, noise rule target 0.3 (s = 0.01644), u_opt = -0.19441

| Method | seeds | N_S / N_O / N_D (mean) | regret @20 | @40 | final @60 (mean ± SE) | median | foregone O | foregone D | median gap/s O | D | slope Û | slope ĝĥ | slope â | corr â | corr Û | wall s | fits not converged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| bope | 3 (0,1,2) | 132 / 60.0 / 0.0 | 0.1222 ± 0.0342 | 0.1864 ± 0.0343 | 0.2100 ± 0.0534 | 0.1790 | – | – | – | – | – | – | – | – | – | 360 | 0.0 |
| ours_v2_beta1 | 2 (0,1) | 103 / 11.0 / 49.0 | 0.0861 ± 0.0141 | 0.0781 ± 0.0121 | 0.0783 ± 0.0276 | 0.0783 | – | – | – | – | 0.10 | 0.46 | 0.06 | 0.23 | 0.42 | 37 | 0.0 |
| ours_v2_beta1_exacth | 2 (0,1) | 0 / 10.5 / 49.5 | 0.1540 ± 0.0488 | 0.0950 ± 0.0075 | 0.0903 ± 0.0251 | 0.0903 | – | – | – | – | 0.17 | 0.29 | 0.16 | 0.39 | 0.45 | 18 | 0.0 |
| pbo_v2_beta1 | 2 (0,1) | 0 / 0.0 / 60.0 | 0.1001 ± 0.0081 | 0.0913 ± 0.0120 | 0.0780 ± 0.0093 | 0.0780 | – | – | – | – | 0.13 | – | – | – | 0.61 | 7 | 0.0 |
| sim_design_composite_v2_beta1 | 2 (0,1) | 102 / 0.0 / 60.0 | 0.1044 ± 0.0057 | 0.0815 ± 0.0023 | 0.0942 ± 0.0120 | 0.0942 | – | – | – | – | 0.12 | 0.26 | 0.10 | 0.31 | 0.39 | 37 | 0.0 |
| sim_design_composite_v2_beta1_exacth | 2 (0,1) | 0 / 0.0 / 60.0 | 0.0896 ± 0.0230 | 0.0891 ± 0.0065 | 0.0857 ± 0.0009 | 0.0857 | – | – | – | – | 0.16 | 0.36 | 0.14 | 0.60 | 0.63 | 15 | 0.0 |

| comparison (final regret, paired by seed; negative = first better) | mean diff ± SE | first better in |
| --- | --- | --- |
| ours_v2_beta1 − pbo_v2_beta1 | 0.0003 ± 0.0370 | 1/2 |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | -0.0160 ± 0.0396 | 1/2 |
| ours_v2_beta1 − bope | -0.1472 ± 0.1162 | 2/2 |
| ours_v2_beta1_exacth − pbo_v2_beta1 | 0.0122 ± 0.0158 | 1/2 |
| ours_v2_beta1_exacth − ours_v2_beta1 | 0.0120 ± 0.0528 | 1/2 |
| ours_v2_beta1_exacth − sim_design_composite_v2_beta1_exacth | 0.0046 ± 0.0242 | 1/2 |
| sim_design_composite_v2_beta1 − pbo_v2_beta1 | 0.0162 ± 0.0026 | 0/2 |

### lifted_interior_NS10d: λ = 1, lifted d=20, noise rule target 0.3 (s = 0.01644), u_opt = -0.19928

| Method | seeds | N_S / N_O / N_D (mean) | regret @20 | @40 | final @60 (mean ± SE) | median | foregone O | foregone D | median gap/s O | D | slope Û | slope ĝĥ | slope â | corr â | corr Û | wall s | fits not converged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ours_v2_beta1 | 3 (0,1,2) | 200 / 9.7 / 50.3 | 0.0541 ± 0.0093 | 0.0484 ± 0.0051 | 0.0388 ± 0.0084 | 0.0355 | – | – | – | – | 0.15 | 0.38 | 0.09 | 0.44 | 0.60 | 65 | 0.0 |
| sim_design_composite_v2_beta1 | 3 (0,1,2) | 200 / 0.0 / 60.0 | 0.0551 ± 0.0154 | 0.0734 ± 0.0150 | 0.0430 ± 0.0147 | 0.0410 | – | – | – | – | 0.22 | 0.50 | 0.14 | 0.55 | 0.66 | 63 | 0.0 |

| comparison (final regret, paired by seed; negative = first better) | mean diff ± SE | first better in |
| --- | --- | --- |
| ours_v2_beta1 − sim_design_composite_v2_beta1 | -0.0041 ± 0.0230 | 2/3 |
