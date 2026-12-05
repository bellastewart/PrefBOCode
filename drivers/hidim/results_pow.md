# Hidim pilot results (regret / s at n = 100; mean ± SE over seeds)


## HD_CEC_p40

| arm | n | regret | median | regret_gh | regret_a | collapses (>50 s) | code |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Joint+S | 10 | 3.03 ± 0.30 | 2.52 | 2.89 ± 0.29 | 0.15 ± 0.03 | 0 | 0099f9fa7b2ea494 |
| Staged+S | 10 | 4.40 ± 0.60 | 4.06 | 4.25 ± 0.61 | 0.15 ± 0.04 | 0 | 76212eed784d0998 |
| PBO+S | 10 | 4.70 ± 0.40 | 4.63 | 4.38 ± 0.44 | 0.33 ± 0.09 | 0 | 0099f9fa7b2ea494 |
| Joint | 10 | 4.72 ± 0.48 | 4.49 | 3.54 ± 0.35 | 1.18 ± 0.36 | 0 | 0099f9fa7b2ea494 |
| Staged | 10 | 6.10 ± 1.17 | 4.76 | 3.34 ± 0.26 | 2.77 ± 1.32 | 0 | 76212eed784d0998 |
| PBO | 10 | 4.78 ± 0.38 | 4.62 | 4.40 ± 0.36 | 0.38 ± 0.10 | 0 | 0099f9fa7b2ea494 |

### HD_CEC_p40: paired by seed

| comparison (Δ = other − MOCHI) | n | mean Δ ± SE | median Δ | wins | p (one-sided exact) | top-2 share |
| --- | --- | --- | --- | --- | --- | --- |
| PBO+S − Joint+S | 10 | 1.67 ± 0.54 | 1.38 | 8/10 | 0.0049 | 0.49 |
| PBO+S − Staged+S | 10 | 0.30 ± 0.73 | 0.30 | 7/10 | 0.2783 | 2.24 |
| PBO − Joint | 10 | 0.05 ± 0.49 | -0.17 | 4/10 | 0.5391 | 8.81 |
| PBO − Staged | 10 | -1.32 ± 0.99 | -1.32 | 3/10 | 0.9199 | nan |
| Staged+S − Joint+S | 10 | 1.37 ± 0.42 | 1.21 | 9/10 | 0.0029 | 0.48 |
| Joint+S − Staged+S | 10 | -1.37 ± 0.42 | -1.21 | 1/10 | 0.9980 | nan |
| Staged − Joint | 10 | 1.38 ± 1.18 | 0.89 | 7/10 | 0.1377 | 0.99 |
| Joint − Staged | 10 | -1.38 ± 1.18 | -0.89 | 3/10 | 0.8838 | nan |

## HD_CEC_p41

| arm | n | regret | median | regret_gh | regret_a | collapses (>50 s) | code |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Joint+S | 10 | 1.94 ± 0.17 | 1.80 | 1.82 ± 0.28 | 0.11 ± 0.14 | 0 | 0099f9fa7b2ea494 |
| Staged+S | 10 | 1.89 ± 0.13 | 1.95 | 1.54 ± 0.22 | 0.35 ± 0.18 | 0 | 76212eed784d0998 |
| PBO+S | 10 | 4.36 ± 0.30 | 4.07 | 3.82 ± 0.28 | 0.54 ± 0.22 | 0 | 0099f9fa7b2ea494 |
| Joint | 10 | 5.07 ± 0.42 | 4.93 | 1.71 ± 0.27 | 3.36 ± 0.52 | 0 | 0099f9fa7b2ea494 |
| Staged | 10 | 3.32 ± 0.35 | 2.94 | 0.92 ± 0.25 | 2.40 ± 0.44 | 0 | 76212eed784d0998 |
| PBO | 10 | 4.78 ± 0.45 | 4.56 | 4.48 ± 0.51 | 0.30 ± 0.14 | 0 | 0099f9fa7b2ea494 |

### HD_CEC_p41: paired by seed

| comparison (Δ = other − MOCHI) | n | mean Δ ± SE | median Δ | wins | p (one-sided exact) | top-2 share |
| --- | --- | --- | --- | --- | --- | --- |
| PBO+S − Joint+S | 10 | 2.42 ± 0.25 | 2.45 | 10/10 | 0.0010 | 0.29 |
| PBO+S − Staged+S | 10 | 2.47 ± 0.37 | 2.24 | 10/10 | 0.0010 | 0.35 |
| PBO − Joint | 10 | -0.28 ± 0.68 | 0.06 | 5/10 | 0.5771 | nan |
| PBO − Staged | 10 | 1.46 ± 0.36 | 1.43 | 9/10 | 0.0029 | 0.43 |
| Staged+S − Joint+S | 10 | -0.04 ± 0.20 | 0.09 | 6/10 | 0.4609 | nan |
| Joint+S − Staged+S | 10 | 0.04 ± 0.20 | -0.09 | 4/10 | 0.5771 | 4.19 |
| Staged − Joint | 10 | -1.75 ± 0.55 | -2.28 | 2/10 | 0.9902 | nan |
| Joint − Staged | 10 | 1.75 ± 0.55 | 2.28 | 8/10 | 0.0137 | 0.40 |

### Pooled (per-seed mean over tasks)

| comparison (Δ = other − MOCHI) | n | mean Δ ± SE | median Δ | wins | p (one-sided exact) | top-2 share |
| --- | --- | --- | --- | --- | --- | --- |
| PBO+S − Joint+S | 10 | 2.05 ± 0.26 | 2.05 | 10/10 | 0.0010 | 0.31 |
| PBO+S − Staged+S | 10 | 1.38 ± 0.39 | 1.48 | 9/10 | 0.0098 | 0.41 |
| PBO − Joint | 10 | -0.11 ± 0.39 | 0.11 | 5/10 | 0.5771 | nan |
| PBO − Staged | 10 | 0.07 ± 0.48 | 0.40 | 6/10 | 0.1875 | 4.37 |
| Staged+S − Joint+S | 10 | 0.66 ± 0.24 | 0.66 | 8/10 | 0.0098 | 0.55 |
| Joint+S − Staged+S | 10 | -0.66 ± 0.24 | -0.66 | 2/10 | 0.9932 | nan |
| Staged − Joint | 10 | -0.18 ± 0.73 | -1.00 | 4/10 | 0.8838 | nan |
| Joint − Staged | 10 | 0.18 ± 0.73 | 1.00 | 6/10 | 0.1377 | 2.59 |

### Pooled without HD_CEC_p40

| comparison (Δ = other − MOCHI) | n | mean Δ ± SE | median Δ | wins | p (one-sided exact) | top-2 share |
| --- | --- | --- | --- | --- | --- | --- |
| PBO+S − Joint+S | 10 | 2.42 ± 0.25 | 2.45 | 10/10 | 0.0010 | 0.29 |
| PBO+S − Staged+S | 10 | 2.47 ± 0.37 | 2.24 | 10/10 | 0.0010 | 0.35 |
| PBO − Joint | 10 | -0.28 ± 0.68 | 0.06 | 5/10 | 0.5771 | nan |
| PBO − Staged | 10 | 1.46 ± 0.36 | 1.43 | 9/10 | 0.0029 | 0.43 |
| Staged+S − Joint+S | 10 | -0.04 ± 0.20 | 0.09 | 6/10 | 0.4609 | nan |
| Joint+S − Staged+S | 10 | 0.04 ± 0.20 | -0.09 | 4/10 | 0.5771 | 4.19 |
| Staged − Joint | 10 | -1.75 ± 0.55 | -2.28 | 2/10 | 0.9902 | nan |
| Joint − Staged | 10 | 1.75 ± 0.55 | 2.28 | 8/10 | 0.0137 | 0.40 |

### Pooled without HD_CEC_p41

| comparison (Δ = other − MOCHI) | n | mean Δ ± SE | median Δ | wins | p (one-sided exact) | top-2 share |
| --- | --- | --- | --- | --- | --- | --- |
| PBO+S − Joint+S | 10 | 1.67 ± 0.54 | 1.38 | 8/10 | 0.0049 | 0.49 |
| PBO+S − Staged+S | 10 | 0.30 ± 0.73 | 0.30 | 7/10 | 0.2783 | 2.24 |
| PBO − Joint | 10 | 0.05 ± 0.49 | -0.17 | 4/10 | 0.5391 | 8.81 |
| PBO − Staged | 10 | -1.32 ± 0.99 | -1.32 | 3/10 | 0.9199 | nan |
| Staged+S − Joint+S | 10 | 1.37 ± 0.42 | 1.21 | 9/10 | 0.0029 | 0.48 |
| Joint+S − Staged+S | 10 | -1.37 ± 0.42 | -1.21 | 1/10 | 0.9980 | nan |
| Staged − Joint | 10 | 1.38 ± 1.18 | 0.89 | 7/10 | 0.1377 | 0.99 |
| Joint − Staged | 10 | -1.38 ± 1.18 | -0.89 | 3/10 | 0.8838 | nan |
