# Hidim pilot results (regret / s at n = 100; mean ± SE over seeds)


## HD_MAZDA_SCA

| arm | n | regret | median | regret_gh | regret_a | collapses (>50 s) | code |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Joint+S | 10 | 3.43 ± 0.23 | 3.40 | 2.89 ± 0.12 | 0.53 ± 0.19 | 0 | 0099f9fa7b2ea494 |
| Staged+S | 10 | 6.08 ± 1.12 | 4.83 | 5.97 ± 1.10 | 0.11 ± 0.03 | 0 | 76212eed784d0998 |
| PBO+S | 10 | 13.36 ± 0.57 | 14.04 | 12.74 ± 0.54 | 0.62 ± 0.19 | 0 | 0099f9fa7b2ea494 |
| Joint | 10 | 12.71 ± 1.07 | 13.94 | 5.26 ± 0.52 | 7.45 ± 1.12 | 0 | 0099f9fa7b2ea494 |
| Staged | 10 | 9.75 ± 0.90 | 9.79 | 6.66 ± 1.09 | 3.08 ± 0.82 | 0 | 76212eed784d0998 |
| PBO | 10 | 14.47 ± 0.39 | 14.34 | 13.77 ± 0.28 | 0.70 ± 0.23 | 0 | 0099f9fa7b2ea494 |

### HD_MAZDA_SCA: paired by seed

| comparison (Δ = other − MOCHI) | n | mean Δ ± SE | median Δ | wins | p (one-sided exact) | top-2 share |
| --- | --- | --- | --- | --- | --- | --- |
| PBO+S − Joint+S | 10 | 9.94 ± 0.48 | 10.47 | 10/10 | 0.0010 | 0.23 |
| PBO+S − Staged+S | 10 | 7.29 ± 1.50 | 8.56 | 9/10 | 0.0029 | 0.31 |
| PBO − Joint | 10 | 1.76 ± 1.17 | 1.81 | 6/10 | 0.1377 | 0.77 |
| PBO − Staged | 10 | 4.72 ± 1.04 | 5.68 | 9/10 | 0.0029 | 0.36 |
| Staged+S − Joint+S | 10 | 2.65 ± 1.27 | 0.97 | 7/10 | 0.0654 | 0.74 |
| Joint+S − Staged+S | 10 | -2.65 ± 1.27 | -0.97 | 3/10 | 0.9473 | nan |
| Staged − Joint | 10 | -2.96 ± 1.08 | -3.30 | 3/10 | 0.9902 | nan |
| Joint − Staged | 10 | 2.96 ± 1.08 | 3.30 | 7/10 | 0.0137 | 0.49 |
