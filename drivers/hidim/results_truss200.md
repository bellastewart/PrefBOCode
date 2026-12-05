# Hidim pilot results (regret / s at n = 100; mean ± SE over seeds)


## HD_TRUSS200

| arm | n | regret | median | regret_gh | regret_a | collapses (>50 s) | code |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Joint+S | 10 | 89.58 ± 36.70 | 28.65 | 87.19 ± 36.44 | 2.39 ± 0.66 | 4 | 0099f9fa7b2ea494 |
| Staged+S | 10 | 4.62 ± 0.60 | 3.75 | 3.99 ± 0.36 | 0.63 ± 0.32 | 0 | 76212eed784d0998 |
| PBO+S | 10 | 6.54 ± 0.41 | 6.27 | 5.70 ± 0.42 | 0.84 ± 0.26 | 0 | 0099f9fa7b2ea494 |
| Joint | 10 | 7.13 ± 1.07 | 6.28 | 5.74 ± 0.88 | 1.40 ± 0.34 | 0 | 0099f9fa7b2ea494 |
| Staged | 10 | 7.11 ± 1.74 | 4.39 | 4.74 ± 1.38 | 2.37 ± 0.90 | 0 | 76212eed784d0998 |
| PBO | 10 | 5.73 ± 0.42 | 5.78 | 5.28 ± 0.38 | 0.45 ± 0.12 | 0 | 0099f9fa7b2ea494 |

### HD_TRUSS200: paired by seed

| comparison (Δ = other − MOCHI) | n | mean Δ ± SE | median Δ | wins | p (one-sided exact) | top-2 share |
| --- | --- | --- | --- | --- | --- | --- |
| PBO+S − Joint+S | 10 | -83.04 ± 36.61 | -21.68 | 1/10 | 0.9990 | nan |
| PBO+S − Staged+S | 10 | 1.92 ± 0.68 | 2.58 | 8/10 | 0.0186 | 0.45 |
| PBO − Joint | 10 | -1.40 ± 1.22 | -1.06 | 4/10 | 0.8125 | nan |
| PBO − Staged | 10 | -1.38 ± 1.73 | 1.00 | 6/10 | 0.5771 | nan |
| Staged+S − Joint+S | 10 | -84.96 ± 36.87 | -23.65 | 0/10 | 1.0000 | nan |
| Joint+S − Staged+S | 10 | 84.96 ± 36.87 | 23.65 | 10/10 | 0.0010 | 0.70 |
| Staged − Joint | 10 | -0.02 ± 1.87 | -1.72 | 3/10 | 0.6152 | nan |
| Joint − Staged | 10 | 0.02 ± 1.87 | 1.72 | 7/10 | 0.4229 | 57.87 |
