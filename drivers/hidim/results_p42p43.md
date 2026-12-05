# Hidim pilot results (regret / s at n = 100; mean ± SE over seeds)


## HD_CEC_p42

| arm | n | regret | median | regret_gh | regret_a | collapses (>50 s) | code |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Joint+S | 10 | 3.89 ± 0.32 | 3.66 | 3.65 ± 0.31 | 0.23 ± 0.06 | 0 | 0099f9fa7b2ea494 |
| Staged+S | 10 | 5.15 ± 0.31 | 5.08 | 5.03 ± 0.33 | 0.13 ± 0.06 | 0 | 76212eed784d0998 |
| PBO+S | 10 | 6.18 ± 0.46 | 5.92 | 5.93 ± 0.44 | 0.25 ± 0.08 | 0 | 0099f9fa7b2ea494 |
| Joint | 10 | 5.39 ± 0.39 | 4.89 | 4.79 ± 0.29 | 0.61 ± 0.16 | 0 | 0099f9fa7b2ea494 |
| Staged | 10 | 5.03 ± 0.45 | 4.55 | 4.65 ± 0.33 | 0.38 ± 0.13 | 0 | 76212eed784d0998 |
| PBO | 10 | 6.85 ± 0.38 | 6.75 | 6.27 ± 0.26 | 0.58 ± 0.24 | 0 | 0099f9fa7b2ea494 |

### HD_CEC_p42: paired by seed

| comparison (Δ = other − MOCHI) | n | mean Δ ± SE | median Δ | wins | p (one-sided exact) | top-2 share |
| --- | --- | --- | --- | --- | --- | --- |
| PBO+S − Joint+S | 10 | 2.29 ± 0.63 | 2.48 | 9/10 | 0.0049 | 0.41 |
| PBO+S − Staged+S | 10 | 1.03 ± 0.66 | 1.26 | 6/10 | 0.0801 | 0.66 |
| PBO − Joint | 10 | 1.46 ± 0.61 | 1.79 | 7/10 | 0.0244 | 0.52 |
| PBO − Staged | 10 | 1.81 ± 0.58 | 1.64 | 9/10 | 0.0098 | 0.48 |
| Staged+S − Joint+S | 10 | 1.27 ± 0.43 | 1.11 | 9/10 | 0.0137 | 0.51 |
| Joint+S − Staged+S | 10 | -1.27 ± 0.43 | -1.11 | 1/10 | 0.9902 | nan |
| Staged − Joint | 10 | -0.36 ± 0.51 | -0.40 | 3/10 | 0.8623 | nan |
| Joint − Staged | 10 | 0.36 ± 0.51 | 0.40 | 7/10 | 0.1611 | 1.38 |

## HD_CEC_p43

| arm | n | regret | median | regret_gh | regret_a | collapses (>50 s) | code |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Joint+S | 10 | 4.98 ± 0.41 | 4.93 | 4.29 ± 0.42 | 0.69 ± 0.19 | 0 | 0099f9fa7b2ea494 |
| Staged+S | 10 | 6.08 ± 0.67 | 5.87 | 5.68 ± 0.68 | 0.41 ± 0.12 | 0 | 76212eed784d0998 |
| PBO+S | 10 | 6.53 ± 0.45 | 6.17 | 6.20 ± 0.45 | 0.33 ± 0.10 | 0 | 0099f9fa7b2ea494 |
| Joint | 10 | 5.69 ± 0.41 | 5.81 | 3.86 ± 0.18 | 1.83 ± 0.37 | 0 | 0099f9fa7b2ea494 |
| Staged | 10 | 5.97 ± 0.46 | 5.92 | 4.28 ± 0.33 | 1.69 ± 0.33 | 0 | 76212eed784d0998 |
| PBO | 10 | 6.58 ± 0.23 | 6.81 | 5.69 ± 0.23 | 0.89 ± 0.14 | 0 | 0099f9fa7b2ea494 |

### HD_CEC_p43: paired by seed

| comparison (Δ = other − MOCHI) | n | mean Δ ± SE | median Δ | wins | p (one-sided exact) | top-2 share |
| --- | --- | --- | --- | --- | --- | --- |
| PBO+S − Joint+S | 10 | 1.55 ± 0.59 | 1.22 | 9/10 | 0.0137 | 0.51 |
| PBO+S − Staged+S | 10 | 0.45 ± 0.92 | 0.33 | 5/10 | 0.3477 | 1.84 |
| PBO − Joint | 10 | 0.89 ± 0.33 | 0.68 | 9/10 | 0.0068 | 0.55 |
| PBO − Staged | 10 | 0.62 ± 0.42 | 0.34 | 7/10 | 0.0967 | 0.84 |
| Staged+S − Joint+S | 10 | 1.10 ± 0.94 | 1.66 | 7/10 | 0.1377 | 0.82 |
| Joint+S − Staged+S | 10 | -1.10 ± 0.94 | -1.66 | 3/10 | 0.8838 | nan |
| Staged − Joint | 10 | 0.28 ± 0.47 | 0.37 | 6/10 | 0.2461 | 1.56 |
| Joint − Staged | 10 | -0.28 ± 0.47 | -0.37 | 4/10 | 0.7842 | nan |

### Pooled (per-seed mean over tasks)

| comparison (Δ = other − MOCHI) | n | mean Δ ± SE | median Δ | wins | p (one-sided exact) | top-2 share |
| --- | --- | --- | --- | --- | --- | --- |
| PBO+S − Joint+S | 10 | 1.92 ± 0.40 | 1.94 | 9/10 | 0.0020 | 0.37 |
| PBO+S − Staged+S | 10 | 0.74 ± 0.52 | 0.46 | 6/10 | 0.1611 | 0.78 |
| PBO − Joint | 10 | 1.17 ± 0.39 | 1.12 | 8/10 | 0.0098 | 0.49 |
| PBO − Staged | 10 | 1.22 ± 0.42 | 0.60 | 10/10 | 0.0010 | 0.53 |
| Staged+S − Joint+S | 10 | 1.18 ± 0.47 | 1.47 | 7/10 | 0.0244 | 0.48 |
| Joint+S − Staged+S | 10 | -1.18 ± 0.47 | -1.47 | 3/10 | 0.9814 | nan |
| Staged − Joint | 10 | -0.04 ± 0.36 | -0.01 | 5/10 | 0.5771 | nan |
| Joint − Staged | 10 | 0.04 ± 0.36 | 0.01 | 5/10 | 0.4609 | 7.63 |

### Pooled without HD_CEC_p42

| comparison (Δ = other − MOCHI) | n | mean Δ ± SE | median Δ | wins | p (one-sided exact) | top-2 share |
| --- | --- | --- | --- | --- | --- | --- |
| PBO+S − Joint+S | 10 | 1.55 ± 0.59 | 1.22 | 9/10 | 0.0137 | 0.51 |
| PBO+S − Staged+S | 10 | 0.45 ± 0.92 | 0.33 | 5/10 | 0.3477 | 1.84 |
| PBO − Joint | 10 | 0.89 ± 0.33 | 0.68 | 9/10 | 0.0068 | 0.55 |
| PBO − Staged | 10 | 0.62 ± 0.42 | 0.34 | 7/10 | 0.0967 | 0.84 |
| Staged+S − Joint+S | 10 | 1.10 ± 0.94 | 1.66 | 7/10 | 0.1377 | 0.82 |
| Joint+S − Staged+S | 10 | -1.10 ± 0.94 | -1.66 | 3/10 | 0.8838 | nan |
| Staged − Joint | 10 | 0.28 ± 0.47 | 0.37 | 6/10 | 0.2461 | 1.56 |
| Joint − Staged | 10 | -0.28 ± 0.47 | -0.37 | 4/10 | 0.7842 | nan |

### Pooled without HD_CEC_p43

| comparison (Δ = other − MOCHI) | n | mean Δ ± SE | median Δ | wins | p (one-sided exact) | top-2 share |
| --- | --- | --- | --- | --- | --- | --- |
| PBO+S − Joint+S | 10 | 2.29 ± 0.63 | 2.48 | 9/10 | 0.0049 | 0.41 |
| PBO+S − Staged+S | 10 | 1.03 ± 0.66 | 1.26 | 6/10 | 0.0801 | 0.66 |
| PBO − Joint | 10 | 1.46 ± 0.61 | 1.79 | 7/10 | 0.0244 | 0.52 |
| PBO − Staged | 10 | 1.81 ± 0.58 | 1.64 | 9/10 | 0.0098 | 0.48 |
| Staged+S − Joint+S | 10 | 1.27 ± 0.43 | 1.11 | 9/10 | 0.0137 | 0.51 |
| Joint+S − Staged+S | 10 | -1.27 ± 0.43 | -1.11 | 1/10 | 0.9902 | nan |
| Staged − Joint | 10 | -0.36 ± 0.51 | -0.40 | 3/10 | 0.8623 | nan |
| Joint − Staged | 10 | 0.36 ± 0.51 | 0.40 | 7/10 | 0.1611 | 1.38 |
