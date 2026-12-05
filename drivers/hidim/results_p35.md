# Hidim pilot results (regret / s at n = 100; mean ± SE over seeds)


## HD_CEC_p35

| arm | n | regret | median | regret_gh | regret_a | collapses (>50 s) | code |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Joint+S | 10 | 1.53 ± 0.27 | 1.32 | 1.70 ± 0.36 | -0.17 ± 0.17 | 0 | 0099f9fa7b2ea494 |
| Staged+S | 10 | 1.57 ± 0.17 | 1.38 | 1.57 ± 0.27 | -0.00 ± 0.19 | 0 | 76212eed784d0998 |
| PBO+S | 10 | 3.01 ± 0.14 | 3.15 | 3.11 ± 0.25 | -0.10 ± 0.24 | 0 | 0099f9fa7b2ea494 |
| Joint | 10 | 6.34 ± 0.69 | 7.49 | -1.31 ± 0.38 | 7.66 ± 1.06 | 0 | 0099f9fa7b2ea494 |
| Staged | 10 | 9.31 ± 0.45 | 9.54 | -3.13 ± 0.22 | 12.44 ± 0.61 | 0 | 76212eed784d0998 |
| PBO | 10 | 3.50 ± 0.18 | 3.78 | 3.37 ± 0.20 | 0.13 ± 0.19 | 0 | 0099f9fa7b2ea494 |

### HD_CEC_p35: paired by seed

| comparison (Δ = other − MOCHI) | n | mean Δ ± SE | median Δ | wins | p (one-sided exact) | top-2 share |
| --- | --- | --- | --- | --- | --- | --- |
| PBO+S − Joint+S | 10 | 1.48 ± 0.37 | 2.00 | 9/10 | 0.0049 | 0.30 |
| PBO+S − Staged+S | 10 | 1.44 ± 0.20 | 1.56 | 10/10 | 0.0010 | 0.28 |
| PBO − Joint | 10 | -2.84 ± 0.82 | -3.69 | 2/10 | 0.9932 | nan |
| PBO − Staged | 10 | -5.81 ± 0.50 | -5.67 | 0/10 | 1.0000 | nan |
| Staged+S − Joint+S | 10 | 0.04 ± 0.38 | 0.20 | 6/10 | 0.3125 | 6.90 |
| Joint+S − Staged+S | 10 | -0.04 ± 0.38 | -0.20 | 4/10 | 0.7217 | nan |
| Staged − Joint | 10 | 2.97 ± 0.84 | 2.52 | 9/10 | 0.0029 | 0.45 |
| Joint − Staged | 10 | -2.97 ± 0.84 | -2.52 | 1/10 | 0.9980 | nan |
