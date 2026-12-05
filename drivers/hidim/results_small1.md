# Hidim pilot results (regret / s at n = 100; mean ± SE over seeds)


## HD_CEC_p44

| arm | n | regret | median | regret_gh | regret_a | collapses (>50 s) | code |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Joint+S | 10 | 5.96 ± 0.91 | 5.99 | 5.54 ± 0.89 | 0.43 ± 0.09 | 0 | 0099f9fa7b2ea494 |
| Staged+S | 10 | 6.29 ± 0.78 | 6.41 | 5.46 ± 0.82 | 0.83 ± 0.24 | 0 | 76212eed784d0998 |
| PBO+S | 10 | 8.32 ± 1.08 | 7.79 | 7.93 ± 1.09 | 0.38 ± 0.11 | 0 | 0099f9fa7b2ea494 |
| Joint | 10 | 8.31 ± 1.27 | 9.24 | 7.27 ± 1.16 | 1.04 ± 0.32 | 0 | 0099f9fa7b2ea494 |
| Staged | 10 | 8.16 ± 1.09 | 6.46 | 5.89 ± 0.85 | 2.27 ± 0.95 | 0 | 76212eed784d0998 |
| PBO | 10 | 9.66 ± 1.38 | 9.39 | 8.90 ± 1.34 | 0.76 ± 0.22 | 0 | 0099f9fa7b2ea494 |

### HD_CEC_p44: paired by seed

| comparison (Δ = other − MOCHI) | n | mean Δ ± SE | median Δ | wins | p (one-sided exact) | top-2 share |
| --- | --- | --- | --- | --- | --- | --- |
| PBO+S − Joint+S | 10 | 2.36 ± 1.55 | 1.61 | 5/10 | 0.1162 | 0.81 |
| PBO+S − Staged+S | 10 | 2.03 ± 1.39 | 2.40 | 7/10 | 0.0801 | 0.71 |
| PBO − Joint | 10 | 1.36 ± 1.70 | 2.95 | 7/10 | 0.1611 | 1.15 |
| PBO − Staged | 10 | 1.50 ± 1.76 | 1.91 | 7/10 | 0.2783 | 1.07 |
| Staged+S − Joint+S | 10 | 0.32 ± 1.50 | 1.52 | 6/10 | 0.5000 | 3.99 |
| Joint+S − Staged+S | 10 | -0.32 ± 1.50 | -1.52 | 4/10 | 0.5391 | nan |
| Staged − Joint | 10 | -0.14 ± 1.70 | 0.16 | 5/10 | 0.4609 | nan |
| Joint − Staged | 10 | 0.14 ± 1.70 | -0.16 | 5/10 | 0.5771 | 9.74 |

## HD_CEC_p6

| arm | n | regret | median | regret_gh | regret_a | collapses (>50 s) | code |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Joint+S | 10 | 0.86 ± 0.17 | 0.71 | 0.36 ± 0.06 | 0.50 ± 0.17 | 0 | 0099f9fa7b2ea494 |
| Staged+S | 7 | 0.97 ± 0.45 | 0.44 | 0.84 ± 0.47 | 0.13 ± 0.02 | 0 | 76212eed784d0998 |
| PBO+S | 10 | 2.60 ± 0.22 | 2.63 | 2.32 ± 0.17 | 0.29 ± 0.11 | 0 | 0099f9fa7b2ea494 |
| Joint | 10 | 2.28 ± 0.35 | 2.38 | 1.59 ± 0.25 | 0.70 ± 0.18 | 0 | 0099f9fa7b2ea494 |
| Staged | 8 | 1.90 ± 0.45 | 1.55 | 1.39 ± 0.36 | 0.52 ± 0.16 | 0 | 76212eed784d0998 |
| PBO | 10 | 2.54 ± 0.33 | 2.41 | 2.10 ± 0.33 | 0.44 ± 0.11 | 0 | 0099f9fa7b2ea494 |

### HD_CEC_p6: paired by seed

| comparison (Δ = other − MOCHI) | n | mean Δ ± SE | median Δ | wins | p (one-sided exact) | top-2 share |
| --- | --- | --- | --- | --- | --- | --- |
| PBO+S − Joint+S | 10 | 1.74 ± 0.28 | 1.72 | 9/10 | 0.0020 | 0.32 |
| PBO+S − Staged+S | 7 | 1.66 ± 0.58 | 1.91 | 6/7 | 0.0234 | 0.50 |
| PBO − Joint | 10 | 0.25 ± 0.57 | -0.01 | 5/10 | 0.4229 | 2.26 |
| PBO − Staged | 8 | 0.61 ± 0.73 | 0.30 | 4/8 | 0.3203 | 1.39 |
| Staged+S − Joint+S | 7 | 0.00 ± 0.54 | -0.40 | 2/7 | 0.7109 | 217.68 |
| Joint+S − Staged+S | 7 | -0.00 ± 0.54 | 0.40 | 5/7 | 0.3438 | nan |
| Staged − Joint | 8 | -0.28 ± 0.49 | -0.22 | 3/8 | 0.7266 | nan |
| Joint − Staged | 8 | 0.28 ± 0.49 | 0.22 | 5/8 | 0.3203 | 1.55 |

### Pooled (per-seed mean over tasks)

| comparison (Δ = other − MOCHI) | n | mean Δ ± SE | median Δ | wins | p (one-sided exact) | top-2 share |
| --- | --- | --- | --- | --- | --- | --- |
| PBO+S − Joint+S | 10 | 2.05 ± 0.74 | 1.71 | 7/10 | 0.0244 | 0.50 |
| PBO+S − Staged+S | 7 | 1.46 ± 0.79 | 1.83 | 5/7 | 0.0781 | 0.78 |
| PBO − Joint | 10 | 0.80 ± 0.72 | 1.05 | 8/10 | 0.1162 | 0.95 |
| PBO − Staged | 8 | 1.37 ± 1.00 | 1.15 | 5/8 | 0.1562 | 0.91 |
| Staged+S − Joint+S | 7 | 1.10 ± 0.94 | 1.26 | 6/7 | 0.0781 | 1.01 |
| Joint+S − Staged+S | 7 | -1.10 ± 0.94 | -1.26 | 1/7 | 0.9453 | nan |
| Staged − Joint | 8 | -0.75 ± 1.00 | -1.30 | 2/8 | 0.8086 | nan |
| Joint − Staged | 8 | 0.75 ± 1.00 | 1.30 | 6/8 | 0.2305 | 1.27 |

### Pooled without HD_CEC_p44

| comparison (Δ = other − MOCHI) | n | mean Δ ± SE | median Δ | wins | p (one-sided exact) | top-2 share |
| --- | --- | --- | --- | --- | --- | --- |
| PBO+S − Joint+S | 10 | 1.74 ± 0.28 | 1.72 | 9/10 | 0.0020 | 0.32 |
| PBO+S − Staged+S | 7 | 1.66 ± 0.58 | 1.91 | 6/7 | 0.0234 | 0.50 |
| PBO − Joint | 10 | 0.25 ± 0.57 | -0.01 | 5/10 | 0.4229 | 2.26 |
| PBO − Staged | 8 | 0.61 ± 0.73 | 0.30 | 4/8 | 0.3203 | 1.39 |
| Staged+S − Joint+S | 7 | 0.00 ± 0.54 | -0.40 | 2/7 | 0.7109 | 217.68 |
| Joint+S − Staged+S | 7 | -0.00 ± 0.54 | 0.40 | 5/7 | 0.3438 | nan |
| Staged − Joint | 8 | -0.28 ± 0.49 | -0.22 | 3/8 | 0.7266 | nan |
| Joint − Staged | 8 | 0.28 ± 0.49 | 0.22 | 5/8 | 0.3203 | 1.55 |

### Pooled without HD_CEC_p6

| comparison (Δ = other − MOCHI) | n | mean Δ ± SE | median Δ | wins | p (one-sided exact) | top-2 share |
| --- | --- | --- | --- | --- | --- | --- |
| PBO+S − Joint+S | 10 | 2.36 ± 1.55 | 1.61 | 5/10 | 0.1162 | 0.81 |
| PBO+S − Staged+S | 10 | 2.03 ± 1.39 | 2.40 | 7/10 | 0.0801 | 0.71 |
| PBO − Joint | 10 | 1.36 ± 1.70 | 2.95 | 7/10 | 0.1611 | 1.15 |
| PBO − Staged | 10 | 1.50 ± 1.76 | 1.91 | 7/10 | 0.2783 | 1.07 |
| Staged+S − Joint+S | 10 | 0.32 ± 1.50 | 1.52 | 6/10 | 0.5000 | 3.99 |
| Joint+S − Staged+S | 10 | -0.32 ± 1.50 | -1.52 | 4/10 | 0.5391 | nan |
| Staged − Joint | 10 | -0.14 ± 1.70 | 0.16 | 5/10 | 0.4609 | nan |
| Joint − Staged | 10 | 0.14 ± 1.70 | -0.16 | 5/10 | 0.5771 | 9.74 |
