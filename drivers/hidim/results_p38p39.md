# Hidim pilot results (regret / s at n = 100; mean ± SE over seeds)


## HD_CEC_p38

| arm | n | regret | median | regret_gh | regret_a | collapses (>50 s) | code |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Joint+S | 10 | 2.22 ± 0.19 | 2.07 | 1.94 ± 0.17 | 0.28 ± 0.09 | 0 | 0099f9fa7b2ea494 |
| Staged+S | 10 | 2.21 ± 0.13 | 2.06 | 1.91 ± 0.18 | 0.29 ± 0.15 | 0 | 76212eed784d0998 |
| PBO+S | 10 | 5.08 ± 0.38 | 4.88 | 4.77 ± 0.32 | 0.31 ± 0.21 | 0 | 0099f9fa7b2ea494 |
| Joint | 10 | 4.34 ± 0.65 | 4.11 | 2.00 ± 0.16 | 2.34 ± 0.71 | 0 | 0099f9fa7b2ea494 |
| Staged | 10 | 4.53 ± 0.33 | 4.81 | 1.64 ± 0.25 | 2.89 ± 0.39 | 0 | 76212eed784d0998 |
| PBO | 10 | 5.08 ± 0.39 | 4.96 | 4.83 ± 0.36 | 0.26 ± 0.13 | 0 | 0099f9fa7b2ea494 |

### HD_CEC_p38: paired by seed

| comparison (Δ = other − MOCHI) | n | mean Δ ± SE | median Δ | wins | p (one-sided exact) | top-2 share |
| --- | --- | --- | --- | --- | --- | --- |
| PBO+S − Joint+S | 10 | 2.87 ± 0.48 | 2.59 | 10/10 | 0.0010 | 0.36 |
| PBO+S − Staged+S | 10 | 2.88 ± 0.39 | 2.71 | 10/10 | 0.0010 | 0.33 |
| PBO − Joint | 10 | 0.75 ± 0.81 | 1.42 | 6/10 | 0.1611 | 1.00 |
| PBO − Staged | 10 | 0.56 ± 0.53 | 0.64 | 6/10 | 0.1611 | 0.96 |
| Staged+S − Joint+S | 10 | -0.01 ± 0.27 | 0.29 | 7/10 | 0.3477 | nan |
| Joint+S − Staged+S | 10 | 0.01 ± 0.27 | -0.29 | 3/10 | 0.6875 | 24.73 |
| Staged − Joint | 10 | 0.19 ± 0.76 | 0.56 | 6/10 | 0.3477 | 3.20 |
| Joint − Staged | 10 | -0.19 ± 0.76 | -0.56 | 4/10 | 0.6875 | nan |

## HD_CEC_p39

| arm | n | regret | median | regret_gh | regret_a | collapses (>50 s) | code |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Joint+S | 10 | 1.93 ± 0.07 | 2.06 | 1.81 ± 0.09 | 0.12 ± 0.05 | 0 | 0099f9fa7b2ea494 |
| Staged+S | 10 | 2.69 ± 0.33 | 2.22 | 2.38 ± 0.35 | 0.31 ± 0.11 | 0 | 76212eed784d0998 |
| PBO+S | 10 | 4.76 ± 0.47 | 4.62 | 4.46 ± 0.39 | 0.30 ± 0.20 | 0 | 0099f9fa7b2ea494 |
| Joint | 10 | 4.25 ± 0.47 | 3.54 | 2.82 ± 0.24 | 1.43 ± 0.50 | 0 | 0099f9fa7b2ea494 |
| Staged | 10 | 5.87 ± 0.99 | 6.13 | 2.22 ± 0.66 | 3.65 ± 0.70 | 0 | 76212eed784d0998 |
| PBO | 10 | 4.97 ± 0.44 | 4.98 | 4.73 ± 0.42 | 0.24 ± 0.14 | 0 | 0099f9fa7b2ea494 |

### HD_CEC_p39: paired by seed

| comparison (Δ = other − MOCHI) | n | mean Δ ± SE | median Δ | wins | p (one-sided exact) | top-2 share |
| --- | --- | --- | --- | --- | --- | --- |
| PBO+S − Joint+S | 10 | 2.83 ± 0.51 | 2.55 | 10/10 | 0.0010 | 0.36 |
| PBO+S − Staged+S | 10 | 2.07 ± 0.53 | 1.32 | 10/10 | 0.0010 | 0.44 |
| PBO − Joint | 10 | 0.72 ± 0.56 | 0.32 | 6/10 | 0.1875 | 0.98 |
| PBO − Staged | 10 | -0.90 ± 1.01 | -0.53 | 4/10 | 0.6152 | nan |
| Staged+S − Joint+S | 10 | 0.76 ± 0.32 | 0.46 | 9/10 | 0.0049 | 0.67 |
| Joint+S − Staged+S | 10 | -0.76 ± 0.32 | -0.46 | 1/10 | 0.9971 | nan |
| Staged − Joint | 10 | 1.62 ± 1.16 | 1.26 | 6/10 | 0.1162 | 0.89 |
| Joint − Staged | 10 | -1.62 ± 1.16 | -1.26 | 4/10 | 0.9033 | nan |

### Pooled (per-seed mean over tasks)

| comparison (Δ = other − MOCHI) | n | mean Δ ± SE | median Δ | wins | p (one-sided exact) | top-2 share |
| --- | --- | --- | --- | --- | --- | --- |
| PBO+S − Joint+S | 10 | 2.85 ± 0.49 | 2.57 | 10/10 | 0.0010 | 0.36 |
| PBO+S − Staged+S | 10 | 2.47 ± 0.43 | 2.00 | 10/10 | 0.0010 | 0.38 |
| PBO − Joint | 10 | 0.73 ± 0.61 | 0.67 | 6/10 | 0.1875 | 0.91 |
| PBO − Staged | 10 | -0.17 ± 0.65 | 0.05 | 6/10 | 0.3848 | nan |
| Staged+S − Joint+S | 10 | 0.37 ± 0.24 | 0.32 | 8/10 | 0.0967 | 0.81 |
| Joint+S − Staged+S | 10 | -0.37 ± 0.24 | -0.32 | 2/10 | 0.9199 | nan |
| Staged − Joint | 10 | 0.91 ± 0.81 | 1.16 | 7/10 | 0.1611 | 0.95 |
| Joint − Staged | 10 | -0.91 ± 0.81 | -1.16 | 3/10 | 0.8623 | nan |

### Pooled without HD_CEC_p38

| comparison (Δ = other − MOCHI) | n | mean Δ ± SE | median Δ | wins | p (one-sided exact) | top-2 share |
| --- | --- | --- | --- | --- | --- | --- |
| PBO+S − Joint+S | 10 | 2.83 ± 0.51 | 2.55 | 10/10 | 0.0010 | 0.36 |
| PBO+S − Staged+S | 10 | 2.07 ± 0.53 | 1.32 | 10/10 | 0.0010 | 0.44 |
| PBO − Joint | 10 | 0.72 ± 0.56 | 0.32 | 6/10 | 0.1875 | 0.98 |
| PBO − Staged | 10 | -0.90 ± 1.01 | -0.53 | 4/10 | 0.6152 | nan |
| Staged+S − Joint+S | 10 | 0.76 ± 0.32 | 0.46 | 9/10 | 0.0049 | 0.67 |
| Joint+S − Staged+S | 10 | -0.76 ± 0.32 | -0.46 | 1/10 | 0.9971 | nan |
| Staged − Joint | 10 | 1.62 ± 1.16 | 1.26 | 6/10 | 0.1162 | 0.89 |
| Joint − Staged | 10 | -1.62 ± 1.16 | -1.26 | 4/10 | 0.9033 | nan |

### Pooled without HD_CEC_p39

| comparison (Δ = other − MOCHI) | n | mean Δ ± SE | median Δ | wins | p (one-sided exact) | top-2 share |
| --- | --- | --- | --- | --- | --- | --- |
| PBO+S − Joint+S | 10 | 2.87 ± 0.48 | 2.59 | 10/10 | 0.0010 | 0.36 |
| PBO+S − Staged+S | 10 | 2.88 ± 0.39 | 2.71 | 10/10 | 0.0010 | 0.33 |
| PBO − Joint | 10 | 0.75 ± 0.81 | 1.42 | 6/10 | 0.1611 | 1.00 |
| PBO − Staged | 10 | 0.56 ± 0.53 | 0.64 | 6/10 | 0.1611 | 0.96 |
| Staged+S − Joint+S | 10 | -0.01 ± 0.27 | 0.29 | 7/10 | 0.3477 | nan |
| Joint+S − Staged+S | 10 | 0.01 ± 0.27 | -0.29 | 3/10 | 0.6875 | 24.73 |
| Staged − Joint | 10 | 0.19 ± 0.76 | 0.56 | 6/10 | 0.3477 | 3.20 |
| Joint − Staged | 10 | -0.19 ± 0.76 | -0.56 | 4/10 | 0.6875 | nan |
